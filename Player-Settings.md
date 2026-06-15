# NextPVR UI

The NextPVR UI is the built-in Windows player (`nextpvr.exe`) that ships with the NextPVR Service and runs on the same machine. It provides a full 10-foot / remote-control interface for watching live TV, managing recordings, and browsing your media.

> **On other platforms?** For the same look and feel on Linux, macOS, Android TV, LibreELEC, and Roku, use a [UI Client](https://nextpvr.com/download.html) instead. UI Clients connect to the NextPVR Service over the network and offer the same screens described on this page.

The NextPVR UI executable is at `Program Files\NextPVR\Client\nextpvr.exe`.

## Settings

Settings are accessed by right-clicking anywhere in the NextPVR UI window and selecting **Settings**.

![Player Right Click](images/player-right-click.png)

The settings include:

- [Access the NextPVR Server settings and logs](#nextpvr-server-settings)
- [User Interface](#user-interface)
- [Picture and Video Folders](#picture-and-video-folders)
- [Decoders](#decoders) — **you must configure decoders** before video playback will work

## NextPVR Server Settings

The **Settings → About** screen lets you access the NextPVR Server settings and logs directly from the UI.

![Player About](images/player-about.png)

## User Interface

Click **General** in the left-hand menu to access UI settings.

![Player General](images/player-general.png)

See [Setup Main](Setup-Main) for a description of the general settings.

### Multiple Languages

The default language for the NextPVR UI and UI Clients is English. Community-provided translations are also available. (The Kodi add-on supports many languages independently.)

To install another language:

1. Go to the [user data folder](Components).
2. Create a `languages` sub-folder, e.g. `C:\Users\Public\NPVR-data\languages`.
3. Download the appropriate XML file into that folder.
4. Edit `config.xml` to reference the filename (without the `.xml` extension):

```xml
<Language>Deutsch</Language>
```

**Available translations:**

- [German](languages/Deutsch.xml) — complete

The following files are incomplete (from version 4 — contributions welcome):

- [Czech](languages/Czech.xml)
- [Finnish](languages/Finnish.xml)
- [Greek](languages/Greek.xml)
- [Spanish](languages/Spanish.xml)

To update a file or contribute a new language, post in the [NextPVR Documentation forum](https://forums.nextpvr.com/forumdisplay.php?fid=10). Use [generic.xml](languages/generic.xml) as your starting template.

## Picture and Video Folders

Click **Media Folders** in the left-hand menu to configure local media sources.

![Player Media Folders](images/player-media-folders.png)

The NextPVR UI includes a music player, video player, and picture viewer. See [Additional Setup](Additional-Setup) for details on configuring media folders.

## Decoders

The NextPVR UI does not include video or audio decoder software. You may need to download and install decoders separately — see [Decoder Options](http://www.nextpvr.com/decoders.html) for guidance.

Click **Decoders** in the left-hand menu to configure which decoders the UI will use.

![Decoders](images/decoders.png)

## Main Menu Screens

The NextPVR UI (and UI Clients) provide the following screens:

- [TV Guide](TVGuide) — browse listings, schedule recordings, watch live TV
- [Recordings](Recordings) — watch and manage your recordings
- [Recording Schedule](Recording-Schedule) — view and manage pending, recurring, and conflicting recordings
- [Search](Search) — search programme listings
- [Live TV](Live-TV) — watch live TV directly
- [Music](Music) — browse and play your music library
- [Video](Video) — browse and play video files
- [Pictures](Pictures) — browse and view pictures
- [Movies](Movies) — poster-based browser for your movie collection (requires a Video Library folder named "Movies")

See the [Keyboard Reference](Keyboard-Reference) for a full list of keyboard shortcuts and remote control mappings.
