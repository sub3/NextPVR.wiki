### Components

#### Folders
##### Windows  
C:\Users\Public\NPVR-data ... data files.<br>
C:\Users\Public\NPVR-data\logs .... log files
##### Linux ... when NextPVR Server installed with deb installer
var/opt/nextpvr ... data files.<br>
var/opt/nextpvr/logs ... log files  
##### Others ... TBA

#### Files
##### Data Folder  
config.xml ... stores settings.<br>
npvr.db3 ... SQLite database that stores device, EPG and recording information.<br>  
##### Logs folder
nrecord.log ... most recent log from NextPVR Server.<br>
\*.1, *.2, *.3 ... preceding logs from NextPVR Server.<br>
device-\*.log ... logs from processes that connect to tuner devices

#### Programs
NextPVRService.exe ... Windows NextPVR Server background task.<br>
NextPVRServer.exe ... Windows NextPVR Server task that runs in a command prompt.<br>
DeviceHostWindows.exe ... Windows background process that connects to tuner devices.<br>
NextPVRUninstall.exe ... Uninstaller that is invoked by Windows Remove Programs.<br>
NPVRTray.exe ... Tray task in Windows to, for example, display NextPVR status.<br>
NScriptHelper.dll ... library of utility functions for use in command and script files.

