"""Escena base del peine láser capilar (Corte Técnico). Blender 5.x / módulo bpy 5.x, Cycles.

  python3 escena_base.py --blend out/peine-laser.blend       arma la escena y la guarda
  python3 escena_base.py --cuadro 90 300 --salida out        renderiza cuadros sueltos (PNG)
  python3 escena_base.py --bloque 2 --salida out             renderiza un bloque y lo deja en MP4
Con Blender instalado: blender -b -P escena_base.py -- --bloque 2
  python3 escena_base.py --bloque 1 2 3 4 5 6 --unir         los seis bloques y el video entero con la voz
Opciones: --escala 50 (media resolución) · --paso 2 (15 fps) · --muestras 32

Los tiempos salen de ../voz/tiempos.json: cada acción está atada a una palabra de la locución.

1 unidad = 1 cm en el peine. Piel, folículos, mitocondrias y haces van ampliados (fuera de escala).
Eje X = largo del peine (mango hacia +X) · plano de corte en Y = 0, cámara del lado Y < 0 · Z arriba.
"""
import argparse
import json
import math
import os
import random
import subprocess
import sys

import bpy
import bmesh  # después de bpy: recién ahí existe
from mathutils import Matrix, Vector

FPS = 30
VOZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "voz")
NOMBRES = ("gancho", "diodos", "puas-flujo", "atp", "limite", "cierre")

FONDO, TITANIO, HUMO = "#0B1117", "#2A3441", "#E6EDF3"
CIAN, NARANJA, ROJO_650, PLACA = "#00E5FF", "#FF5722", "#FF2B20", "#142029"

DIODOS = range(-4, 5)  # 9 diodos, uno por cm
PIEL = -2.2  # altura de la superficie del cuero cabelludo
FOL_A, FOL_B = -2.0, 2.0  # x de cada bulbo, justo debajo de un diodo
BULBO_Z, INCLINACION = -5.0, math.radians(17)

random.seed(650)


# ───────────────────────── utilidades ─────────────────────────
def lin(hexa, a=1.0):
    c = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c) + (a,)


def coleccion(nombre):
    col = bpy.data.collections.new(nombre)
    bpy.context.scene.collection.children.link(col)
    return col


def objeto(nombre, verts, caras, mats, col, suave=True, u=None, mat_idx=None, angulo=40):
    """Crea un objeto de malla. `u` es un atributo por vértice: posición a lo largo de la pieza."""
    me = bpy.data.meshes.new(nombre)
    me.from_pydata([tuple(v) for v in verts], [], caras)
    for m in mats if isinstance(mats, (list, tuple)) else [mats]:
        me.materials.append(m)
    if mat_idx:
        me.polygons.foreach_set("material_index", mat_idx)
    if u:
        me.attributes.new("u", "FLOAT", "POINT").data.foreach_set("value", u)
    if suave:
        me.shade_smooth()
        me.set_sharp_from_angle(angle=math.radians(angulo))
    me.update()
    ob = bpy.data.objects.new(nombre, me)
    col.objects.link(ob)
    return ob


def vacio(nombre, pos, col):
    ob = bpy.data.objects.new(nombre, None)
    ob.location = pos
    ob.empty_display_size = 0.4
    col.objects.link(ob)
    return ob


def bisel(ob, ancho, seg=3):
    m = ob.modifiers.new("Bisel", "BEVEL")
    m.width, m.segments, m.limit_method, m.angle_limit = ancho, seg, "ANGLE", math.radians(50)
    return ob


