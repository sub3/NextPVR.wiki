After installing NextPVR, you can access it viewing http://localhost:8866/index.html. Initially you'll be presented with the login page. The default login is 'admin/password'.

![Login Page](images/login.png)

The steps to setup the NextPVR Server service ...

1. Setup TV tuner devices and IPTV sources.
2. Setup EPG Guide source.
3. Configure default recording parameters.

Click to open the Settings page ...

![Settings Page](images/first-settings.png)

[Setup TV tuner device](#setup-tuner-device)

[Setup EPG Guide](#epg-guide-information)

### Setup Tuner Device

NextPVR Server works with ...

[Digital tuners](#digital-tuner) that receive a digital broadcast over the air or from cable or satellite.

[Analog tuners](#analog-tuner) that receive a signal from a set-top box or from an aerial.

[IPTV](#iptv) that receives broadcasts from the Internet.

### Digital Tuner 

Click to open the Devices page ...

![Devices Page](images/first-devices.png)

NextPVR will automatically find tuner devices ...

![device-list](images/device-list.png)

Click on a tuner device to setup the device ...

![scan-channels](images/scan-channels.png)

Click on Scan Channels and select a location ...

![select-location](images/scan-select-location.png)

Select All Countries / All Regions if your location is not in the list.

Select All Countries / All Regions if some channels (or all channels) are not found by the scan.

When the scan is complete, click Save ...

![save-channel-list](images/save-channel-list.png)

NextPVR Server will offer to update the EPG using a default source.  The EPG Guide pages will help you to decide your options.

[Setup EPG Guide](setup-epg)

### Analog tuner

Under Construction

### IPTV

Under Construction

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

Click the spanner to setup a single channel ...

![setup-channel](images/setup-channel.png)

Select the EPG Guide source for this channel ...

![select-epg-source](images/select-epg-source.png)

Select ...

[**DVB/ATSC EPG**](#dvb-atsc) for over the air information.

[**Add Schedules Direct Lineup**](#schedules-direct) to specify the user and password to use Schedules Direct.

[**Add XMLTV Lineup**](#XMLTV) to specify the location on your computer for a XMLTV file.

### DVB ATSC

DVB/ATSC is the default EPG Guide source for digital tuners.  NextPVR Server will automatically configure all of the channels on a digital tuner to receive EPG Guide information from over the air broadcasts.  No configuration is necessary.

### Schedules Direct

TV show information is listed in channels and channels are grouped into lineups within Schedules Direct.  NextPVR Server allows you to select your location and lineup to get show information for the TV channels that you are receiving.

You will need a username and password from Schedules Direct.  Visit the Schedules Direct website for information about trial periods and subscriptions ... https://www.schedulesdirect.org

Click **Add Schedules Direct Lineup** to select your location and lineup ...

![schedules-direct-lineups](images/schedules-direct-lineups.png)

Selected lineups will appear in the list displayed by clicking on Source ... 

![select lineup](images/select-lineup.png)

Click the lineup and then click Mapping to select the channel from the Schedules Direct lineup that matches the channel from the tuner device ...

![select lineup channel](images/select-lineup-channel.png)

### XMLTV

XMLTV specifies the content of a file that contains EPG Guide data.  NextPVR Server can read a XMLTV file.

There are numerous sources of XMLTV data.  You will need to search for websites and software that can provide XMLTV data for the TV channels that you receive.

XMLTV data can be obtained  ...

* By running a program that obtains EPG Guide data and creates a XMLTV file in a folder on your computer.

* From a link to a XMLTV file on the Internet.

Click **Add XMLTV Lineup** to specify the location of your XMLTV file ...

![add xmltv lineup](images/add-xmltv-lineup.png)

Enter the folder and file as something like C:\epg\guide.xml or enter the URL as something like http://weblocation.com/filename.xml.

To automate XMLTV updates ... See [Additiona Setup](additional-setup)

### Auto Map

NextPVR Auto Map will attempt to map each tuner channel to the correct EPG channel.

Click Advanced Tools ...

![advanced tools map](images/advanced-tools-map.png)

Select the Source of the EPG Guide information and the Map strategy ...

![advanced tools map strategy](images/advanced-tools-map-strategy.png)

The best Map strategy will depend on the content of the EPG Guide information.  You can try both.

NextPVR will Auto Map as many channels as it can.  You might need to change some channels after the Auto Map.


### Where to from here?

The usual steps for setup would be to head to the Settings -> Devices page to setup your channels. You'd also typically head to the Settings -> General page, to ensure your recording directory etc are set to an appropriate location.

Below is a picture of the Settings -> Devices page. The devices you see here will vary depending on the devices you have available on your machine, or local network (in the case of network tuners). You can click on a device to setup/scan for channels on that device. The exact settings you'll see will vary depending on the type of device.

![Devices Page](images/devices.png)

Below is a picture of the Settings -> General page. Key settings here are the 'Recording Directory' and 'Live TV Buffer Directory'. These should both be set to a directory that exists.

![General Page](images/general.png)

