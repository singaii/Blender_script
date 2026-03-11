import bpy

# SELECTION PAR NOM D'OBJET

# Liste de mots à utiliser pour la sélection
liste_mots = ["Window", "Door", "Vitré"]

# Boucle à travers tous les objets sélectionnés
for obj in bpy.data.objects:
    # Vérifie si l'objet correspond à un mot de la liste
    if any(word in obj.name for word in liste_mots):
        # Sélectionne l'objet
        obj.select_set(True)


geonode_source = "Simple_Bounding_Box"

# Boucle à travers tous les objets sélectionnés
for obj in bpy.context.selected_objects:
    # Ajoute un modificateur Geometry Nodes à l'objet
    mod = obj.modifiers.new(name='Geometry Node', type='NODES')
    obj.modifiers.active.node_group = bpy.data.node_groups[geonode_source]

