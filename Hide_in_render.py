import bpy

for o in bpy.data.scenes["Scene"].objects :
    o.hide_render = o.hide_get()