### NextPVR Server Setup

After installing NextPVR, you can access it viewing http://localhost:8866/index.html. Initially you'll be presented with the login page. The default login is 'admin/password'.

![Login Page](images/login.png)

The steps to setup the NextPVR Server service ...

* [Setup TV tuner device](#setup-tuner-device)

* [Setup EPG Guide](#epg-guide-information)

NextPVR Server will use default values for all settings not described on this page.

Click to open the Settings page ...

![Settings Page](images/first-settings.png)

### Setup Tuner Device

Click to open the Devices page ...

![Devices Page](images/first-devices.png)

NextPVR will automatically find tuner devices ...

![device-list](images/device-list.png)

NextPVR Server works with ...

* [Network tuners](#network-tuner) that connect to the NextPVR Server using the local network (e.g. HDHomeRun).

* [Other Digital tuners](#digital-tuner) that receive a digital broadcast over the air or from cable or satellite.

* [IPTV](#iptv) that receives broadcasts from the Internet.

### Network tuner

You will need to **Detect Channels** using the HDHomeRun device as described at the HDHomeRun website.

The HDHomeRun will be automatically detected by NextPVR Server ...

SCREENSHOT showing ... Settings -> Detect with a HDHomeRun in the list.

Click on a tuner device to setup the device ...

SCREENSHOT showing HDHomeRun with Import Channels button (I assume!)

Click on ... **Import Channels** ...

SCREENSHOT showing list of channels for that device and the ... Save ... button

When the import is complete, click Save.

NextPVR Server will offer to update the EPG using a default source.  The EPG Guide pages will help you to decide your options.  Obtaining EPG information over the air from an antenna is not recommended in the US and Canada.

[Setup EPG Guide](#epg-guide-information)

**Over the Air** ... Devices connected to an antenna 
### Digital Tuner 

Click on a tuner device to setup the device ...

![scan-channels](images/scan-channels.png)

Click on Scan Channels and select a location ...

![select-location](images/scan-select-location.png)

Select the default for your server device if your location is not listed or if channels are not found by the scan ...

* Windows ... All Countries / All Regions

* Linux ... auto-Default

When the scan is complete, click Save ...

![save-channel-list](images/save-channel-list.png)

NextPVR Server will offer to update the EPG using a default source.  The EPG Guide pages will help you to decide your options.

[Setup EPG Guide](#epg-guide-information)

### IPTV

Click on **IPTV Device** in the **Devices** list ...

![IPTV Device](images/iptv-device.png)

Enter a value in **Max-Connections** if your IPTV Provider restricts the number of simultaneous streams or channels that you can receive.

Click **Import Channels** ...

![IPTV Import](images/iptv-import.png)

Enter the URL (the web address) of a M3U file.

You can also enter the URL for a **XMLTV** file that contains EPG data.  The URL might end with, for example, **.gz** if the file is compressed.

Click **Import** to show the list of available channels.  Click **Save** to save the list of channels.

You can add or edit the EPG Source for IPTV channels ... [EPG](#epg-guide-information)

### EPG Guide Information

NextPVR can get EPG Guide information from ...

**Over the air from the tuner device.**  This is the easiest option and costs nothing.  There might not be much information displayed for each show.

The information sent over the air in the US and Canada is for only the next few hours.  Over the air information is not recommended if you are in the US or Canada.

**Schedules Direct.**  This is an easy option that costs a little money once each year.  The information provided by Schedules Direct for each show is likely to be better than with over the air information.  Schedules Direct is the recommended option if you are in the US or Canada.

**XMLTV**  An XMLTV source for EPG Guide information will create a file in XMLTV format.  NextPVR is able to read the content of a XMLTV file from a disk on your computer.  You will need to create the XMLTV file yourself.

Click to open the Settings page ...

![Settings Page](images/first-settings.png)

Click to open the Channels Page

![Select Channels Page](images/select-channels-page.png)

You can specify the EPG Guide for a [single channel](#single-channel) and you can specify that multiple channels use the same EPG Guide source using [Auto Map](#auto-map).

### Single Channel

You can type into the text box to filter the list of channels in the list.

For example, typing ... pi ... Will list only channels with names that contain the text ... pi ...

![Filter Channels](images/filter-channels.png)

Click the spanner to setup a single channel ...

![setup-channel](images/setup-channel.png)

Select the EPG Guide source for this channel ...

![select-epg-source](images/select-epg-source.png)

Select ...

[**DVB/ATSC EPG**](#dvb-atsc) for over the air information.

[**Add Schedules Direct Lineup**](#schedules-direct) to specify the user and password to use Schedules Direct.

[**Add XMLTV Lineup**](#XMLTV) to specify the location on your computer for a XMLTV file.

### DVB ATSC

DVB/ATSC is the default EPG Guide source for digital tuners.  NextPVR Server will automatically configure all of the channels on a digital tuner to receive EPG Guide information from over the air broadcasts.  No configuration is necessary.  DVB/ATSC is not recommended if you are in the US or Canada.

### Schedules Direct

TV show information is listed in channels and channels are grouped into lineups within Schedules Direct.  NextPVR Server allows you to select your location and lineup to get show information for the TV channels that you are receiving.

You will need a username and password from Schedules Direct.  Visit the Schedules Direct website for information about trial periods and subscriptions ... https://www.schedulesdirect.org

Click **Add Schedules Direct Lineup** to select your location and lineup ...

![Schedules Direct Lineups](images/schedules-direct-lineups.png)

Selected lineups will appear in the list displayed by clicking on Source ... 

![select lineup](images/select-lineup.png)

Click the lineup and then click Mapping to select the channel from the Schedules Direct lineup that matches the channel from the tuner device ...

![Select Lineup Channel](images/select-lineup-channel.png)

You add and delete Schedules Direct Lineups in ... [Settings - Guide](additional-setup#epg-guide)

### XMLTV

XMLTV specifies the content of a file that contains EPG Guide data.  NextPVR Server can read a XMLTV file.

There are numerous sources of XMLTV data.  You will need to search for websites and software that can provide XMLTV data for the TV channels that you receive.

XMLTV data can be obtained  ...

* By running a program that obtains EPG Guide data and creates a XMLTV file in a folder on your computer.

* From a link to a XMLTV file on the Internet.

Click **Add XMLTV Lineup** to specify the location of your XMLTV file ...

![add xmltv lineup](images/add-xmltv-lineup.png)

Enter the folder and file as something like C:\epg\guide.xml or enter the URL as something like http://weblocation.com/filename.xml.

To automate XMLTV updates ... See [Additional Setup](additional-setup#epg-guide)

### Auto Map

NextPVR Auto Map will attempt to map each tuner channel to the correct EPG channel.

Click Advanced Tools ...

![advanced tools map](images/advanced-tools-map.png)

Select the Source of the EPG Guide information and the Map strategy ...

![advanced tools map strategy](images/advanced-tools-map-strategy.png)

The best Map strategy will depend on the content of the EPG Guide information.  You can try both.

NextPVR will Auto Map as many channels as it can.  You might need to change some channels after the Auto Map.

### Next Steps

You can use NextPVR Server with default values for other settings after setting the values described on this page.

Live TV and recordings can be viewed and scheduled using player software described at ... 

[Web App](#using-web-application)

[Other Players](#other-clients)

Additional settings are described at ...

[Additional Settings](#additional-setup)