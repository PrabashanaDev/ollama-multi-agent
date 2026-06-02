@echo off
echo Waking up the AI Agents...

:: This opens a new terminal window, titles it "DEVELOPER", and runs the script
start cmd /k "title DEVELOPER AGENT && python agent_dev.py"

:: This opens a second terminal window, titles it "SECURITY", and runs the script
start cmd /k "title SECURITY AGENT && python agent_sec.py"

:: Closes this initial launcher window
exit