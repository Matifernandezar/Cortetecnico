#!/usr/bin/env python3
"""Revisa la locución de un episodio de Corte Técnico y calcula las marcas de tiempo por escena.

Uso: python3 revisar_guion.py <paquete.md|guion.txt|-> [--ritmo 3.07]
Lee el primer bloque ```text del archivo (o todo el archivo si no hay bloque) y espera 6 párrafos:
gancho / paso 1 / paso 2 / paso 3 / falla / cierre. Sale con código 1 si hay errores.
"""
import argparse
import re
import sys

FPS = 30
ESCENAS = ["Gancho", "Mecanismo 1", "Mecanismo 2", "Mecanismo 3", "Punto de falla", "Cierre"]
PALABRAS = (135, 160)  # con el ritmo de Tony; si cambia la voz, recalcular para 48–58 s
SEGUNDOS = (43, 53)  # de voz: el motor suma 5,2 s (0,7 de respiro y 4,5 del final con las cuentas)

INTRO = r"\b(hola|bienvenid[oa]s?|en (?:el|este) video|hoy (?:te )?(?:vamos a|voy a|veremos)|sabías que)\b"
VOSEO = (r"\b(vos|vosotr[oa]s|sos|tenés|podés|sabés|querés|hacés|decís|vivís|creés|usás|abrís|apretás|pensás|mirás|subís|"
         r"mirá|pensá|imaginá|fijate|imaginate|comentá|contame|decime|seguime|tenéis|podéis|sabéis|queréis)\b")
REGIONAL = {
    r"celular(?:es)?|móvil(?:es)?": "teléfono", r"computadoras?|ordenador(?:es)?": "equipo / pantalla",
    r"carros?|coches?": "auto / vehículo", r"heladeras?|neveras?": "refrigerador", r"cañ(?:o|os|erías?)": "tubo / tubería",
    r"enchufes?|tomacorrientes?": "toma de corriente", r"acá": "aquí", r"recién": "apenas", r"plata": "dinero (salvo el metal)",
    r"cog(?:er|e|es|en)": "tomar", r"billon(?:es)?|billón": "mil millones",
}
SENSIBLES = (r"\b(explo(?:ta|tan|tar|sión|siones|sivos?)|bombas?|muert(?:e|es|os?|as?)|mata[nr]?|morir|fatal(?:es)?|sangre|heridos?|"
             r"víctimas?|ataques?|sabotajes?|armas?|suicid\w+|asesin\w+)\b")
SIMBOLOS = r"\d+(?:[.,:]\d+)*|[%°º€$&+=/<>#*\[\]]|\b(?:km|cm|mm|kg|kW|kV|MHz|GHz|Gbps|Mbps|psi|rpm)\b"


def palabras(t):
    return [p for p in t.split() if re.search(r"[^\W\d_]|\d", p)]


def leer(ruta):
    crudo = sys.stdin.read() if ruta == "-" else open(ruta, encoding="utf-8").read()
    bloque = re.search(r"```text[^\n]*\n(.*?)```", crudo, re.S)
    texto = bloque.group(1) if bloque else crudo
    return [" ".join(p.split()) for p in re.split(r"\n\s*\n", texto.strip()) if p.strip()]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("archivo")
    a.add_argument("--ritmo", type=float, default=3.07, help="palabras por segundo de la voz (Tony: 3,07)")
    a = a.parse_args()
    parrafos = leer(a.archivo)
    errores, avisos = [], []
    if len(parrafos) != 6:
        errores.append(f"hay {len(parrafos)} párrafos; tienen que ser 6 (gancho / 3 pasos / falla / cierre)")

    cuentas = [len(palabras(p)) for p in parrafos]
    total, dur = sum(cuentas), sum(cuentas) / a.ritmo
    print(f"{total} palabras · ≈ {dur:.0f} s a {a.ritmo:g} palabras/s\n")
    t = 0.0
    for i, n in enumerate(cuentas):
        fin = t + n / a.ritmo
        nombre = ESCENAS[i] if len(cuentas) == 6 else f"Párrafo {i + 1}"
        print(f"  {nombre:<15}{t:5.1f} – {fin:4.1f} s   cuadros {round(t * FPS):>4}–{round(fin * FPS):<5}{n:>3} palabras")
        t = fin

    if not PALABRAS[0] <= total <= PALABRAS[1]:
        errores.append(f"{total} palabras: tienen que ser {PALABRAS[0]}–{PALABRAS[1]}")
    if not SEGUNDOS[0] <= round(dur) <= SEGUNDOS[1]:
        avisos.append(f"a {a.ritmo:g} palabras/s dura {dur:.0f} s; el objetivo es {SEGUNDOS[0]}–{SEGUNDOS[1]} s")
    if cuentas and cuentas[0] >= 15:
        errores.append(f"gancho de {cuentas[0]} palabras: tiene que tener menos de 15")
    elif cuentas and cuentas[0] > 10:
        avisos.append(f"gancho de {cuentas[0]} palabras (≈ {cuentas[0] / a.ritmo:.1f} s): para entrar en 3 s conviene 8–10")
    if parrafos and not parrafos[-1].endswith("?"):
        errores.append("el cierre tiene que terminar en una pregunta")
    if len(cuentas) == 6 and cuentas[5] > 20:
        avisos.append(f"cierre de {cuentas[5]} palabras: conviene 12–20")

    for i, p in enumerate(parrafos):
        donde = ESCENAS[i] if len(parrafos) == 6 else f"Párrafo {i + 1}"
        for m in re.finditer(SIMBOLOS, p):
            errores.append(f"{donde}: «{m.group()}» → escribirlo en letras")
        for patron, texto in ((INTRO, "introducción o fórmula gastada"), (VOSEO, "no es tuteo neutro")):
            for m in re.finditer(patron, p, re.I):
                errores.append(f"{donde}: «{m.group()}» → {texto}")
        for patron, reemplazo in REGIONAL.items():
            for m in re.finditer(rf"\b(?:{patron})\b", p, re.I):
                avisos.append(f"{donde}: «{m.group()}» es regional → {reemplazo}")
        for m in re.finditer(SENSIBLES, p, re.I):
            avisos.append(f"{donde}: «{m.group()}» puede frenar el alcance → ver la tabla de reemplazos")
        for frase in re.split(r"(?<=[.?!…])\s+", p):
            if len(palabras(frase)) > 18:
                avisos.append(f"{donde}: frase de {len(palabras(frase))} palabras → partirla: «{frase[:48]}…»")

    print()
    for e in errores:
        print(f"✖ {e}")
    for v in avisos:
        print(f"⚠ {v}")
    print("✔ Sin errores." if not errores else f"{len(errores)} error(es) para corregir.")
    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
