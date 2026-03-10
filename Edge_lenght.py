# calcule la taille totale des edges d'un mesh
# soit du mesh selectionné soit de la portion d'edge selectionner en mode edition
import bpy
import bmesh

object = bpy.context.active_object
if object.mode == 'OBJECT':
    bm = bmesh.new()
    bm.from_mesh(object.data)
else:
    bm = bmesh.from_edit_mesh(object.data)

bm.edges.ensure_lookup_table()

edge_lenght = float(0)
for edge in bm.edges:
    if edge.select:
        print(edge.calc_length())
        edge_lenght = edge_lenght + edge.calc_length()
        print (edge_lenght)
