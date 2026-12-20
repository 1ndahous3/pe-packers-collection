/* Check the shared DLL through its exported callbacks. */
#define WIN32_LEAN_AND_MEAN
#include <windows.h>

void WINAPI FixtureEntry(void);
typedef void (CALLBACK *FixtureCallback)(HWND, HINSTANCE, LPSTR, int);

static BOOL DllWaitRequested(void)
{
    const WCHAR *p = GetCommandLineW();
    BOOL quoted = FALSE;
    while (*p && (quoted || (*p != L' ' && *p != L'\t'))) {
        if (*p == L'"')
            quoted = !quoted;
        ++p;
    }
    while (*p == L' ' || *p == L'\t')
        ++p;
    return lstrcmpW(p, L"--dll-wait") == 0;
}

void WINAPI BundleEntry(void)
{
    HMODULE dll;
    FARPROC run, wait;
    union { FARPROC generic; FixtureCallback callback; } invoke;
    dll = LoadLibraryA("basic.dll");
    if (!dll)
        ExitProcess(10);
    run = GetProcAddress(dll, "RunFixture");
    wait = GetProcAddress(dll, "WaitFixture");
    if (!run || !wait || run != GetProcAddress(dll, (LPCSTR)3) ||
        wait != GetProcAddress(dll, (LPCSTR)4))
        ExitProcess(12);
    if (DllWaitRequested()) {
        invoke.generic = wait;
        invoke.callback(NULL, dll, "", 0);
        ExitProcess(13); /* WaitFixture must not return. */
    }
    invoke.generic = run;
    invoke.callback(NULL, dll, "", 0);
    FreeLibrary(dll);
    FixtureEntry();
}
