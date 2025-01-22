On macOS, NextPVR supports IPTV, HDHomeRun tuners, and SAT>IP tuner (DVB-S, DVB-C, DVB-T).

Running on a Mac, you have the option of either installing natively, or running via Docker.

### Installing natively on Mac

Before installing NextPVR You need to have the ASP.NET 8 runtime installed. See "ASP.NET Core Runtime" section of https://dotnet.microsoft.com/en-us/download/dotnet/8.0.

Download NextPVR from http://nextpvr.com/stable/mac/NPVR.zip. Copy binaries to directory an NPVR directory in your home directory, and execute the following commands from a terminal window. 

> cd NPVR  
> dotnet ./NextPVRServer.dll  

After this, the NextPVR can be accessed via a web browser at http://localhost:8866/index.html

To watch video in the web app on a mac, you'll also need to have ffmpeg installed on the machine. You'll also find it easier to use Chrome than Safari if you intend to view video in the web application, since Safari actively tries to stop NextPVR from autoplaying any (on the assumption it's some advert trying to autoplay)
