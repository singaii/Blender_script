import bpy

for ob in bpy.context.selected_objects:
    for slot in ob.material_slots:
        if slot.material:
            slot.material.blend_method = 'CLIP'