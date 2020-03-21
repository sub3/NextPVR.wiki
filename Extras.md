NextPVR v5 added support for "Extras" devices. These provide a mechanism for users to add support for their own custom capture devices that may not otherwise be supported. These might be physical devices, like TV tuners, or network sources etc. 

Extras devices are basically a script file which is responsible for outputting a transport stream (.ts) to standard output. NextPVR will then capture that output and use it as a device, which can then be used for a recording or Live TV, like any other device. These are considered advanced, but are also very powerful and can be a way to add support for additional hardware, etc.

