/* File Bundler starts its entry EXE without inherited standard handles.
   Keep the shared fixtures unchanged. Report their output and normal exit
   to the test's private directory only when capture is requested. */
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <wchar.h>

#ifdef WITH_DLL
#define PROGRAM L"host.exe"
#else
#define PROGRAM L"basic.exe"
#endif

int wmain(int argc, wchar_t **argv)
{
    wchar_t cmd[64] = PROGRAM, path[MAX_PATH];
    SECURITY_ATTRIBUTES sa = {sizeof(sa), NULL, TRUE};
    STARTUPINFOW si = {0};
    PROCESS_INFORMATION pi;
    DWORD length, status = 1, written;
    HANDLE log = INVALID_HANDLE_VALUE;
    si.cb = sizeof(si);
    if (argc > 2)
        return 2;
    if (argc == 2) {
        if (wcscmp(argv[1], L"--wait") && wcscmp(argv[1], L"--dll-wait"))
            return 2;
        wcscat_s(cmd, ARRAYSIZE(cmd), L" ");
        wcscat_s(cmd, ARRAYSIZE(cmd), argv[1]);
    }
    length = GetEnvironmentVariableW(L"PE_FIXTURE_CAPTURE", path, ARRAYSIZE(path));
    if (length) {
        if (length >= ARRAYSIZE(path))
            return 3;
        log = CreateFileW(path, GENERIC_WRITE, FILE_SHARE_READ, &sa, CREATE_NEW, 0, NULL);
        if (log == INVALID_HANDLE_VALUE)
            return 4;
        si.dwFlags = STARTF_USESTDHANDLES;
        si.hStdOutput = si.hStdError = log;
        si.hStdInput = CreateFileW(L"NUL", GENERIC_READ, FILE_SHARE_READ, &sa, OPEN_EXISTING, 0, NULL);
        if (si.hStdInput == INVALID_HANDLE_VALUE)
            return 5;
    }
    if (!CreateProcessW(L".\\" PROGRAM, cmd, NULL, NULL, length != 0, 0, NULL, NULL, &si, &pi))
        return 6;
    CloseHandle(pi.hThread);
    WaitForSingleObject(pi.hProcess, INFINITE);
    GetExitCodeProcess(pi.hProcess, &status);
    CloseHandle(pi.hProcess);
    if (length) {
        static const char ok[] = "exit=0\n";
        if (!status)
            WriteFile(log, ok, sizeof(ok) - 1, &written, NULL);
        CloseHandle(log);
        CloseHandle(si.hStdInput);
    }
    return (int)status;
}
