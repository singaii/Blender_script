# exporte en csv le nom et la position des objets selectionné
import bpy
csv_file="c:\\tmp\\position.csv"
f=open(csv_file, 'w')
for sel in bpy.context.selected_objects:
    f.writelines(str(sel.name)+' '+str(sel.location)+'\n')
f.close()