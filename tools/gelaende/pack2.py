import bpy
p="/home/claude/work/out2/oberwil_lieli_gelaende_v2.blend"
bpy.ops.wm.open_mainfile(filepath=p)
for i in bpy.data.images:
    if i.filepath and not i.packed_file: i.pack()
bpy.ops.wm.save_as_mainfile(filepath=p,compress=True)
