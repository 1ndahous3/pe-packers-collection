# Windows Terminal can report a closed pipe after a short-lived console reporter
# has already written its complete result. Only dismiss that exact test window.
param([Parameter(Mandatory)][string]$Work,
      [Parameter(Mandatory)][long]$WindowHandle)
$ErrorActionPreference = 'Stop'
if ((Split-Path -Leaf $Work) -notmatch '^bundle-run-[\w-]+$') { return }
if ((Get-Content -LiteralPath (Join-Path $Work 'fixture.log') -Tail 1) -cne 'exit=0') { return }

Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
$descendants = [System.Windows.Automation.TreeScope]::Descendants
$tab = [System.Windows.Automation.PropertyCondition]::new(
    [System.Windows.Automation.AutomationElement]::ControlTypeProperty,
    [System.Windows.Automation.ControlType]::TabItem)
$pane = [System.Windows.Automation.PropertyCondition]::new(
    [System.Windows.Automation.AutomationElement]::ClassNameProperty, 'TermControl')
$path = '^' + [regex]::Escape($Work) + '\\[\w.~\-]+\\(report|run)\.exe$'
$prefix = '[error 2147942632 (0x800700e8) when launching `'

try {
    $window = [System.Windows.Automation.AutomationElement]::FromHandle([IntPtr]$WindowHandle)
    $owner = Get-Process -Id $window.Current.ProcessId -ErrorAction SilentlyContinue
    if ($owner.ProcessName -ne 'WindowsTerminal') { return }
    $title = $window.Current.Name
    if ($title -notmatch $path) { return }
    $panes = $window.FindAll($descendants, $pane)
    if ($panes.Count -ne 1) { return }
    $text = $panes[0].GetCurrentPattern([System.Windows.Automation.TextPattern]::Pattern)
    $line = $text.DocumentRange.GetText(1024).Trim()
    $quoted = $prefix + '"' + $title + '"'
    # 7zS starts .\report.exe. The title must still match this test's exact path.
    $relative = $prefix + '.\' + (Split-Path -Leaf $title) + "']"
    if ($line -cne $relative -and $line -cne ($prefix + $title + "']") -and
        $line -cne ($quoted + "']") -and $line -cne ($quoted + " ']")) { return }
    $tabs = $window.FindAll($descendants, $tab)
    if ($tabs.Count -ne 1 -or $tabs[0].Current.Name -cne $title -or
        $window.Current.Name -cne $title -or $text.DocumentRange.GetText(1024).Trim() -cne $line) { return }
    $window.GetCurrentPattern([System.Windows.Automation.WindowPattern]::Pattern).Close()
    Write-Output 'dismissed'
} catch [System.Windows.Automation.ElementNotAvailableException] {
    # Terminal already closed this window.
}
