import bpy

# Fonction pour créer une collection si elle n'existe pas déjà
def get_or_create_collection(name):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    else:
        new_collection = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(new_collection)
        return new_collection

# Fonction pour regrouper les objets sélectionnés par les 8 premiers caractères du nom
def group_selected_mesh_objects_by_name():
    # Dictionnaire pour stocker les objets selon les 8 premiers caractères de leur nom
    objects_by_prefix = {}

    # Parcourir tous les objets sélectionnés dans la scène
    for obj in bpy.context.selected_objects:
        # Vérifier si l'objet est de type MESH
        if obj.type == 'MESH':
            # Extraire les 8 premiers caractères du nom
            prefix = obj.name[:8]
            
            # Si le préfixe n'est pas encore dans le dictionnaire, l'ajouter
            if prefix not in objects_by_prefix:
                objects_by_prefix[prefix] = []
            
            # Ajouter l'objet au groupe correspondant
            objects_by_prefix[prefix].append(obj)

    # Créer les collections et y déplacer les objets
    for prefix, objects in objects_by_prefix.items():
        # Récupérer ou créer la collection basée sur le préfixe
        collection = get_or_create_collection(prefix)
        
        # Ajouter chaque objet à la collection
        for obj in objects:
            if obj.name not in collection.objects:
                collection.objects.link(obj)
                # Vérifier si l'objet est dans la collection principale de la scène avant de le retirer
                if obj.name in bpy.context.scene.collection.objects:
                    bpy.context.scene.collection.objects.unlink(obj)

# Appeler la fonction pour regrouper les objets sélectionnés
group_selected_mesh_objects_by_name()
