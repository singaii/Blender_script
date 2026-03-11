# move prefix name object to new collection
import bpy


bpy.ops.object.select_all(action='DESELECT')
bpy.ops.object.select_pattern(pattern="contour*")

myCol = bpy.data.collections.new("Contour_Pont")
bpy.context.scene.collection.children.link(myCol)


# fonction de deplacement dans une collection
def move_object_to_collection(obj, coll):
    old_colls = [c for c in obj.users_collection]
    coll.objects.link(obj)
    for c in old_colls:
        c.objects.unlink(obj)

coll = bpy.data.collections["Contour_Pont"]
for obj in bpy.context.selected_objects:
    move_object_to_collection(obj, coll)

# convertit tout en mesh
for sel in bpy.context.selected_objects:
    bpy.ops.object.convert(target='MESH')

bpy.ops.object.editmode_toggle()
bpy.ops.mesh.select_all(action='TOGGLE')
bpy.ops.mesh.edge_face_add()
bpy.ops.mesh.f2()

bpy.ops.mesh.extrude_region_move(MESH_OT_extrude_region={"use_normal_flip":False, "use_dissolve_ortho_edges":False, "mirror":False}, TRANSFORM_OT_translate={"value":(0, 0, 143.325), "orient_axis_ortho":'X', "orient_type":'GLOBAL', "orient_matrix":((1, 0, 0), (0, 1, 0), (0, 0, 1)), "orient_matrix_type":'GLOBAL', "constraint_axis":(True, True, True), "mirror":False, "use_proportional_edit":False, "proportional_edit_falloff":'SMOOTH', "proportional_size":1, "use_proportional_connected":False, "use_proportional_projected":False, "snap":False, "snap_elements":{'INCREMENT'}, "use_snap_project":False, "snap_target":'CLOSEST', "use_snap_self":True, "use_snap_edit":True, "use_snap_nonedit":True, "use_snap_selectable":False, "snap_point":(0, 0, 0), "snap_align":False, "snap_normal":(0, 0, 0), "gpencil_strokes":False, "cursor_transform":False, "texture_space":False, "remove_on_cancel":False, "view2d_edge_pan":False, "release_confirm":False, "use_accurate":False, "use_automerge_and_split":False})

 

'''
bpy.ops.view3d.send_objects_to_collection(is_master_collection=False, collection_name="New Collection")

bpy.ops.outliner.collection_new(nested=True)
bpy.context.scene.collection_manager.cm_list_collection[2].name = "test"

'''

