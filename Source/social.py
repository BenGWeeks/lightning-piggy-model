"""GitHub social preview. All layout measurements use a 1280 × 640 frame."""

import bpy as b


def arrange(camera, floor, fonts):
    scene = b.context.scene
    scene.render.resolution_y = scene.render.resolution_x // 2
    scene.render.image_settings.color_mode = "RGB"
    camera.data.lens = 45.5
    camera.data.shift_x = -0.225
    camera.data.shift_y = -0.011
    surface = floor.node_tree.nodes["Principled BSDF"]
    surface.inputs["Base Color"].default_value = (0.006, 0.013, 0.05, 1)
    surface.inputs["Roughness"].default_value = 0.86
    surface.inputs["Specular IOR Level"].default_value = 0.08
    # Camera-space lettering remains sharp and does not light the product.
    unit = camera.data.sensor_width / camera.data.lens * 2 / 1280

    def paint(name, rgb):
        m = b.data.materials.new(name)
        m.use_nodes = True
        tree = m.node_tree
        emission = tree.nodes.new("ShaderNodeEmission")
        emission.inputs["Color"].default_value = (*rgb, 1)
        tree.links.new(emission.outputs[0], tree.nodes["Material Output"].inputs[0])
        return m

    def add(data, material, x, y):
        obj = b.data.objects.new(data.name, data)
        scene.collection.objects.link(obj)
        obj.parent = camera
        obj.location = (
            (x - 640 + 1280 * camera.data.shift_x) * unit,
            (320 - y + 1280 * camera.data.shift_y) * unit,
            -2,
        )
        obj.scale = (unit,) * 3
        obj.visible_shadow = obj.visible_diffuse = obj.visible_glossy = False
        data.materials.append(material)

    def title(words, x, y, size, material, bold=True):
        data = b.data.curves.new(words, "FONT")
        data.body, data.font, data.size = words, fonts[bold], size
        data.space_character = 0.945 if bold else 1
        add(data, material, x, y)

    def bolt(x, y, scale, material):
        pts = [(20, 0), (60, 0), (35, 37), (59, 37), (6, 104), (20, 56), (0, 56)]
        mesh = b.data.meshes.new("Lightning")
        mesh.from_pydata(
            [(u * scale, -v * scale, 0) for u, v in pts],
            [],
            [list(reversed(range(len(pts))))],
        )
        add(mesh, material, x, y)

    white = paint("Ice", (0.94, 0.97, 1.0))
    pink = paint("Candy", (1, 0.152, 0.335))
    pale = paint("Mist", (0.64, 0.76, 1))
    amber = paint("Lightning", (1, 0.48, 0.018))
    title("Lightning", 66, 253, 147, white)
    title("Piggy", 64, 400, 180, pink)
    bolt(426, 302, 1.04, amber)
    title("3D Printable Bitcoin Piggy Bank", 74, 491, 40, pale, False)
