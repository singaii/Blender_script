# renomer de manière systématique les objets issus de doublon pour envoyer un fbx clean a 3dsmax
# endswitch : on regarde en partant de la fin si le nom contient une extention
# obj.name[:-4] : on vire les 4 dernière lettres

import bpy


# pour les objets

for obj in bpy.data.objects:
    if obj.name.endswith(".001"):
        obj.name = obj.name[:-4]

for obj in bpy.data.objects:
    if obj.name.endswith(".002"):
        obj.name = obj.name[:-4]

for obj in bpy.data.objects:
    if obj.name.endswith(".003"):
        obj.name = obj.name[:-4]

for obj in bpy.data.objects:
    if obj.name.endswith(".004"):
        obj.name = obj.name[:-4]

for obj in bpy.data.objects:
    if obj.name.endswith(".005"):
        obj.name = obj.name[:-4]

for obj in bpy.data.objects:
    if obj.name.endswith(".006"):
        obj.name = obj.name[:-4]

# pour les meshes

for mesh in bpy.data.meshes:
    if mesh.name.endswith(".001"):
        mesh.name = mesh.name[:-4]

for mesh in bpy.data.meshes:
    if mesh.name.endswith(".002"):
        mesh.name = mesh.name[:-4]

for mesh in bpy.data.meshes:
    if mesh.name.endswith(".003"):
        mesh.name = mesh.name[:-4]

for mesh in bpy.data.meshes:
    if mesh.name.endswith(".004"):
        mesh.name = mesh.name[:-4]

for mesh in bpy.data.meshes:
    if mesh.name.endswith(".005"):
        mesh.name = mesh.name[:-4]

for mesh in bpy.data.meshes:
    if mesh.name.endswith(".006"):
        mesh.name = mesh.name[:-4]

# pour les matériaux

for mat in bpy.data.materials:
    if mat.name.endswith(".001"):
        mat.name = mat.name[:-4]

for mat in bpy.data.materials:
    if mat.name.endswith(".002"):
        mat.name = mat.name[:-4]

for mat in bpy.data.materials:
    if mat.name.endswith(".003"):
        mat.name = mat.name[:-4]
        
for mat in bpy.data.materials:
    if mat.name.endswith(".004"):
        mat.name = mat.name[:-4]

for mat in bpy.data.materials:
    if mat.name.endswith(".005"):
        mat.name = mat.name[:-4]

for mat in bpy.data.materials:
    if mat.name.endswith(".006"):
        mat.name = mat.name[:-4]
        
# pour les images embed

for img in bpy.data.images:
    if img.name.endswith(".001"):
        img.name = img.name[:-4]

for img in bpy.data.images:
    if img.name.endswith(".002"):
        img.name = img.name[:-4]

for img in bpy.data.images:
    if img.name.endswith(".003"):
        img.name = img.name[:-4]

for img in bpy.data.images:
    if img.name.endswith(".004"):
        img.name = img.name[:-4]

for img in bpy.data.images:
    if img.name.endswith(".005"):
        img.name = img.name[:-4]

for img in bpy.data.images:
    if img.name.endswith(".006"):
        img.name = img.name[:-4]