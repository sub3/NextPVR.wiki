### Additional Setup

Click to open the Settings page ...

And then click in the menu on the left of the page to view, for example, Settings Channels or Settings Guide.

![Additional Setup](images/additional-setup.png)

This page contains ...

[Automate EPG data updates](#epg-guide)

[Create channel groups, change channel numbers and more](#edit-channels)

[Recording default values](#recording-defaults)

### EPG Guide

NextPVR will automatically update the EPG Guide daily at the time specified in Settings Guide.

Type a time at Automatic EPG Update ...

![Automatic EPG Update](images/automatic-epg-update.png)

You can run a program before the EPG update time.  This program could, for example, create an XMLTV file.
 
Create a command or script file containing the commands needed to run the program.

The name of the command or script file and its folder location should be ...

Windows ... C:\Users\Public\npvr-data\Scripts\updateepg.bat
Linux ... TBA

Use full drive letter and folder path names in the command or script file.  For example, on Windows, C:\epg\guide.xml not guide.xml.

A command or script file is not required if EPG Guide information is coming from the over the air broadcast or from Schedules Direct. 

### Edit Channels

TV viewer software including Kodi and NextPVR can display a TV Guide showing only the channels in a group.  For example, the group Kids might be a list of channels for children.

Groups can be added in Settings Channels  by clicking on Advanced Tools and then Channel Groups ...

![Channel Groups](images/channel-groups.png)

The list of groups on the right will be displayed or not displayed with each click on Channel Groups.

A new group is added by clicking on Groups+ and typing a name for the group.

Click on the group name to add or remove channels from the group.

Channels can be added and removed in the group by ticking and unticking boxes on the left of the listed channel names.

![Advanced Tools Group](images/advanced-tools-map.png)




### Recording Defaults

Under Construction