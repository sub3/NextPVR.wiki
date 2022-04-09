### NextPVR Player

The NextPVR Player is only available for Windows and only runs on the same machine as the NextPVR Service.  For the same look and feel  on other platforms the client is called a [UI Client](https://nextpvr.com/download.html).

The NextPVR Player is ... nextpvr.exe ... in the Program Files\NextPVR\Client folder.

### NextPVR Player Usage

NextPVR Player usage is described at ... [NextPVR](http://www.nextpvr.com/nwiki/pmwiki.php?n=Manual.Manual)

NextPVR Player is primarily the same player in NextPVR V4 updated for multi-platform support.  The NextPVR V4 pages linked to from this page describe an app that has a slightly different appearance.

### Player Settings

NextPVR Player settings are accessed by right clicking anywhere in the NextPVR Player window ...

![Player Right Click](images/player-right-click.png)

Click on Settings to access the settings.

The settings for the NextPVR Player include ...

[Access the NextPVR Server settings and logs](#nextpvr-server)

[User Interface](#user-interface)

[Picture and Video Folders](#picture-and-video-folders)

You **must specify the decoders** that NextPVR Player will use ...

[Decoders](#decoders)

### NextPVR Server Settings

The Settings -> About screen ...

![Player About](images/player-about.png)

You can access the NextPVR Server settings and logs from the Settings -> About page.

### User Interface

Click General in the menu on the left ...

![Player General](images/player-general.png)

The settings are described at ... [Settings General](http://www.nextpvr.com/nwiki/pmwiki.php?n=Configuration.General)


### [Multiple Languages](#multiple-languages)

The default language for NextPVR.exe and UI clients is English but it also supports community provideded translations.  The Kodi addon supports many languages if needed.

To install another language you need to go the [user folder](Components.md) and

- create a sub-folder languages   ie C:\Users\Public\NPVR-data\languages
- download the appropriate XML file into the languages folder
- update config.xml to point the XML filename (without the .xml)
```
      <Language>Deutsch</Language>
```

##### Translated files
* [German](languages/Deutsch.xml)

Incomplete files from version 4 please help complete them
* [Czech](languages/Czech.xml)
* [Finnish](languages/Finnish.xml)
* [Greek](languages/Greek.xml)
* [Spanish](languages/Spanish.xml)

If you would like to update any of these these file or create a file in another language please a post here
[NextPVR Documentation](https://forums.nextpvr.com/forumdisplay.php?fid=10)  You can use this as your starting template.

* [Generic](languages/generic.xml)


### Picture and Video Folders

Click Media Folders in the menu on the left ...

![Player Media Folders](images/player-media-folders.png)

NextPVR player includes a music player, a video player and a picture viewer.

The settings are described at ... [Media Folders](http://www.nextpvr.com/nwiki/pmwiki.php?n=Configuration.MediaFolders)

### Decoders

NextPVR Player is not supplied with video and audio decoder software.  You might need to download and install decoders as described at ... [Decoder Options](http://www.nextpvr.com/decoders.html)

Click Decoders in the menu on the left ...

![Decoders](images/decoders.png)

The settings are described at ... [Decoders](http://www.nextpvr.com/nwiki/pmwiki.php?n=Configuration.Decoders)
