# convertion spline to mesh
#bpy.ops.object.convert(target='MESH')


# pour tout les objet selectionné, si l'objet et une spline curve on convertit en mesh

import bpy

decim_percent=float(0.3)

for sel in bpy.context.selected_objects:
    if sel.type == "CURVE":
        bpy.ops.object.editmode_toggle()
        bpy.ops.curve.select_all(action='SELECT')
        bpy.ops.curve.spline_type_set(type='BEZIER')
        bpy.ops.curve.handle_type_set(type='ALIGNED')
        bpy.ops.curve.smooth()
        bpy.ops.curve.decimate(ratio= decim_percent)
        bpy.ops.curve.spline_type_set(type='POLY')
        bpy.ops.object.editmode_toggle()


## le même en fonction

def decime_curve(decim_percent):
    for sel in bpy.context.selected_objects:
    if sel.type == "CURVE":
        bpy.ops.object.editmode_toggle()
        bpy.ops.curve.select_all(action='SELECT')
        bpy.ops.curve.spline_type_set(type='BEZIER')
        bpy.ops.curve.handle_type_set(type='ALIGNED')
        bpy.ops.curve.smooth()
        bpy.ops.curve.decimate(ratio= decim_percent)
        bpy.ops.curve.spline_type_set(type='POLY')
        bpy.ops.object.editmode_toggle()

decime_curve(0.3)