def cajas(nombre, lista, mat, col, ancho=0.0):
    """Varias cajas (centro, tamaño) en un solo objeto."""
    verts, caras = [], []
    for c, t in lista:
        n = len(verts)
        for sx in (-.5, .5):
            for sy in (-.5, .5):
                for sz in (-.5, .5):
                    verts.append((c[0] + sx * t[0], c[1] + sy * t[1], c[2] + sz * t[2]))
        caras += [tuple(n + i for i in f) for f in
                  ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    ob = objeto(nombre, verts, caras, mat, col, suave=ancho > 0)
    return bisel(ob, ancho) if ancho else ob


def torno(perfil, n=40, a0=0.0, a1=2 * math.pi, cerrado=False):
    """Revoluciona un perfil (r, z) alrededor de Z. Con `cerrado`, el perfil es un anillo con espesor."""
    vuelta = abs(a1 - a0 - 2 * math.pi) < 1e-6
    pasos = n if vuelta else n + 1
    verts = [(r * math.cos(a0 + (a1 - a0) * i / n), r * math.sin(a0 + (a1 - a0) * i / n), z)
             for i in range(pasos) for r, z in perfil]
    m, caras = len(perfil), []
    for i in range(n):
        j = (i + 1) % pasos
        for k in range(m if cerrado else m - 1):
            l = (k + 1) % m
            caras.append((i * m + k, j * m + k, j * m + l, i * m + l))
    return verts, caras


def tubos(nombre, caminos, radio, mat, col, lados=8, u_normal=False, construir=True):
    """Tubos a lo largo de polilíneas. El atributo u mide el recorrido en cm (o 0–1 con u_normal)."""
    verts, caras, us = [], [], []
    for pts in caminos:
        pts = [Vector(p) for p in pts]
        largo = [0.0]
        for a, b in zip(pts, pts[1:]):
            largo.append(largo[-1] + (b - a).length)
        ref = Vector((0, 1, 0)) if abs((pts[-1] - pts[0]).normalized().y) < 0.9 else Vector((1, 0, 0))
        base = len(verts)
        for i, p in enumerate(pts):
            t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            e1 = (ref - t * ref.dot(t)).normalized()
            e2 = t.cross(e1)
            r = radio(largo[i] / largo[-1]) if callable(radio) else radio
            for k in range(lados):
                a = 2 * math.pi * k / lados
                verts.append(p + (e1 * math.cos(a) + e2 * math.sin(a)) * r)
                us.append(largo[i] / largo[-1] if u_normal else largo[i])
        for i in range(len(pts) - 1):
            for k in range(lados):
                l = (k + 1) % lados
                caras.append((base + i * lados + k, base + i * lados + l,
                              base + (i + 1) * lados + l, base + (i + 1) * lados + k))
        caras.append(tuple(base + k for k in reversed(range(lados))))
        caras.append(tuple(base + (len(pts) - 1) * lados + k for k in range(lados)))
    if not construir:
        return verts
    return objeto(nombre, verts, caras, mat, col, u=us, angulo=60)


def curva(ctrl, n=12):
    """Catmull-Rom por los puntos de control."""
    p = [Vector(c) for c in ctrl]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for i in range(1, len(p) - 2):
        for k in range(n):
            t = k / n
            out.append(0.5 * ((2 * p[i]) + (p[i + 1] - p[i - 1]) * t
                              + (2 * p[i - 1] - 5 * p[i] + 4 * p[i + 1] - p[i + 2]) * t * t
                              + (3 * p[i] - p[i - 1] - 3 * p[i + 1] + p[i + 2]) * t ** 3))
    return out + [p[-2]]


def restar(ob, *cortadores):
    """Boolean Difference con transferencia de material: la cara cortada hereda el del cortador.

    Solver Manifold (Blender 4.5+): Exact dejaba abierta la dermis y la borraba entera del render.
    """
    for c in cortadores:
        m = ob.modifiers.new("Corte", "BOOLEAN")
        m.operation, m.solver, m.object, m.material_mode = "DIFFERENCE", "MANIFOLD", c, "TRANSFER"
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm = bmesh.new()
    bm.from_mesh(me)
    abiertos = sum(not e.is_manifold for e in bm.edges)
    bm.free()
    if abiertos or not me.polygons:
        raise RuntimeError(f"El corte de {ob.name} falló: {len(me.polygons)} caras, {abiertos} bordes abiertos")
    ob.modifiers.clear()
    ob.data = me
    me.shade_smooth()
    me.set_sharp_from_angle(angle=math.radians(35))
    return ob


def soldar(ob):
    """Une vértices repetidos (polos del torno) y orienta las caras: el Boolean exige un sólido cerrado."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data)
    bm.free()
    return ob


def borrar(*obs):
    for o in obs:
        bpy.data.objects.remove(o)


# ───────────────────────── materiales ─────────────────────────
def material(nombre, color, metal=0.0, rug=0.5, **extra):
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = lin(color)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rug
    for k, v in extra.items():
        p.inputs[k.replace("_", " ")].default_value = v
    return m


def mates(nt, op, a, b=None, c=None):
    n = nt.nodes.new("ShaderNodeMath")
    n.operation = op
    for i, v in enumerate((a, b, c)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            n.inputs[i].default_value = v
        else:
            nt.links.new(v, n.inputs[i])
    return n.outputs[0]


def perilla(nt, nombre, valor):
    """Nodo Value con nombre: es el control que se anima."""
    n = nt.nodes.new("ShaderNodeValue")
    n.name = n.label = nombre
    n.outputs[0].default_value = valor
    return n.outputs[0]


def pulso(nt, frecuencia, velocidad, cola=5):
    """Cometa de 0 a 1 que corre a lo largo del atributo u. `velocidad` en pulsos por segundo."""
    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "u"
    fase = nt.nodes.new("ShaderNodeValue").outputs[0]
    fase.driver_add("default_value").driver.expression = f"frame*{velocidad / FPS:.5f}"
    x = mates(nt, "FRACT", mates(nt, "SUBTRACT", mates(nt, "MULTIPLY", at.outputs["Fac"], frecuencia), fase))
    return at.outputs["Fac"], mates(nt, "POWER", x, cola)


def senal(nombre, color=CIAN, nivel=0.0, ganancia=0.0, frecuencia=0.3, velocidad=0.8, base=PLACA):
    """Pieza que conduce: brilla `nivel` fijo más `ganancia` en los pulsos, con tope 1 para clavar el hex."""
    m = material(nombre, base, rug=0.5)
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Emission Color"].default_value = lin(color)
    _, pul = pulso(nt, frecuencia, velocidad)
    f = mates(nt, "MULTIPLY_ADD", pul, perilla(nt, "ganancia", ganancia), perilla(nt, "nivel", nivel))
    nt.links.new(mates(nt, "MINIMUM", f, 1.0), p.inputs["Emission Strength"])
    return m


def luz_visible(nombre, color, fuerza, caida=(0.8, 1.0), borde=2.0, frecuencia=2.0, velocidad=1.6, onda=0.45):
    """Luz dibujada: emisión mezclada con transparencia; se apaga entre `caida` y se ablanda en el borde."""
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    sal = nt.nodes.new("ShaderNodeOutputMaterial")
    mez = nt.nodes.new("ShaderNodeMixShader")
    tra, emi = nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Color"].default_value = lin(color)
    u, pul = pulso(nt, frecuencia, velocidad, 3)
    ram = nt.nodes.new("ShaderNodeMapRange")
    ram.interpolation_type = "SMOOTHSTEP"
    nt.links.new(u, ram.inputs["Value"])
    ram.inputs["From Min"].default_value, ram.inputs["From Max"].default_value = caida
    ram.inputs["To Min"].default_value, ram.inputs["To Max"].default_value = 1.0, 0.0
    f = mates(nt, "MULTIPLY", ram.outputs["Result"], perilla(nt, "fuerza", fuerza))
    f = mates(nt, "MULTIPLY", f, mates(nt, "MULTIPLY_ADD", pul, onda, 1 - onda))
    if borde:
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.5
        # borde > 0: más densa en el centro; borde < 0: más densa en el contorno (deja ver lo de adentro)
        cara = lw.outputs["Facing"] if borde < 0 else mates(nt, "SUBTRACT", 1.0, lw.outputs["Facing"])
        f = mates(nt, "MULTIPLY", f, mates(nt, "MULTIPLY_ADD", mates(nt, "POWER", cara, abs(borde)), 0.93, 0.07))
    nt.links.new(f, mez.inputs[0])
    nt.links.new(tra.outputs[0], mez.inputs[1])
    nt.links.new(emi.outputs[0], mez.inputs[2])
    nt.links.new(mez.outputs[0], sal.inputs["Surface"])
    return m


def crear_materiales():
    M = dict(
        titanio=material("TITANIO", TITANIO, 0.75, 0.35),
        humo=material("HUMO_CORTE", HUMO, 0.0, 0.6),
        metal=material("METAL_CLARO", "#AEB9C4", 0.9, 0.3),
        oscuro=material("PLASTICO_OSCURO", "#10181F", 0.0, 0.45),
        placa=material("PLACA_PCB", PLACA, 0.1, 0.5),
        celda=material("CELDA", "#46566A", 0.5, 0.4),
        pua=material("PUA_TRANSLUCIDA", "#DCEBF5", 0.0, 0.12, Transmission_Weight=0.85, IOR=1.49, Emission_Color=lin(CIAN), Emission_Strength=0.0),
        epidermis=material("EPIDERMIS", "#7F97AA", 0.0, 0.45, Alpha=0.55),
        dermis=material("DERMIS", "#1D2935", 0.0, 0.8),
        hipodermis=material("HIPODERMIS", "#151E28", 0.0, 0.85),
        vaina=material("VAINA_FOLICULO", "#5B6F82", 0.0, 0.55),
        pelo=material("PELO", "#8395A6", 0.1, 0.4),
        mito=material("MITOCONDRIA", "#A9C4D4", 0.0, 0.3, Alpha=0.3),
        led=material("LED_PLASTICO", "#8C6150", 0.0, 0.3, Emission_Color=lin(NARANJA), Emission_Strength=0.45),
        pista=senal("SENAL_PISTAS", nivel=0.35, ganancia=0.9, frecuencia=0.35, velocidad=1.0),
        capilar=senal("SENAL_CAPILARES", nivel=0.14, ganancia=0.5, frecuencia=0.28, velocidad=0.9, base="#245060"),
        cresta=senal("SENAL_ATP", nivel=0.06, frecuencia=1.0, velocidad=0.7, base="#315665"),
        atp=senal("PARTICULA_ATP", nivel=1.0),
        lente=senal("LENTE_DIODO", nivel=0.0, base="#05080B"),
        nucleo=luz_visible("HAZ_NUCLEO_650", ROJO_650, 1.0, (0.86, 1.0), borde=0, onda=0.25),
        aura=luz_visible("HAZ_AURA", CIAN, 0.95, (0.80, 1.0), borde=-0.8, onda=0.35),
        cono=luz_visible("CONO_LED", NARANJA, 0.34, (0.30, 1.0), borde=1.0, onda=0.0),
        rebote=luz_visible("REBOTE", NARANJA, 1.0, (0.35, 1.0), borde=0.5, frecuencia=1.0, velocidad=1.5, onda=0.6),
    )
    # Folículo B: del gris al naranja de falla con una sola perilla.
    f = material("FOLICULO_B", "#4A5866", 0.0, 0.55)
    nt, p = f.node_tree, f.node_tree.nodes["Principled BSDF"]
    mezcla = nt.nodes.new("ShaderNodeMix")
    mezcla.data_type = "RGBA"
    mezcla.inputs["A"].default_value, mezcla.inputs["B"].default_value = lin("#4A5866"), lin(NARANJA)
    falla = perilla(nt, "falla", 0.0)
    nt.links.new(falla, mezcla.inputs["Factor"])
    nt.links.new(mezcla.outputs["Result"], p.inputs["Base Color"])
    p.inputs["Emission Color"].default_value = lin(NARANJA)
    nt.links.new(mates(nt, "MULTIPLY", falla, 0.45), p.inputs["Emission Strength"])
    M["foliculo_b"] = f
    return M


# ───────────────────────── geometría ─────────────────────────
def perfil_peine(x, pared=0.0):
    """Sección del cuerpo en x: centro en Z, medio ancho y medio alto."""
    def mezcla(a, b, t):
        t = max(0.0, min(1.0, t))
        return a + (b - a) * (3 * t * t - 2 * t ** 3)
    zc = 1.5 + 0.006 * max(0.0, x - 5) ** 2
    a = mezcla(1.6, 1.15, (x - 4.6) / 2) + mezcla(0, 0.18, (x - 7) / 3)
    b = mezcla(1.5, 1.02, (x - 4.6) / 2) + mezcla(0, 0.16, (x - 7) / 3)
    x0, x1, r = -5.4 + pared, 15.0 - pared, 1.1
    d = min(x - x0, x1 - x)
    s = 1.0 if d >= r else math.sqrt(max(0.0, 1 - (1 - d / r) ** 2))
    return zc, max(0.0, a - pared) * (0.35 + 0.65 * s), max(0.0, b - pared) * (0.35 + 0.65 * s)


def cuerpo(nombre, mat, col, pared=0.24, lados=72):
    """Carcasa hueca: piel exterior e interior cerradas."""
    verts, caras = [], []
    for capa, w in enumerate((0.0, pared)):
        x0, x1, r = -5.4 + w, 15.0 - w, 1.1
        xs = [x0 + r * (1 - math.cos(math.pi / 2 * i / 10)) for i in range(10)]
        xs += [x0 + r + (x1 - x0 - 2 * r) * i / 60 for i in range(61)]
        xs += [x1 - r * (1 - math.cos(math.pi / 2 * i / 10)) for i in reversed(range(10))]
        base = len(verts)
        for x in xs:
            zc, a, b = perfil_peine(x, w)
            for k in range(lados):
                t = 2 * math.pi * k / lados
                c, s = math.cos(t), math.sin(t)
                e = 2 / 3.4
                verts.append((x, a * math.copysign(abs(c) ** e, c), zc + b * math.copysign(abs(s) ** e, s)))
        fs = []
        for i in range(len(xs) - 1):
            for k in range(lados):
                l = (k + 1) % lados
                fs.append((base + i * lados + k, base + i * lados + l, base + (i + 1) * lados + l, base + (i + 1) * lados + k))
        fs.append(tuple(base + k for k in reversed(range(lados))))
        fs.append(tuple(base + (len(xs) - 1) * lados + k for k in range(lados)))
        caras += fs if capa == 0 else [tuple(reversed(f)) for f in fs]  # la interior mira hacia el hueco
    return objeto(nombre, verts, caras, mat, col)


def crear_peine(M):
    col = coleccion("PEINE")
    # Carcasa partida al 50 % por el plano Y = 0
    tras, fren = cuerpo("CARCASA_TRASERA", M["titanio"], col), cuerpo("CARCASA_FRONTAL", M["titanio"], col)
    ct = cajas("CORTE_A", [((5, -10, 2), (60, 20, 30))], M["humo"], col)
    cf = cajas("CORTE_B", [((5, 10, 2), (60, 20, 30))], M["humo"], col)
    restar(tras, ct), restar(fren, cf)
    borrar(ct, cf)
    bisel(tras, 0.03, 2), bisel(fren, 0.03, 2)

    # Bandeja óptica: cortada más adelante que la carcasa, para que se lean las dos capas
    cajas("BANDEJA_OPTICA", [((0, 0.1, 0.03), (9.7, 1.6, 0.3))], M["titanio"], col, 0.06)
    cajas("BANDEJA_CORTE", [((0, -0.705, 0.03), (9.56, 0.012, 0.19))], M["humo"], col)

    # Placa PCB, de frente a cámara
    yp = 0.36
    cajas("PLACA_PCB", [((0.7, yp + 0.06, 1.87), (10.6, 0.12, 1.5))], M["placa"], col, 0.03)
    cajas("PLACA_BORDE", [((0.7, yp + 0.06, 2.63), (10.4, 0.09, 0.02)), ((0.7, yp + 0.06, 1.11), (10.4, 0.09, 0.02))], M["humo"], col)
    cajas("MICROCONTROLADOR", [((0, yp - 0.07, 2.1), (0.95, 0.14, 0.72))], M["oscuro"], col, 0.03)
    cajas("MICRO_MARCA", [((-0.34, yp - 0.145, 2.33), (0.07, 0.01, 0.07))], M["humo"], col)
    patas = [((x * 0.105, yp - 0.03, z), (0.045, 0.05, 0.14)) for x in range(-4, 5) for z in (1.71, 2.49)]
    patas += [((s * 0.52, yp - 0.03, 2.1 + k * 0.13), (0.12, 0.05, 0.045)) for s in (-1, 1) for k in range(-2, 3)]
    cajas("MICRO_PATAS", patas, M["metal"], col)
    smd = [(x, z) for x in (-3.9, -3.2, -2.5, -1.8) for z in (1.95, 2.35)] + [(x, 2.02) for x in (1.5, 2.2, 2.9, 3.6, 4.3)]
    cajas("SMD_CUERPO", [((x, yp - 0.05, z), (0.24, 0.1, 0.15)) for x, z in smd], M["oscuro"], col, 0.01)
    cajas("SMD_BORNES", [((x + s * 0.15, yp - 0.05, z), (0.07, 0.11, 0.16)) for x, z in smd for s in (-1, 1)], M["metal"], col)
    yt, pistas = yp - 0.012, []
    for i in DIODOS:  # del micro a cada diodo, sin cruces: el más lejano gira primero
        zl, xs = 1.60 - 0.075 * (4 - abs(i)), i * 0.105
        pistas.append([(xs, yt, 1.68), (xs, yt, zl), (i, yt, zl), (i, yt, 1.14)] if i else [(0, yt, 1.68), (0, yt, 1.14)])
    for z, zm in ((2.45, 2.23), (1.78, 1.97)):  # alimentación desde la batería
        pistas.append([(5.9, yt, z), (1.15, yt, z), (0.9, yt, zm), (0.56, yt, zm)])
    for z in (1.95, 2.35):
        pistas.append([(-0.56, yt, 2.1 + (z - 2.1) * 0.5), (-1.2, yt, z), (-4.3, yt, z)])
    tubos("PISTAS", pistas, 0.022, M["pista"], col, 6)

    # Batería, etiqueta y conectores
    zb = perfil_peine(9.7)[0]
    cajas("BATERIA", [((9.7, 0.12, zb), (5.2, 0.9, 1.36))], M["celda"], col, 0.16)
    cajas("BATERIA_ETIQUETA", [((9.9, -0.335, zb), (3.5, 0.012, 0.9))], M["humo"], col)
    cajas("BATERIA_FRANJA", [((8.32, -0.345, zb), (0.34, 0.012, 0.9))], M["oscuro"], col)
    for texto, x, z, tam in (("Li-ion", 8.75, zb - 0.12, 0.62), ("+", 8.235, zb - 0.1, 0.36)):
        c = bpy.data.curves.new("TXT_" + texto, "FONT")
        c.body, c.size, c.extrude = texto, tam, 0.004
        o = bpy.data.objects.new("TXT_" + texto, c)
        o.location, o.rotation_euler = (x, -0.355, z), (math.pi / 2, 0, 0)
        c.materials.append(M["oscuro"] if tam > 0.5 else M["humo"])
        col.objects.link(o)
    cajas("CONECTORES", [((7.02, 0.1, zb + s * 0.36), (0.2, 0.3, 0.26)) for s in (-1, 1)]
          + [((5.78, yp - 0.05, z), (0.34, 0.14, 0.2)) for z in (2.45, 1.78)], M["metal"], col, 0.03)
    for s, z, mat in ((1, 2.45, "pista"), (-1, 1.78, "metal")):
        tubos(f"CABLE_{'POS' if s > 0 else 'NEG'}", [curva([(6.95, 0.1, zb + s * 0.36), (6.6, 0.0, zb + s * 0.38),
              (6.3, 0.1, z + 0.04 * s), (5.9, yp - 0.06, z)])], 0.055, M[mat], col, 10)

    # Diodos láser: cápsula metálica, base y lente
    vv, cc = [], []
    lv, lc = [], []
    perf = [(0, 1.0), (0.37, 1.0), (0.37, 0.9), (0.29, 0.88), (0.29, 0.26), (0.26, 0.2), (0, 0.2)]
    lent = [(0, -0.20), (0.07, -0.19), (0.13, -0.15), (0.13, -0.11)]
    for i in DIODOS:
        for (p, dv, dc) in ((perf, vv, cc), (lent, lv, lc)):
            v, c = torno(p, 28)
            n = len(dv)
            dv += [(a + i, b, z) for a, b, z in v]
            dc += [tuple(reversed([n + q for q in f])) if p is perf else tuple(n + q for q in f) for f in c]
    fijos = len([1 for _ in torno(perf, 28)[0]])
    for i in DIODOS:  # cada diodo es un objeto aparte: el del centro se cambia por el LED en la falla
        k = i + 4
        nc = len(cc) // 9
        objeto(f"DIODO_{k + 1}", vv[k * fijos:(k + 1) * fijos], [tuple(q - k * fijos for q in f) for f in cc[k * nc:(k + 1) * nc]],
               M["metal"], col, angulo=30)
    objeto("LENTES_DIODOS", lv, lc, M["lente"], col)
    tubos("PINES_DIODOS", [[(i + d, 0, 0.98), (i + d, 0.02, 1.1), (i + d, yp - 0.02, 1.2)] for i in DIODOS for d in (-0.13, 0, 0.13)],
          0.022, M["metal"], col, 6)

    # Púas guía translúcidas, a ambos lados de la línea de diodos
    zt, zp, r0, r1 = -0.1, PIEL + 0.06, 0.17, 0.11
    perf = [(0, zt), (r0, zt)] + [(r0 + (r1 - r0) * k / 6, zt + (zp + r1 - zt) * k / 6) for k in range(1, 7)]
    perf += [(r1 * math.cos(t), zp + r1 - r1 * math.sin(t)) for t in (math.pi / 2 * k / 5 for k in range(1, 6))]
    pv, pc = [], []
    for y in (-0.5, 0.55):
        for k in range(10):
            v, c = torno(perf, 20)
            n = len(pv)
            pv += [(a + k - 4.5, b + y, z) for a, b, z in v]
            pc += [tuple(reversed([n + q for q in f])) for f in c]
    objeto("PUAS_GUIA", pv, pc, M["pua"], col)
    return col


def crear_haces(M):
    col = coleccion("HACES")
    for i in DIODOS:
        e = vacio(f"HAZ_{i + 5}", (i, -0.03, -0.14), col)
        for nombre, r, mat in (("NUCLEO", 0.032, "nucleo"), ("AURA", 0.12, "aura")):
            o = tubos(f"HAZ_{i + 5}_{nombre}", [[(0, 0, -k / 24) for k in range(25)]], r, M[mat], col, 16, True)
            o.parent = e
            o.visible_shadow = False
    # LED genérico y su cono (solo en el bloque 5, en el lugar del diodo central)
    domo = [(0, 1.0), (0.42, 1.0), (0.42, 0.86), (0.34, 0.86), (0.34, 0.2)]
    domo += [(0.34 * math.cos(t), 0.2 - 0.34 * math.sin(t)) for t in (math.pi / 2 * k / 8 for k in range(1, 9))]
    v, c = torno(domo, 32)
    objeto("LED_GENERICO", v, [tuple(reversed(f)) for f in c], M["led"], col)
    e = vacio("CONO", (0, -0.03, -0.14), col)
    o = tubos("CONO_LED", [[(0, 0, -k / 24) for k in range(25)]], lambda u: 0.20 + 1.45 * u, M["cono"], col, 40, True)
    o.parent, o.visible_shadow = e, False
    # Rebote del haz en el folículo sellado
    e = vacio("REBOTE", (FOL_B, -0.03, PIEL + 0.2), col)
    for k, g in enumerate((-58, -32, 30, 56)):
        d = Vector((math.sin(math.radians(g)), -0.12, math.cos(math.radians(g))))
        o = tubos(f"REBOTE_{k + 1}", [[d * (1.5 * j / 12) for j in range(13)]], 0.045, M["rebote"], col, 10, True)
        o.parent, o.visible_shadow = e, False
    return col


def eje_foliculo(bulbo_x, lado):
    """Matriz que lleva el torno (eje Z) al folículo inclinado. `lado` es hacia dónde sale el pelo."""
    return Matrix.Translation((bulbo_x, 0, BULBO_Z)) @ Matrix.Rotation(lado * INCLINACION, 4, "Y")


def crear_foliculo(nombre, x, lado, esc, M, mat, col, tapa):
    """Media vaina en corte. Devuelve el sólido exterior, que se usa para vaciar los bloques de piel."""
    alto = (PIEL - BULBO_Z) / math.cos(INCLINACION) + 0.02
    def contorno(w):
        p = []
        for k in range(33):  # bulbo
            t = math.pi * (0.5 - k / 32 * 0.72)
            p.append(((0.72 * esc - w) * max(0.0, math.cos(t)), -(0.72 * esc - w) * math.sin(t)))
        cuello = 0.30 * (0.6 + 0.4 * esc) - w
        union = [(p[-1][0], 0, p[-1][1]), (cuello + 0.07, 0, 0.85 * esc + 0.05), (cuello, 0, 1.5), (cuello, 0, 2.2), (cuello + 0.03, 0, alto)]
        return p + [(q.x, q.z) for q in curva(union, 6)[1:]]
    ext, inte = contorno(0.0), contorno(0.11)
    mx = eje_foliculo(x, lado)
    anillo = ext + list(reversed(inte))
    v, c = torno(anillo, 28, 0, math.pi, True)
    idx = [0] * len(c)
    m = len(anillo)  # tapas del corte: cinta entre contorno exterior e interior, en blanco humo
    for base in (0, 28 * m):
        for k in range(len(ext) - 1):
            f = (base + k, base + k + 1, base + m - 2 - k, base + m - 1 - k)
            c.append(f if base else tuple(reversed(f)))
            idx.append(1)
    ob = soldar(objeto(nombre, [mx @ Vector(p) for p in v], c, [mat, M["humo"]], col, mat_idx=idx))
    ob.location.y = -0.006  # apenas por delante del plano de corte
    v, c = torno([(r * 1.002, z) for r, z in ext] + [(ext[-1][0], alto + 0.6), (0, alto + 0.6)], 28)
    hueco = soldar(objeto("HUECO_" + nombre, [mx @ Vector(p) for p in v], c, M["dermis"], col))
    if tapa:  # relleno fibroso de la vaina y sello de la boca
        v, c = torno([(r * 0.985, z) for r, z in inte], 28, 0, math.pi)
        m2 = len(inte)
        c += [(k, k + 1, 28 * m2 + k + 1, 28 * m2 + k) for k in range(m2 - 1)]
        objeto(nombre + "_FIBROSIS", [mx @ Vector(p) for p in v], c, mat, col)
        bx = (mx @ Vector((0, 0, alto))).x
        perf = [(0, 0.17), (0.5, 0.16), (0.85, 0.11), (1.05, 0.03), (1.08, -0.05)]
        v, c = torno(perf, 40)
        objeto(nombre + "_SELLO", [(px * 1.25 + (bx + x) / 2, max(py, -0.02), pz + PIEL) for px, py, pz in v], c, mat, col)
    return hueco


def crear_piel(M):
    col = coleccion("CUERO_CABELLUDO")
    huecos = [crear_foliculo("FOLICULO_A", FOL_A, -1, 1.0, M, M["vaina"], col, False),
              crear_foliculo("FOLICULO_B", FOL_B, 1, 0.72, M, M["foliculo_b"], col, True)]
    x, y = 11.4, 3.0
    for nombre, z0, z1, mat in (("EPIDERMIS", PIEL, -2.62, "epidermis"), ("DERMIS", -2.63, -6.1, "dermis"),
                                ("HIPODERMIS", -6.11, -7.3, "hipodermis")):
        b = cajas(nombre, [((0, y / 2, (z0 + z1) / 2), (x, y, z0 - z1))], M[mat], col)
        if nombre != "HIPODERMIS":
            restar(b, *huecos)
        bisel(b, 0.05, 2)
    borrar(*huecos)
    # Cara cortada de la epidermis en blanco humo: la línea que dice «acá empieza la piel»
    bordes = []
    bocas = sorted((eje_foliculo(fx, l) @ Vector((0, 0, (-2.41 - BULBO_Z) / math.cos(INCLINACION)))).x for fx, l in ((FOL_A, -1), (FOL_B, 1)))
    lim = [-5.66, bocas[0] - 0.36, bocas[0] + 0.36, bocas[1] - 0.33, bocas[1] + 0.33, 5.66]
    for a, b in zip(lim[::2], lim[1::2]):
        bordes.append((((a + b) / 2, -0.004, -2.41), (b - a, 0.012, 0.34)))
    cajas("EPIDERMIS_CORTE", bordes, M["humo"], col)

    # Pelo del folículo A: fino y corto; con «crecimiento» se engrosa y se alarga
    mx = eje_foliculo(FOL_A, -1)
    def pelo_a(largo, r):
        pts = [mx @ Vector((0, 0, z)) for z in (-0.15, 0.3, 1.0, 2.0, 2.9)]
        pts += [mx @ Vector((-0.10 * largo ** 2 * t * t, 0, 2.9 + largo * t)) for t in (0.35, 0.7, 1.0)]
        return curva(pts, 8), (lambda u: r * (1.9 - 9 * u if u < 0.1 else 1.0) * (1 if u < 0.85 else max(0.15, 1 - (u - 0.85) * 5.5)))
    c0, r0 = pelo_a(1.1, 0.065)
    c1, r1 = pelo_a(1.9, 0.105)
    o = tubos("PELO_A", [c0], r0, M["pelo"], col, 12)
    clave_forma(o, "crecimiento", tubos("", [c1], r1, None, None, 12, construir=False))

    # Cabello suelto: cruza la luz y las púas lo apartan en grupos
    antes, despues = [], []
    for _ in range(95):
        xr, yr = random.uniform(-5.3, 5.3), random.choice((random.uniform(0.05, 0.5), random.uniform(0.3, 2.7)))
        if 0.9 < xr < 3.5 and yr < 1.2:
            continue  # sobre el folículo cerrado no sale pelo
        alto, lado = random.uniform(1.1, 1.8), random.choice((-1, 1))
        grupo = math.floor(xr) + 0.5
        xf = grupo + random.uniform(-0.17, 0.17)
        antes.append(curva([(xr, yr, PIEL - 0.05), (xr + lado * 0.15, yr - 0.05, PIEL + alto * 0.45),
                            (xr + lado * 0.6, yr - 0.15, PIEL + alto * 0.85), (xr + lado * 1.15, yr - 0.25, PIEL + alto)], 5))
        despues.append(curva([(xr, yr, PIEL - 0.05), ((xr + xf * 2) / 3, yr + 0.05, PIEL + alto * 0.4),
                              (xf, yr + 0.12, PIEL + alto * 0.8), (xf + random.uniform(-0.05, 0.05), yr + 0.2, PIEL + alto * 1.1)], 5))
    fino = lambda u: 0.028 * (1 - 0.6 * u)
    o = tubos("CABELLO", antes, fino, M["pelo"], col, 6)
    clave_forma(o, "separado", tubos("", despues, fino, None, None, 6, construir=False))

    # Capilares: dos vasos profundos, el plexo bajo la epidermis y los lazos que abrazan el bulbo A
    def onda(z, amp, paso, y=-0.02):
        return curva([(-5.6 + k * paso, y, z + amp * math.sin(k * 1.7)) for k in range(int(11.2 / paso) + 1)], 8)
    bx = FOL_A
    lazo = lambda s, r: curva([(bx + s * 2.2, -0.02, -6.42), (bx + s * 1.35, -0.03, -6.05), (bx + s * (r + 0.18), -0.04, -5.3),
                               (bx + s * (r + 0.02) - 0.05, -0.04, -4.7), (bx + s * 0.62 - 0.22, -0.04, -4.05),
                               (bx + s * 0.50 - 0.48, -0.04, -3.3), (bx + s * 0.9 - 0.7, -0.02, -2.95)], 10)
    papila = curva([(bx - 0.5, -0.02, -6.45), (bx - 0.14, -0.06, -5.95), (bx - 0.13, -0.1, -5.45), (bx, -0.1, -5.2),
                    (bx + 0.13, -0.1, -5.45), (bx + 0.14, -0.06, -5.95), (bx + 0.5, -0.02, -6.75)], 10)
    tubos("CAPILARES", [onda(-6.45, 0.07, 0.8), onda(-6.8, 0.06, 0.7)], 0.05, M["capilar"], col, 10)
    tubos("CAPILARES_BULBO", [lazo(-1, 0.80), lazo(1, 0.80), papila], 0.03, M["capilar"], col, 10)
    tubos("CAPILARES_FINOS", [onda(-2.95, 0.05, 0.55)[:34]], 0.03, M["capilar"], col, 8)

    # Mitocondrias del bulbo A: cápsula translúcida con crestas que se encienden
    for k, (dx, dz, g) in enumerate(((-0.38, 0.08, 62), (0.41, -0.02, -78), (-0.27, -0.35, 20), (0.27, -0.36, -20), (0.20, 0.33, -52))):
        m = Matrix.Translation((bx + dx, -0.06, BULBO_Z + dz)) @ Matrix.Rotation(math.radians(g), 4, "Y")
        L, R = 0.17, 0.115
        p = [(R * math.sin(math.pi / 2 * j / 6), -L - R * math.cos(math.pi / 2 * j / 6)) for j in range(7)]
        v, c = torno(p + [(r, -z) for r, z in reversed(p)], 20)
        giro = m @ Matrix.Rotation(math.pi / 2, 4, "Y")
        objeto(f"MITOCONDRIA_{k + 1}", [giro @ Vector(q) for q in v], c, M["mito"], col)
        zig = [m @ Vector((-L - 0.04 + j * (2 * L + 0.08) / 10, -0.02, 0.066 * (-1) ** j)) for j in range(11)]
        tubos(f"CRESTAS_{k + 1}", [zig], 0.016, M["cresta"], col, 8)
    return col


def clave_forma(ob, nombre, verts):
    ob.shape_key_add(name="Base", from_mix=False)
    k = ob.shape_key_add(name=nombre, from_mix=False)
    k.data.foreach_set("co", [c for v in verts for c in v])
    k.value = 0.0


# ───────────────────────── luz, cámara y mundo ─────────────────────────
def crear_luces():
    col = coleccion("LUCES")
    for nombre, pos, mira, w, tam, color in (
            ("CLAVE", (-7, -15, 13), (1, 0, 0), 4200, 8, "#EAF3FF"),
            ("CONTORNO_CIAN", (3, 13, 9), (1, 0, 0.5), 2600, 5, CIAN),
            ("CONTORNO_FRIO", (-15, 5, 2), (-2, 0, -1), 2200, 5, "#CFEFFF"),
            ("RELLENO", (11, -13, -5), (2, 0, -3), 520, 9, "#DCE9F5")):
        l = bpy.data.lights.new(nombre, "AREA")
        l.energy, l.size, l.color = w, tam, lin(color)[:3]
        o = bpy.data.objects.new(nombre, l)
        o.location = pos
        o.rotation_euler = (Vector(mira) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        col.objects.link(o)


def crear_camara():
    col = coleccion("CAMARA")
    rig = vacio("RIG_CAMARA", (0, 0, 0), col)  # posición = a qué mira; giro X/Z = elevación y órbita
    c = bpy.data.cameras.new("CAMARA")
    c.lens, c.sensor_fit, c.sensor_height, c.clip_end = 90, "VERTICAL", 36, 500
    c.shift_x, c.shift_y = 0.02, -0.055  # centra el objeto en la zona segura (x 60–940, y 250–1450)
    c.dof.use_dof, c.dof.focus_object = True, rig
    cam = bpy.data.objects.new("CAMARA", c)
    cam.parent = rig
    col.objects.link(cam)
    bpy.context.scene.camera = cam
    return rig, cam


def crear_mundo():
    w = bpy.data.worlds.new("ESTUDIO")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes["Background"]
    tc, mp, gr = (nt.nodes.new("ShaderNode" + t) for t in ("TexCoord", "Mapping", "TexGradient"))
    gr.gradient_type = "SPHERICAL"
    mp.inputs["Location"].default_value = (-0.5, -0.5, 0)
    nt.links.new(tc.outputs["Window"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], gr.inputs["Vector"])
    ra = nt.nodes.new("ShaderNodeValToRGB")  # #0B1117 en el centro; apenas más oscuro hacia las esquinas
    ra.color_ramp.elements[0].position, ra.color_ramp.elements[0].color = 0.25, lin("#070B0F")
    ra.color_ramp.elements[1].position, ra.color_ramp.elements[1].color = 0.75, lin(FONDO)
    nt.links.new(gr.outputs["Fac"], ra.inputs["Fac"])
    nt.links.new(ra.outputs["Color"], bg.inputs["Color"])
    # La cámara ve ese fondo; los metales reflejan un estudio algo más claro, si no el titanio se pierde
    lp, es, mz = nt.nodes.new("ShaderNodeLightPath"), nt.nodes.new("ShaderNodeBackground"), nt.nodes.new("ShaderNodeMixShader")
    es.inputs["Color"].default_value, es.inputs["Strength"].default_value = lin("#6F8599"), 0.55
    nt.links.new(lp.outputs["Is Camera Ray"], mz.inputs[0])
    nt.links.new(es.outputs[0], mz.inputs[1])
    nt.links.new(bg.outputs[0], mz.inputs[2])
    nt.links.new(mz.outputs[0], nt.nodes["World Output"].inputs["Surface"])


# ───────────────────────── animación ─────────────────────────
class Tiempo:
    """Cuadros de la locución. T(bloque) = comienzo del bloque (7 = final); T.en("púas", 2) = segunda vez que dice «púas»."""

    def __init__(self):
        with open(os.path.join(VOZ, "tiempos.json"), encoding="utf-8") as f:
            d = json.load(f)
        self.palabras = [(p["palabra"].strip("¿?¡!.,:;«»").lower(), p["inicio"]) for p in d["palabras"]]
        seg = [0] + [p["inicio"] - 0.12 for p in d["parrafos"][1:]] + [d["parrafos"][-1]["fin"] + 0.7]
        self.m = [round(s * FPS) for s in seg]

    def __call__(self, bloque):
        return self.m[bloque - 1]

    def en(self, palabra, vez=1, mas=0.0):
        """Cuadro en que empieza esa palabra, corrido `mas` segundos."""
        veces = [s for w, s in self.palabras if w == palabra]
        if len(veces) < vez:
            raise ValueError(f"La locución no dice «{palabra}» {vez} veces: ajustar esa acción en animar()")
        return round((veces[vez - 1] + mas) * FPS)


CORTES = []


def clave(dueno, ruta, cuadro, valor=None, i=-1, corte=False):
    if valor is not None:
        if i >= 0:
            getattr(dueno, ruta)[i] = valor
        else:
            setattr(dueno, ruta, valor)
    dueno.keyframe_insert(ruta, index=i, frame=cuadro)
    if corte:
        CORTES.append((dueno, ruta, i, cuadro))


def aplicar_cortes():
    """Cortes secos: el valor se sostiene hasta la clave siguiente.

    Va al final porque Blender copia la interpolación de la clave vecina: marcado en el momento,
    el corte volvía escalonadas todas las claves que se insertaban después.
    """
    for dueno, ruta, i, cuadro in CORTES:
        an = dueno.id_data.animation_data
        for fc in an.action.layers[0].strips[0].channelbag(an.action_slot).fcurves:
            if fc.data_path == ruta and (i < 0 or fc.array_index == i):
                for k in fc.keyframe_points:
                    if round(k.co.x) == cuadro:
                        k.interpolation = "CONSTANT"
    CORTES.clear()


def perillas(mat, nombre, claves):
    s = mat.node_tree.nodes[nombre].outputs[0]
    for q, v in claves:
        clave(s, "default_value", q, v)


def animar(T, M, rig, cam):
    O, en = bpy.data.objects, T.en
    corte = T(5) - 1  # último cuadro antes del corte seco a la falla

    # Cámara: (cuadro, mira a, distancia, órbita°, elevación°, giro propio°)
    tomas = [
        # 1 · Este peine tiene láseres de verdad entre las púas (casi de frente: a 45° cada púa tapa un haz)
        (0, (3.9, 0, 0.3), 66, -24, 15, -50), (en("láseres", 1, .1), (2.4, 0, 0.0), 54, -21, 13, -44),
        (en("púas", 1, .3), (0.3, 0, 0.0), 29, -18, 11, -24),
        # 2 · Al abrirlo aparece una fila de diodos láser
        (en("aparece", 1, .2), (0.2, 0, 0.5), 28, -22, 16, -13), (en("diodos", 1, .3), (-0.8, 0, -0.4), 22, -21, 15, -4),
        (en("luz", 1), (-0.6, 0, -0.9), 19, -14, 12, 0), (en("débil"), (0.3, 0, -1.5), 16, 0, 11, -1),
        # 3 · Pero el cabello bloquea… las púas separan y abren un camino
        (en("bloquea", 1, .4), (0.4, 0, -1.3), 12.5, 5, 15, 0), (en("púas", 2), (0.1, 0, -1.2), 12, -2, 14, 0),
        (en("abren"), (-0.6, 0, -1.5), 14, -8, 12, 0), (en("cuero"), (-1.7, 0, -2.5), 17, -12, 10, 0),
        # 4 · ¿Y qué hace la luz ahí abajo?
        (en("la", 3, .1), (-2.05, 0, -4.6), 9.6, -9, 5, 0), (en("folículo", 1), (-2.05, 0, -4.75), 8.2, -2, 4, 0),
        (en("energía"), (-2.1, 0, -4.65), 8.2, 8, 4, 0), (corte, (-2.6, 0, -3.3), 14.5, 14, 6, 0),
        # 5 · ¿Dónde está el límite?
        (T(5), (2.25, 0, -2.5), 15, 20, 10, 0), (en("activar"), (2.1, 0, -2.9), 18, 8, 9, 0),
        (en("rojas"), (0.0, 0, -2.3), 30, -3, 9, 0), (en("ensayos"), (-0.1, 0, -2.3), 32, -12, 10, 0),
        # 6 · Después de verlo por dentro…
        (T(6), (0.1, 0, -2.1), 34, -18, 12, 0), (en("lo", 1, .2), (3.9, 0, 0.7), 60, -44, 34, -27),
        (en("parece"), (4.6, 0, 1.0), 67, -47, 33, -30),
    ]
    for q, mira, d, orb, ele, giro in tomas:
        c = q == corte
        clave(rig, "location", q, mira, corte=c)
        for i, v in ((0, 90 - ele), (2, orb)):
            clave(rig, "rotation_euler", q, math.radians(v), i, c)
        clave(cam, "location", q, d, 2, c)
        clave(cam, "rotation_euler", q, math.radians(giro), 2, c)

    # Carcasa frontal: se separa y sube en «Al abrirlo»; vuelve a cerrar en la pregunta final
    f = O["CARCASA_FRONTAL"]
    for q, p in ((en("púas", 1, .35), (0, 0, 0)), (en("abrirlo"), (0, -1.6, 0.4)), (en("una", 1, .15), (1.5, -3.0, 22)),
                 (en("dentro", 1, .2), (1.5, -3.0, 22)), (en("tú", 1, .1), (0, -1.6, 0.4)), (en("puro", 1, -.1), (0, 0, 0))):
        clave(f, "location", q, p)
    for q, v in ((0, False), (en("una", 1, .18), True), (en("dentro", 1, .2), False)):
        clave(f, "hide_render", q, v)

    # Piel: entra desde abajo antes de «emite luz» y se retira en el cierre
    piel = vacio("PIEL_ENTRADA", (0, 0, 0), bpy.data.collections["CUERO_CABELLUDO"])
    for o in bpy.data.collections["CUERO_CABELLUDO"].objects:
        if o is not piel:
            o.parent = piel
            for q, v in ((0, True), (en("una"), False), (en("dentro", 1, .5), True)):
                clave(o, "hide_render", q, v)
    for q, z in ((en("una"), -30), (en("cada", 1, .1), 0), (T(6), 0), (en("dentro", 1, .45), -40)):
        clave(piel, "location", q, z, 2)

    # Haces (largo = escala Z). Asoman entre las púas en el gancho, se encienden en fila en «emite» y tocan la piel;
    # solo entran cuando las púas abren el camino. En la falla quedan los de A y B.
    apagado, sup, hondo = 0.001, -0.14 - PIEL, -0.14 + 3.75
    for i in DIODOS:
        h, q1, q2 = O[f"HAZ_{i + 5}"], en("láseres") + 2 * (i + 4), en("emite") + 3 * (i + 4)
        llega = -0.14 + 4.5 if i == FOL_A else (sup + 0.4 if i == FOL_B else hondo - 0.17 * abs(i - FOL_A))
        ks = [(0, apagado), (q1, apagado), (q1 + 7, sup), (en("al"), sup), (en("abrirlo", 1, .2), apagado),
              (q2, apagado), (q2 + 9, sup), (en("camino"), sup), (en("cuero"), llega), (corte, llega)]
        if i == FOL_A:
            ks += [(T(6), llega), (T(6) + 18, apagado)]
        elif i == FOL_B:
            ks += [(T(5), apagado), (en("cerrado", 1, .3), apagado), (en("luz", 4), sup - 0.17), (T(6), sup - 0.17), (T(6) + 18, apagado)]
        else:
            ks += [(T(5), apagado)]
        for q, v in ks:
            clave(h, "scale", q, v, 2, corte=q == corte)
        for q, v in ((0, True), (q1, False), (en("abrirlo", 1, .2), True), (q2, False), (T(6) + 18 if i in (FOL_A, FOL_B) else T(5), True)):
            for hijo in h.children:
                clave(hijo, "hide_render", q, v)
    perillas(M["lente"], "nivel", ((en("láseres"), 0), (en("láseres", 1, .2), 1), (en("al"), 1), (en("abrirlo", 1, .2), 0),
                                   (en("emite"), 0), (en("luz", 1), 1), (T(6), 1), (T(6) + 18, 0)))
    for mat, pleno in (("nucleo", 1.0), ("aura", 0.95)):  # el cabello se come parte de la luz hasta que lo apartan
        perillas(M[mat], "fuerza", ((en("cabello", 1), pleno), (en("bloquea", 1, .4), pleno * .45), (en("separan", 1, .3), pleno * .45), (en("abren", 1, .3), pleno)))

    # Púas: se marcan al nombrarlas y apartan el cabello
    brillo = M["pua"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for q, v in ((en("están"), 0), (en("púas", 2, .2), 0.16), (en("separan", 1, .5), 0.16), (en("camino"), 0)):
        clave(brillo, "default_value", q, v)
    k = O["CABELLO"].data.shape_keys.key_blocks["separado"]
    for q, v in ((en("separan"), 0), (en("abren", 1, .2), 1)):
        clave(k, "value", q, v)

    # ATP: crestas encendidas, partículas que suben por la vaina y pelo que engrosa
    perillas(M["cresta"], "nivel", ((en("mitocondrias"), 0.06), (en("folículo", 1), 0.35), (en("absorben"), 0.35), (en("así"), 1.0)))
    k = O["PELO_A"].data.shape_keys.key_blocks["crecimiento"]
    for q, v in ((en("alargarían"), 0), (corte, 1)):
        clave(k, "value", q, v)
    v, c = torno([(0.034 * math.sin(math.pi * j / 6), -0.034 * math.cos(math.pi * j / 6)) for j in range(7)], 10)
    malla = objeto("ATP_MALLA", v, c, M["atp"], bpy.data.collections["CUERO_CABELLUDO"])
    me = malla.data
    borrar(malla)
    col, mx = coleccion("ATP"), eje_foliculo(FOL_A, -1)
    fuentes = [(-0.38, 0.08), (0.41, -0.02), (-0.27, -0.35), (0.27, -0.36), (0.20, 0.33)]
    for n in range(48):
        o = bpy.data.objects.new(f"ATP_{n + 1:02d}", me)
        col.objects.link(o)
        o.scale = (0, 0, 0)
        q, dur = en("producirían") + n * 1.7, random.uniform(60, 95)
        while q + dur < T(6):  # sigue en la falla: A es el folículo que sí responde
            dx, dz = random.choice(fuentes)
            lado = random.choice((-1, 1)) * random.uniform(0.11, 0.17)
            p0 = Vector((FOL_A + dx, -0.14, BULBO_Z + dz))
            p1 = Vector((FOL_A + dx + random.uniform(-.14, .14), -0.20, BULBO_Z + dz + random.uniform(-.05, .2)))
            p2 = mx @ Vector((lado, -0.12, random.uniform(0.9, 1.1)))
            p3 = mx @ Vector((lado * 0.95, -0.12, random.uniform(1.7, 2.5)))
            for t, p, s in ((0, p0, 0), (.15, p1, 1.15), (.5, p2, 1), (.9, p3, .8), (1, p3 + Vector((-.03, 0, .1)), 0)):
                clave(o, "location", q + dur * t, p)
                clave(o, "scale", q + dur * t, (s, s, s))
            q += dur + random.uniform(4, 20)

    # Falla: B se tiñe en «cerrado», el haz rebota y en «luces rojas» se enciende el LED que reemplaza al diodo central
    perillas(M["foliculo_b"], "falla", ((en("cerrado", 1, -.2), 0), (en("cerrado", 1, .35), 1)))
    for o, de, a in ((O["DIODO_5"], True, False), (O["LED_GENERICO"], False, True), (O["CONO_LED"], False, True)):
        for q, v in ((0, a), (T(5), de), (T(6) + 18, a)):  # fuera de la falla, el peine conserva sus 9 diodos
            clave(o, "hide_render", q, v)
    golpe = en("luz", 4)
    for o in O["REBOTE"].children:
        for q, v in ((0, True), (golpe, False), (T(6), True)):
            clave(o, "hide_render", q, v)
    for q, s in ((golpe, .01), (golpe + 9, 1)):
        clave(O["REBOTE"], "scale", q, (s, s, s))
    for q, s in ((en("luces"), .001), (en("adorno"), 2.35), (T(6), 2.35), (T(6) + 18, .001)):
        clave(O["CONO"], "scale", q, s, 2)
    O["CONO"].scale[0] = O["CONO"].scale[1] = 1
    aplicar_cortes()
    bpy.context.scene.frame_end = T(7) - 1


# ───────────────────────── render ─────────────────────────
def configurar(escala, muestras, paso):
    s = bpy.context.scene
    r = s.render
    r.engine, r.fps = "CYCLES", FPS
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, escala
    r.image_settings.file_format, r.image_settings.color_mode = "PNG", "RGB"
    r.use_persistent_data = True
    r.compositor_device = "CPU"  # sin placa de video, el compositor en GPU cierra Blender
    s.frame_start, s.frame_step = 0, paso
    # Standard y no AgX: con AgX el cian y el naranja se lavan y dejan de ser los hex del canal
    s.view_settings.view_transform, s.view_settings.look = "Standard", "None"
    cy = s.cycles
    cy.samples, cy.use_adaptive_sampling, cy.adaptive_threshold = muestras, True, 0.03
    cy.use_denoising, cy.denoiser = True, "OPENIMAGEDENOISE"
    cy.max_bounces, cy.diffuse_bounces, cy.glossy_bounces = 6, 2, 3
    cy.transmission_bounces, cy.transparent_max_bounces = 5, 24
    if muestras <= 8:  # borrador para ver movimiento y tiempos
        cy.max_bounces, cy.diffuse_bounces, cy.glossy_bounces, cy.transmission_bounces = 4, 1, 2, 4
        cy.denoising_quality, cy.denoising_prefilter = "FAST", "FAST"
    cy.caustics_reflective = cy.caustics_refractive = False
    cy.sample_clamp_indirect = 4
    # Resplandor solo sobre la luz emitida (señal, haces y falla), nunca sobre el blanco del corte
    bpy.context.view_layer.use_pass_emit = True
    ng = bpy.data.node_groups.new("RESPLANDOR", "CompositorNodeTree")
    s.compositing_node_group = ng
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    rl, gl, sm = (ng.nodes.new(t) for t in ("CompositorNodeRLayers", "CompositorNodeGlare", "ShaderNodeMix"))
    gl.inputs["Type"].default_value = "Bloom"
    gl.inputs["Threshold"].default_value, gl.inputs["Size"].default_value = 0.1, 0.35
    sm.data_type, sm.blend_type = "RGBA", "ADD"
    sm.inputs["Factor"].default_value = 0.55
    ng.links.new(rl.outputs["Emission"], gl.inputs["Image"])
    ng.links.new(rl.outputs["Image"], sm.inputs["A"])
    ng.links.new(gl.outputs["Glare"], sm.inputs["B"])
    ng.links.new(sm.outputs["Result"], ng.nodes.new("NodeGroupOutput").inputs["Image"])


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    a = argparse.ArgumentParser()
    a.add_argument("--blend")
    a.add_argument("--cuadro", type=int, nargs="+")
    a.add_argument("--bloque", type=int, nargs="+", choices=range(1, 7))
    a.add_argument("--salida", default="out")
    a.add_argument("--escala", type=int, default=100)
    a.add_argument("--muestras", type=int, default=32)
    a.add_argument("--paso", type=int, default=1)
    a.add_argument("--unir", action="store_true", help="une los seis bloques y les pone la voz")
    a = a.parse_args(argv)
    salida = os.path.abspath(a.salida)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    M, T = crear_materiales(), Tiempo()
    crear_mundo()
    crear_peine(M), crear_haces(M), crear_piel(M), crear_luces()
    rig, cam = crear_camara()
    cam.data.dof.aperture_fstop = 0.16  # chico porque 1 unidad = 1 cm: el desenfoque es sutil
    animar(T, M, rig, cam)
    configurar(a.escala, a.muestras, a.paso)
    s = bpy.context.scene
    for b in range(6):
        s.timeline_markers.new(f"{b + 1} {NOMBRES[b]}", frame=T.m[b])

    if a.blend:
        os.makedirs(os.path.dirname(os.path.abspath(a.blend)), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.blend), compress=True)
    for q in a.cuadro or ():
        s.frame_set(q)
        s.render.filepath = os.path.join(salida, f"cuadro_{q:04d}.png")
        bpy.ops.render.render(write_still=True)
    for b in a.bloque or ():
        nombre = f"bloque-{b}_{NOMBRES[b - 1]}"
        for q in range(T(b), T(b + 1), a.paso):
            ruta = os.path.join(salida, nombre, f"{(q - T(b)) // a.paso:04d}.png")
            if os.path.exists(ruta):
                continue  # retoma un render interrumpido
            s.frame_set(q)
            s.render.filepath = ruta
            bpy.ops.render.render(write_still=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS / a.paso), "-i",
                        os.path.join(salida, nombre, "%04d.png"), "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p",
                        "-r", str(FPS), os.path.join(salida, nombre + ".mp4")], check=True)
    if a.unir:
        lista = os.path.join(salida, "lista.txt")
        with open(lista, "w") as f:
            f.writelines(f"file 'bloque-{b + 1}_{n}.mp4'\n" for b, n in enumerate(NOMBRES))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", lista, "-i", os.path.join(VOZ, "locucion.mp3"),
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,apad", "-ar", "48000",
                        "-c:a", "aac", "-b:a", "192k", "-t", f"{T(7) / FPS:.3f}", os.path.join(salida, "con-voz.mp4")], check=True)
        os.remove(lista)


if __name__ == "__main__":
    main()
