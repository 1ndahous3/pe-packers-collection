/* Test the two DLL callbacks via the shared import library. */
#define WIN32_LEAN_AND_MEAN
#include <windows.h>

void WINAPI FixtureEntry(void);
__declspec(dllimport) void CALLBACK RunFixture(HWND, HINSTANCE, LPSTR, int);
__declspec(dllimport) void CALLBACK WaitFixture(HWND, HINSTANCE, LPSTR, int);

/* basic.dll exposes undecorated callback names on x86. */
#pragma comment(linker, "/alternatename:__imp__RunFixture@16=__imp_RunFixture")
#pragma comment(linker, "/alternatename:__imp__WaitFixture@16=__imp_WaitFixture")

void WINAPI BundleEntry(void)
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
    if (lstrcmpW(p, L"--dll-wait") == 0) {
        WaitFixture(NULL, NULL, "", 0);
        ExitProcess(13);
    }
    RunFixture(NULL, NULL, "", 0);
    FixtureEntry();
}
