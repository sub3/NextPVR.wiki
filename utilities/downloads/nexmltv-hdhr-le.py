import urllib.request
from zipfile import ZipFile
import os
import stat
import sys
import xml.etree.ElementTree as ET

zipname = '/tmp/nexmltv.zip'
nextbase = '/storage/.kodi/addons/service.nextpvr/nextpvr-bin/'
userbase = '/storage/.kodi/userdata/addon_data/service.nextpvr/config/'

if not os.path.exists(nextbase) or not os.path.exists(userbase):
    print ('Invalid configuration')
    sys.exit()

scriptfile = userbase + 'scripts/UpdateEPG.sh'
if os.path.exists(scriptfile):
    print ('UpdateEPG.sh script already exists')
    sys.exit()

xmltv = userbase + 'hdhomerun.xml'

url = ' https://github.com/sub3/NextPVR/wiki/utilities/downloads/HDHRGuide-1.0.0.zip'
urllib.request.urlretrieve(url, zipname)

zip =  ZipFile(zipname, 'r')
zip.extractall(nextbase)
zip.close()
os.remove(zipname)
os.remove(nextbase + 'HDHRGuide.exe')

script = open(scriptfile, 'w')
script.write('dotnet {0}HDHRGuide.dll {1}'.format(nextbase,xmltv) )
script.close()
os.chmod(scriptfile, stat.S_IXUSR)
os.system(scriptfile)

config = os.path.join(userbase + 'config.xml')
parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
tree = ET.parse(config, parser=parser)
root = tree.getroot()
parent = root.find("General")
child = parent.find('XmltvSources')
if child.text != None:
    child.text = child.text.strip()
    sources = child.text.split('~')
    for source in sources:
        if source == xmltv:
            print ('Source already in NextPVR')
            xmltv = None
            break

if xmltv != None:
    if child.text != None and len(child.text) > 0:
        child.text += '~' + xmltv
    else:
        child.text = xmltv
    if os.path.exists(xmltv):
        tree.write(config, encoding='utf-8')
