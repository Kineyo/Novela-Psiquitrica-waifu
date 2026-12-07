## Estado global y utilidades del sistema — Expediente Carmesí

default dia = 1
default max_dias = 14
default bucle = 1            # 1 = Loop Lisbeth, 2 = Loop Emma tras eliminar a Lisbeth
default franja = "manana"    # "manana", "consultorio", "tarde", "noche"
default acto = 1             # 1 (días 1-5), 2 (días 6-10), 3 (días 11-14)

default comida = 80
default sueno = 80
default cordura = 100

default carino = {
    "jude": 10,
    "emma": 15,
    "ruddy": 10,
    "lisbeth": 20,
    "lanna": 10,
}

default pistas_ala_norte = 0
default lisbeth_eliminada = False
default emma_consciente = False
default flags = set()

default hud_visible = False
default fecha_base_ordinal = 0
default pacientes_atendidas_hoy = set()

init python:
    import datetime
    import random
    import re

    _GLITCH_CHARS = [
        "#", "@", "%", "&", "?", "!", "█", "▓", "░", "Ø", "Æ", "×", "÷", "3", "0"
    ]
    _COMBINING_MARKS = [
        "\u0336", "\u0335", "\u0327", "\u0301", "\u0308", "\u0302", "\u0334"
    ]
    _TAG_OR_INTERP_RE = re.compile(r"(\[\[|\]\]|\{\{|\}\}|\{[^}]*\}|\[[^\]]*\])")

    def mod_stat(nombre, delta):
        """Modifica una estadística global del jugador aplicando límites seguros."""
        if not hasattr(store, nombre):
            return 0
        actual = getattr(store, nombre)
        nuevo = actual + delta

        if nombre in ("comida", "sueno", "cordura"):
            nuevo = max(0, min(100, int(nuevo)))
        elif nombre == "pistas_ala_norte":
            nuevo = max(0, int(nuevo))
        else:
            nuevo = int(nuevo)

        setattr(store, nombre, nuevo)
        return nuevo

    def mod_carino(personaje, delta):
        """Modifica el nivel de cariño de una paciente en store.carino."""
        clave = str(personaje).lower()
        if clave not in store.carino:
            return 0
        if clave == "lisbeth" and store.lisbeth_eliminada:
            store.carino["lisbeth"] = 0
            return 0
        nuevo = max(0, min(100, int(store.carino[clave] + delta)))
        store.carino[clave] = nuevo
        return nuevo

    def _corrupt_fragment(fragmento, intensidad):
        prob = min(0.65, 0.08 * max(1, intensidad))
        salida = []
        for ch in fragmento:
            if ch.isspace():
                salida.append(ch)
                continue
            r = random.random()
            if r < prob * 0.45:
                salida.append(random.choice(_GLITCH_CHARS))
            elif r < prob:
                salida.append(ch + random.choice(_COMBINING_MARKS))
                if intensidad >= 3 and random.random() < 0.4:
                    salida.append(random.choice(_COMBINING_MARKS))
            else:
                salida.append(ch)
        return "".join(salida)

    def glitch_text(txt, intensidad=1):
        """Corrompe texto preservando etiquetas Ren'Py ({...}) e interpolaciones ([...])."""
        if txt is None:
            return ""
        texto = str(txt)
        if intensidad <= 0:
            return texto
        partes = _TAG_OR_INTERP_RE.split(texto)
        resultado = []
        for parte in partes:
            if not parte:
                continue
            if (
                parte in ("[[", "]]", "{{", "}}")
                or (parte.startswith("{") and parte.endswith("}"))
                or (parte.startswith("[") and parte.endswith("]"))
            ):
                resultado.append(parte)
            else:
                resultado.append(_corrupt_fragment(parte, intensidad))
        return "".join(resultado)

    def actualizar_acto():
        """Actualiza el acto actual (1, 2 o 3) en función del día."""
        if store.dia <= 5:
            store.acto = 1
        elif store.dia <= 10:
            store.acto = 2
        else:
            store.acto = 3
        return store.acto

    def franja_legible(f=None):
        """Devuelve el nombre legible de la franja horaria actual."""
        clave = f if f is not None else store.franja
        mapa = {
            "manana": "Mañana",
            "consultorio": "Consultorio",
            "tarde": "Tarde",
            "noche": "Noche",
        }
        return mapa.get(clave, str(clave).capitalize())

    def tiene_flag(nombre):
        return nombre in store.flags

    def agregar_flag(nombre):
        store.flags.add(nombre)

    def asegurar_fecha_base():
        """Genera una fecha inicial aleatoria de 2026 si aún no existe en la partida."""
        if not getattr(store, "fecha_base_ordinal", 0):
            inicio_2026 = datetime.date(2026, 1, 1).toordinal()
            store.fecha_base_ordinal = inicio_2026 + random.randint(0, 364)
        return store.fecha_base_ordinal

    def codigo_expediente_actual():
        """Devuelve 'Expediente DDMMYY' avanzando 1 día con `dia`; distorsionado en Bucle 2."""
        base = asegurar_fecha_base()
        fecha = datetime.date.fromordinal(base + max(0, int(store.dia) - 1))
        codigo = "Expediente {}".format(fecha.strftime("%d%m%y"))
        if getattr(store, "bucle", 1) >= 2:
            return glitch_text(codigo, 2)
        return codigo
