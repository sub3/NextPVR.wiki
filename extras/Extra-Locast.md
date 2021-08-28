### Locast.org Extra

 Review the locast.org web site https://www.locast.org/ and check if you live in an area covered by many of the regions they serve.  If your browser displays a channel list it should work.

The broadcasts that are received are web-friendly and can played in the NextPVR web client without transcoding.

Thanks to 2leftfeet, jcole998 and pkscout for helping testing this.

### Steps to install

#### Register for Locast.org

You need to be a registered user of Locast.org https://www.locast.org/#register to use this extra.  You don't need to donate to test it, but you wan't be able to watch for long as the broadcasts get cutoff with a commericial.

It is also advisable to view the channels in your browser before proceeding.

#### Install Python and Python modules

Install python following these steps [Get Python](install-python)

The Locast.org extra requires that you have the require python modules

- Windows as Administrator run

        pip install lxml requests m3u8

- other platforms

        sudo pip3 install lxml requests m3u8

Note: After installing applications will need to restart the NextPVR server to get the upgraded PATH

#### Install the Locast Extra

[Download](#download) the extra zip  into the scripts sub-folder of the NextPVR data directory.


From there, unzip the file which should create a new folder in scripts called locast.

Change to scripts/locast directory and run

- Windows

        python locast.py install

- Other platforms

        sudo python3 locast.py install

        Note with the deb installer ensure that the nextpvr user has r/w to locast.ini this is prefered

        sudo -u nextpvr python3 locast.py install


#### Install the Locast EPG

You have mulitple choices for getting EPG Source for Locast channels, the Extra does downloading an XMLTV file listing but if you like Schedules Direct or other alternative XMLTV source those will work too.

To use the extra's built-in XMLTV download

- In Windows create UpdateEPG.bat with this information

        @echo off
        cd/d C:\users\public\NPVR-data\scripts\locast
        python locast.py xmltv

- On other platforms UpdateEPG.sh

        #cd your locast script folder here is for the deb installer
        cd /var/opt/nextpvr/scripts/locast
        python3 locast.py xmltv

For additional information on setting up the EPG see [TV Guide](Setup-EPG)

##### Troubleshooting

The extra may not work if you use a VPN since locast.org uses your IP to geo-locate your market area.  If you have troubles with this addon open a new thread on the [NextPVR Extras sub-forum](https://forums.nextpvr.com/forumdisplay.php?fid=64)

## Download
- [locast-0.9.4.zip](extras/downloads/locast-0.9.4.zip)

#### Changelog

2021-08-27 v0.9.4 Use approved client ID\
2021-08-05 v0.8.0 Login change\
2021-07-30 v0.7.3 Add Milwaukee\
2021-07-29 v0.7.2 Add markets\
2021-04-30 v0.7.0 First wiki release
