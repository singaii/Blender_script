import bpy


for mat in bpy.data.materials:
    if mat.node_tree:
        #print(mat.name)
        mat.diffuse_color=bpy.data.materials[mat.name].node_tree.nodes["Principled BSDF"].inputs[0].default_value