using System;
using System.IO;
using System.Reflection;
using System.Text;
using System.Threading;
#if NET10_0
using System.Runtime.InteropServices;
#endif

#if LIBRARY
public static class MarkerLib
#else
internal static class Program
#endif
{
    static uint Check(byte[] bytes)
    {
        uint value = 2166136261;
        foreach (byte b in bytes)
            value = unchecked((value ^ b) * 16777619);
        return value;
    }

    static void CheckMarkers()
    {
#if LIBRARY
        const string text = "CLR-LIB-STRING-c94d";
        byte[] binary = { 0xa2, 0x14, 0x31, 0xf3, 0x50, 0x2e, 0xde, 0x48, 0x97, 0x27, 0x2d, 0xcf };
        const uint textSum = 0x333ded85u, dataSum = 0x82d64d65u, resourceSum = 0xb8e71df6u;
#else
        const string text = "CLR-EXE-STRING-b21f";
        byte[] binary = { 0x8e, 0x77, 0xdb, 0x20, 0x73, 0x55, 0x86, 0x12, 0xb9, 0xc3, 0x65, 0xa4 };
        const uint textSum = 0xb3598d9fu, dataSum = 0x784d80e4u, resourceSum = 0x805b04a3u;
#endif
        using (var stream = Assembly.GetExecutingAssembly().GetManifestResourceStream("fixture.marker"))
        using (var data = new MemoryStream())
        {
            stream.CopyTo(data);
            if (Check(Encoding.Unicode.GetBytes(text)) != textSum ||
                Check(binary) != dataSum || Check(data.ToArray()) != resourceSum)
                throw new InvalidDataException("CLR fixture checksum mismatch");
        }
    }

    static void Wait()
    {
        Console.Out.Flush();
        while (true) Thread.Sleep(1000);
    }

#if LIBRARY
    public static void Run(bool wait)
    {
        CheckMarkers();
        Console.WriteLine("pe-fixture:clr-dll:ok");
        if (wait) Wait();
    }
#else
    static int Main(string[] args)
    {
        string mode = args.Length == 1 ? args[0] : "";
#if WITH_LIBRARY
        MarkerLib.Run(mode == "--dll-wait");
#endif
        CheckMarkers();
#if NET10_0
        string arch = RuntimeInformation.ProcessArchitecture.ToString().ToLowerInvariant();
#else
        string arch = IntPtr.Size == 8 ? "x64" : "x86";
#endif
        Console.WriteLine("pe-fixture:clr-exe:ok:" + arch);
        if (mode == "--wait") Wait();
        return 0;
    }
#endif
}
