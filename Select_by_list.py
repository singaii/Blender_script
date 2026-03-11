import bpy


# SELECTION PAR NOM D'OBJET

# Liste de mots à utiliser pour la sélection
liste_mots = ["Arbre", "Proxy", "Railing", "Furnishing", "FlowTerminal", "Bardage"]

# Boucle à travers tous les objets sélectionnés
for obj in bpy.data.objects:
    # Vérifie si l'objet correspond à un mot de la liste
    if any(word in obj.name for word in liste_mots):
        # Sélectionne l'objet
        obj.select_set(True)
        

# SELECTION PAR NOM DE MATERIAUX

# Liste de mots à utiliser pour la sélection
liste_mots = ["Herbe", "matériau2", "matériau3"]

# Boucle à travers tous les objets sélectionnés
for obj in bpy.data.objects:
    # Boucle à travers tous les matériaux de l'objet
    for mat in obj.material_slots:
        # Vérifie si le nom du matériau contient un mot de la liste
        if any(word in mat.name for word in liste_mots):
            # Sélectionne l'objet
            obj.select_set(True)
