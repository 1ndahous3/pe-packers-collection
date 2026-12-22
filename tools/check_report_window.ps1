# Windows Terminal can report a closed pipe after a short-lived console reporter
# has already written its complete result. Only dismiss that exact test window.
param([Parameter(Mandatory)][string]$Work)
$ErrorActionPreference = 'Stop'
if ((Split-Path -Leaf $Work) -notmatch '^bundle-run-[\w-]+$') { return }
if ((Get-Content -LiteralPath (Join-Path $Work 'fixture.log') -Tail 1) -cne 'exit=0') { return }

$hosts = @(Get-Process -Name WindowsTerminal -ErrorAction SilentlyContinue)
if (!$hosts.Count) { return }
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
$root = [System.Windows.Automation.AutomationElement]::RootElement
$children = [System.Windows.Automation.TreeScope]::Children
$descendants = [System.Windows.Automation.TreeScope]::Descendants
$tab = [System.Windows.Automation.PropertyCondition]::new(
    [System.Windows.Automation.AutomationElement]::ControlTypeProperty,
    [System.Windows.Automation.ControlType]::TabItem)
$pane = [System.Windows.Automation.PropertyCondition]::new(
    [System.Windows.Automation.AutomationElement]::ClassNameProperty, 'TermControl')
$path = '^' + [regex]::Escape($Work) + '\\[\w.~\-]+\\(report|run)\.exe$'
$prefix = '[error 2147942632 (0x800700e8) when launching `'

foreach ($terminal in $hosts) {
    $owner = [System.Windows.Automation.PropertyCondition]::new(
        [System.Windows.Automation.AutomationElement]::ProcessIdProperty, $terminal.Id)
    foreach ($window in $root.FindAll($children, $owner)) {
        try {
            $title = $window.Current.Name
            if ($title -notmatch $path) { continue }
            $panes = $window.FindAll($descendants, $pane)
            if ($panes.Count -ne 1) { continue }
            $text = $panes[0].GetCurrentPattern([System.Windows.Automation.TextPattern]::Pattern)
            $line = $text.DocumentRange.GetText(1024).Trim()
            $quoted = $prefix + '"' + $title + '"'
            if ($line -cne ($prefix + $title + "']") -and
                $line -cne ($quoted + "']") -and $line -cne ($quoted + " ']")) { continue }
            $tabs = $window.FindAll($descendants, $tab)
            if ($tabs.Count -ne 1 -or $tabs[0].Current.Name -cne $title -or
                $window.Current.Name -cne $title -or $text.DocumentRange.GetText(1024).Trim() -cne $line) { continue }
            $window.GetCurrentPattern([System.Windows.Automation.WindowPattern]::Pattern).Close()
            Write-Output "Closed Windows Terminal error 0x800700E8 after successful reporter exit ($title)"
            return
        } catch [System.Windows.Automation.ElementNotAvailableException] {
            # Terminal already closed this window.
        }
    }
}
