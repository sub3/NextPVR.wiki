# Linux manual installation

If running a platform that does not support .deb files, or to manually install, the application can be installed using the following steps.

The latest version can be downloaded [here](http://nextpvr.com/stable/linux/NPVR.zip) then extract to e.g. ~/NPVR/

NextPVR v5 needs a current [.NET Core 3.1 runtime installation](https://dotnet.microsoft.com/download/dotnet-core/3.1)<br>
NextPVR v6 needs a current [.NET Core 6.0 runtime installation](https://dotnet.microsoft.com/download/dotnet-core/6.0)

The *ASP.NET Core Runtime* and *.NET Core Runtime* are both required. See the [overview](https://docs.microsoft.com/en-us/dotnet/core/install/linux) for distribution packages or use the [manual install](https://docs.microsoft.com/en-us/dotnet/core/install/linux-alpine#manual-install).

To setup the environment (unless running NPVR from an alias*):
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

\* **Run NPVR from an alias** (in this example, the dotnet export is only done per session)

With NPVR and dotnet installed under the user account, use this alias (e.g. in ~/.bashrc):
```
> alias NPVR='cd ~/NPVR;DOTNET_ROOT=~/.dotnet ~/.dotnet/dotnet ./NextPVRServer.dll;cd `echo $OLDPWD`'
```
### Known Issues
* To use an older legacy HDHomeRun on Linux, [hdhomerun-config](https://info.hdhomerun.com/info/hdhomerun_config) is also needed.  E.g. `sudo apt install hdhomerun-config`
* dtv-scan-tables is needed for scanning; also ensure NextPVRServer is being invoked from inside the NPVR directory
* Distributions with a mismatched _icu_ package might error with "Couldn't find a valid ICU package installed on the system."
Use this (e.g. for icu version 71.1-1 in Arch) to workaround the issue*:
```
> CLR_ICU_VERSION_OVERRIDE="71.1" dotnet ~/NextPVR/NextPVRServer.dll
```
*Ref: Github [dotnet issue](https://github.com/dotnet/runtime/issues/60439#issuecomment-1100867919) [also see: [NPVR forum post](https://forums.nextpvr.com/showthread.php?tid=63811&pid=574712#pid574712)]