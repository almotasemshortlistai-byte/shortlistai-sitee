Set fso = CreateObject("Scripting.FileSystemObject")
Set shell = CreateObject("WScript.Shell")

projectRoot = fso.GetParentFolderName(WScript.ScriptFullName)
shell.CurrentDirectory = projectRoot

pythonw = fso.BuildPath(projectRoot, ".venv\Scripts\pythonw.exe")
script = fso.BuildPath(projectRoot, "run_web.py")

shell.Run """" & pythonw & """ """ & script & """", 0, False
