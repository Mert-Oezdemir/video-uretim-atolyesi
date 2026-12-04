"""Original offline blockout starter. Run only in a fresh background Blender."""
import argparse
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def box(name, location, dimensions, color):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dimensions
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.color = (*color, 1.0)
    return obj


def main():
    if not bpy.app.background:
        raise RuntimeError("Run in a separate background Blender process.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    dest = args.output.resolve()
    if dest.suffix.lower() != ".blend":
        parser.error("--output must end with .blend")
    if dest.exists():
        raise FileExistsError(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.color_type = "OBJECT"
    scene.display.shading.light = "STUDIO"
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.render.fps_base = 1.0
    scene.frame_start = 1
    scene.frame_end = 192
    box("Floor", (0, 0, -.1), (8, 14, .2), (.48, .48, .48))
    box("Left wall", (-4, 0, 1.5), (.2, 14, 3), (.68, .68, .68))
    box("Right wall", (4, 0, 1.5), (.2, 14, 3), (.68, .68, .68))
    box("Far wall", (0, 7, 1.5), (8, .2, 3), (.65, .65, .65))
    box("Display", (2.5, 2, .65), (1.1, 1.3, 1.3), (.8, .65, .2))
    body = box("Actor A body", (-2.4, 4, .75), (.55, .4, 1.5), (.25, .48, .8))
    head = box("Actor A head", (-2.4, 4, 1.72), (.42, .42, .42), (.25, .48, .8))
    # Keep body and head positions synchronized by keyframing each one.
    for frame, x in [(1, -2.4), (48, -2.4), (144, 2.4), (192, 2.4)]:
        for actor in (body, head):
            actor.location.x = x
            actor.keyframe_insert(data_path="location", frame=frame)
    box("Actor B body", (2.6, .8, .75), (.55, .4, 1.5), (.8, .35, .22))
    box("Actor B head", (2.6, .8, 1.72), (.42, .42, .42), (.8, .35, .22))
    bpy.ops.object.camera_add(location=(0, -5, 1.65))
    camera = bpy.context.object
    camera.name = "Operator_Camera"
    camera.rotation_euler = (Vector((0, 4, 1.55)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.lens = 35
    scene.camera = camera
    camera.keyframe_insert(data_path="location", frame=1)
    camera.keyframe_insert(data_path="rotation_euler", frame=1)
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(dest))
    print("Saved blockout:", dest)


if __name__ == "__main__":
    main()
