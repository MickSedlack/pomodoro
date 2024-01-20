pythonw main.py
$wshell = New-Object -ComObject wscript.shell;
$wshell.AppActivate('python')
Sleep 1
#invoking powertoys hotkey for Always On Top
$wshell.SendKeys('^{UP}')