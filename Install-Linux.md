NextPVR on Linux supports IPTV, HDHomeRun, digital tuners (DVB-T, DVB-C, DVB-S, ATSC and QAM), and SAT>IP tuner (DVB-S, DVB-C, DVB-T).

**NOTE:** Ensure that tuner hardware is recognized and loads drivers (and firmware if required): check *dmesg*
* Besides *linux-firmware* also see: https://github.com/OpenELEC/dvb-firmware/tree/master/firmware
* Resource for device info: https://www.linuxtv.org/wiki/index.php/Main_Page

### Installation from .deb file
The easiest way to install NextPVR is using the .deb file (thanks Martin for creating it!). 
```
> curl https://nextpvr.com/nextpvr-helper.deb -O
> sudo apt install ./nextpvr-helper.deb --install-recommends
```
Wait for it to start, then open http://127.0.0.1:8866 in a web browser to setup NextPVR.

Find more information about installing from the .deb file and for updating to a new release [here](https://forums.nextpvr.com/showthread.php?tid=59576).

### Check Installation Commands

**Check status**: `service nextpvr-server status` (sudo not required)

**Stop server**: `sudo service nextpvr-server stop`

**Start server**: `sudo service nextpvr-server start`


### Manual Installation
If running a platform that does not support .deb files, or to manually install, the application can be installed using the following steps. 

The latest version can be downloaded from: http://nextpvr.com/stable/linux/NPVR.zip
Then extract to e.g. ~/NPVR/

NextPVR v5 needs a current .NET Core 3.1 runtime installation: https://dotnet.microsoft.com/download/dotnet-core/3.1<br>
NextPVR v6 needs a current .NET Core 6.0 runtime installation: https://dotnet.microsoft.com/download/dotnet-core/6.0

The *ASP.NET Core Runtime* and *.NET Core Runtime* are both required. See the [overview](https://docs.microsoft.com/en-us/dotnet/core/install/linux) for listed distributions or use the [manual install](https://docs.microsoft.com/en-us/dotnet/core/install/linux-alpine#manual-install).<br>
E.g. unless running from an alias:
```
> export DOTNET_ROOT=$HOME/.dotnet
> export PATH=$PATH:$HOME/.dotnet:$HOME/.dotnet/tools
```

Other required packages may include:
* [dtv-scan-tables](https://linuxtv.org/wiki/index.php/Dtv-scan-tables) (Arch Linux AUR: [dtv-scan-tables-git](https://aur.archlinux.org/packages/dtv-scan-tables-git/))
* libc6 / libc6-dev / glibc
* libgdiplus
* ffmpeg

These may also help for general device and media testing:
* mediainfo
* dvb-tools / v4l-utils
* libdvbv5-0

**_Manual Install_**

Extract NPVR.zip to a directory like */home/user/NPVR* where *user* is the desired local account.

Go into the install directory and fix ownership of NPVR's *DeviceHostLinux* files:
```
> cd NPVR; find . -name DeviceHostLinux -exec chmod 755 {} \;
```

**_Start the NextPVR server_** (this assumes the dotnet exports were done)
```
> cd ~/NPVR; dotnet ./NextPVRServer.dll
```

**_Run NPVR from an alias_** (in this example, the dotnet export is only done per session) 

With NPVR and dotnet installed under the user account, use this alias (e.g. in ~/.bashrc):
```
> alias NPVR='cd ~/NPVR;DOTNET_ROOT=~/.dotnet ~/.dotnet/dotnet ./NextPVRServer.dll;cd `echo $OLDPWD`'
```
### Known Issues
* To use an older legacy HDHomeRun on Linux, [hdhomerun-config](https://info.hdhomerun.com/info/hdhomerun_config) is also needed.  E.g. `sudo apt install hdhomerun-config`
* dtv-scan-tables is needed for scanning; also ensure NextPVRServer is being invoked from inside the NPVR directory
* ATSC OTA EPG is not currently working in Linux, see [here](https://forums.nextpvr.com/showthread.php?tid=61596&pid=546667#pid546667)
* Distributions with a mismatched _icu_ package might error with "Couldn't find a valid ICU package installed on the system."
Use this (e.g. for icu version 71.1-1 in Arch) to workaround the issue*:
```
> CLR_ICU_VERSION_OVERRIDE="71.1" dotnet ~/NextPVR/NextPVRServer.dll
```
*Ref: Github [dotnet issue](https://github.com/dotnet/runtime/issues/60439#issuecomment-1100867919) [also see: [NPVR forum post](https://forums.nextpvr.com/showthread.php?tid=63811&pid=574712#pid574712)]