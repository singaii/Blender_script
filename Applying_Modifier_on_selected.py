import bpy

def apply_modifiers(obj):
    ctx = bpy.context.copy()
    ctx['object'] = obj
    for _, m in enumerate(obj.modifiers):
        try:
            ctx['modifier'] = m
            bpy.ops.object.modifier_apply(ctx, modifier=m.name)
        except RuntimeError:
            print(f"Error applying {m.name} to {obj.name}, removing it instead.")
            obj.modifiers.remove(m)

    for m in obj.modifiers:
        obj.modifiers.remove(m)
        
# apply modifiers on every object in your scene
#for o in bpy.data.objects: <- : /!\ NON, car fait ça sur TOUT les objets contenu dans Data et donc sur TOUTES les scenes !

for o in bpy.context.selected_objects:
    apply_modifiers(o)