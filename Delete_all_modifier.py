import bpy

def clear_modifiers(obj):
    ctx = bpy.context.copy()
    ctx['object'] = obj
    for _, m in enumerate(obj.modifiers):
        ctx['modifier'] = m
        obj.modifiers.remove(m)

for o in bpy.context.selected_objects:
    clear_modifiers(o)