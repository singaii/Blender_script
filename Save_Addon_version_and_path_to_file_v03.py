import bpy
import addon_utils
from pathlib import Path
from datetime import datetime

now = datetime.now()

#current_time = now.strftime("%H:%M:%S")
#print("Current Time =", current_time)
#print(bpy.app.version_string)


csv_file="c:\\tmp\\blender_addon_"+(bpy.app.version_string)+".txt"
f=open(csv_file, 'w')

for mod in addon_utils.modules():
    path = Path(mod.__file__)
    f.writelines(str("----------------------")+'\n'+str(mod.bl_info.get("name"))+' '+str(mod.bl_info.get('version', (-1, -1, -1)))+'\n'+str(path.parent.absolute())+'\n')
    
f.close()