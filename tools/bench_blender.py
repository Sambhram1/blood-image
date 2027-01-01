"""The scenes of scenes/src/bench.blood in Blender's Cycles, to compare light and speed.

    blender -b --factory-startup -P tools/bench_blender.py -- studio 64 out/blender_studio.exr [seed]

Blender is only a yardstick here; no picture of this project is made with it.
"""
import math, os, sys, time
import bpy

name, samples, path = sys.argv[sys.argv.index("--") + 1:][:3]
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
at = lambda x, y, z: (x, -z, y)  # photon has y up, Blender has z up


def material(kind, **inputs):
    m = bpy.data.materials.new(kind)
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    n = t.nodes.new(kind)
    for k, v in inputs.items():
        n.inputs[k.replace("_", " ")].default_value = v
    t.links.new(n.outputs[0], t.nodes.new("ShaderNodeOutputMaterial").inputs["Surface"])
    return m, n


def mesh(points, faces, m):
    d = bpy.data.meshes.new("m")
    d.from_pydata(points, [], faces)
    d.materials.append(m)
    scene.collection.objects.link(bpy.data.objects.new("o", d))


def ball(center, radius, m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=radius, location=at(*center))
    bpy.ops.object.shade_smooth()
    bpy.context.object.data.materials.append(m)


chalk = lambda c: material("ShaderNodeBsdfDiffuse", Color=(*c, 1))[0]
mesh([at(-20, 0, 20), at(20, 0, 20), at(20, 0, -20), at(-20, 0, -20)], [(0, 1, 2, 3)], chalk((0.5, 0.5, 0.5)))


def fur(count, co, radius):
    hair = bpy.data.hair_curves.new("coat")
    hair.add_curves([3] * count)
    hair.points.foreach_set("position", co)
    hair.points.foreach_set("radius", [radius] * (count * 3))
    m, node = material("ShaderNodeBsdfHairPrincipled", Roughness=0.3, Radial_Roughness=0.35, Coat=0.0, IOR=1.55, Offset=math.radians(2))
    node.model = "CHIANG"
    node.parametrization = "COLOR"
    node.inputs["Color"].default_value = (0.7, 0.4, 0.15, 1)
    hair.materials.append(m)
    scene.collection.objects.link(bpy.data.objects.new("coat", hair))


if name == "strand":
    fur(1, [*at(-3, 0.6, 0), *at(0, 1.35, 0), *at(3, 2.1, 0)], 0.3)
elif name == "fur":
    ball((0, 1.5, 0), 1.2, chalk((0.05, 0.03, 0.02)))
    count = 150000
    co = []
    for i in range(count):
        up = 1 - (i * 2 + 1) / count
        turn = (i * 0.6180339887498949) % 1.0 * math.tau
        wide = math.sqrt(1 - up * up)
        n = (wide * math.cos(turn), up, wide * math.sin(turn))
        a = (n[0] * up, n[1] * up - 1, n[2] * up)
        k = math.sqrt(sum(v * v for v in a)) or 1
        a = tuple(v / k for v in a)
        long = 0.22 + 0.1 * math.sin(i * 0.37)
        root = tuple(m + v * 1.2 for m, v in zip((0, 1.5, 0), n))
        for f, g in ((0, 0), (0.3, 0.35), (0.6, 0.7)):
            co.extend(at(*(r + v * long * f + w * long * g for r, v, w in zip(root, n, a))))
    fur(count, co, 0.004)
else:
    ball((-2.2, 1, 0), 1, chalk((0.7, 0.15, 0.1)))
    metal, node = material("ShaderNodeBsdfAnisotropic", Color=(0.9, 0.7, 0.4, 1), Roughness=0.3)
    node.distribution = "MULTI_GGX"
    ball((0, 1, 0), 1, metal)
    ball((2.2, 1, 0), 1, material("ShaderNodeBsdfGlass", Color=(1, 1, 1, 1), Roughness=0.0, IOR=1.5)[0])

import mathutils
aim = lambda a, b: (mathutils.Vector(at(*b)) - mathutils.Vector(at(*a))).to_track_quat("-Z", "Y")
lamp = bpy.data.lights.new("lamp", "AREA")
lamp.shape, lamp.size = "SQUARE", 2
lamp.energy = 12 * math.pi * 4  # radiance times pi times area
o = bpy.data.objects.new("lamp", lamp)
o.location, o.rotation_mode, o.rotation_quaternion = at(-4, 6, 4), "QUATERNION", aim((-4, 6, 4), (0, 0, 0))
scene.collection.objects.link(o)
world = bpy.data.worlds.new("sky")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.3, 0.3, 0.3, 1)
scene.world = world
camera = bpy.data.cameras.new("camera")
camera.lens, camera.sensor_width = 45, 36
o = bpy.data.objects.new("camera", camera)
o.location, o.rotation_mode, o.rotation_quaternion = at(0, 2.6, 9), "QUATERNION", aim((0, 2.6, 9), (0, 1, 0))
scene.collection.objects.link(o)
scene.camera = o

scene.render.engine = "CYCLES"
c = scene.cycles
c.device, c.samples, c.use_adaptive_sampling, c.use_denoising = "CPU", int(samples), False, False
c.seed = int((sys.argv[sys.argv.index("--") + 4:] or [0])[0])
c.max_bounces = c.diffuse_bounces = c.glossy_bounces = c.transmission_bounces = int(os.environ.get("PHOTON_BOUNCES", 12))
c.sample_clamp_indirect, c.sample_clamp_direct, c.blur_glossy = 5, 0, 0
c.caustics_reflective = c.caustics_refractive = True
c.pixel_filter_type = "BOX"
r = scene.render
r.resolution_x, r.resolution_y, r.resolution_percentage, r.filepath = 960, 540, 100, path
r.image_settings.file_format = "OPEN_EXR"
r.image_settings.color_mode, r.image_settings.color_depth, r.image_settings.exr_codec = "RGB", "32", "NONE"
scene.cycles_curves.shape = "RIBBONS"  # like photon's hairs: flat, facing the ray
r.use_persistent_data = True
bpy.context.view_layer.update()
t = time.perf_counter()
bpy.ops.render.render(write_still=True)
print(f"cycles {name}: {samples} samples in {time.perf_counter() - t:.2f} s, setup included")
