## Efectos visuales y de texto estilo DDLC — Expediente Carmesí

transform ddlc_reset:
    xoffset 0 yoffset 0 alpha 1.0 xzoom 1.0 yzoom 1.0 rotate 0.0 matrixcolor IdentityMatrix()

transform hud_normal:
    xoffset 0 yoffset 0 alpha 1.0 xzoom 1.0 yzoom 1.0 rotate 0.0

transform ddlc_ghost:
    xoffset 0 yoffset 0 alpha 0.30 xzoom 1.0 yzoom 1.0 rotate 0.0
    block:
        linear 0.12 xoffset -3 yoffset 1 alpha 0.26
        pause 0.9
        linear 0.08 xoffset 4 yoffset -1 alpha 0.34
        linear 0.08 xoffset 0 yoffset 0 alpha 0.28
        pause 1.4
        repeat

transform ddlc_glitch:
    xoffset 0 yoffset 0 alpha 1.0 xzoom 1.0 yzoom 1.0 rotate 0.0
    pause 1.8
    block:
        linear 0.03 xoffset -10 yoffset 2 alpha 0.82
        linear 0.03 xoffset 12 yoffset -3 xzoom 1.04 alpha 0.95
        linear 0.02 xoffset -6 yoffset 0 xzoom 0.97 alpha 0.72
        linear 0.03 xoffset 0 yoffset 0 xzoom 1.0 alpha 1.0
        pause 2.4
        linear 0.02 xoffset 16 yoffset 4 yzoom 1.03 alpha 0.75
        linear 0.02 xoffset -14 yoffset -2 yzoom 0.98 alpha 1.0
        linear 0.02 xoffset 0 yoffset 0 yzoom 1.0
        pause 1.2
        repeat

transform ddlc_deform:
    xoffset 0 yoffset 0 alpha 1.0 xzoom 1.0 yzoom 1.0 rotate 0.0
    block:
        easein_quad 1.2 xzoom 1.03 yzoom 0.97 rotate 0.8
        easeout_quad 1.2 xzoom 0.97 yzoom 1.04 rotate -1.0
        easein_quad 0.9 xzoom 1.02 yzoom 1.01 rotate 0.4
        easeout_quad 1.1 xzoom 1.0 yzoom 1.0 rotate 0.0
        repeat

transform ddlc_shake:
    xoffset 0 yoffset 0 alpha 1.0 xzoom 1.0 yzoom 1.0 rotate 0.0
    linear 0.04 xoffset -14 yoffset 8
    linear 0.04 xoffset 16 yoffset -10
    linear 0.04 xoffset -12 yoffset -6
    linear 0.04 xoffset 12 yoffset 10
    linear 0.04 xoffset -8 yoffset 4
    linear 0.04 xoffset 8 yoffset -4
    linear 0.04 xoffset -4 yoffset 2
    linear 0.04 xoffset 0 yoffset 0

transform ddlc_tint_red:
    matrixcolor TintMatrix("#cc2233")
    block:
        linear 1.6 matrixcolor TintMatrix("#b81b2a")
        linear 1.6 matrixcolor TintMatrix("#e03848")
        repeat

init python:
    import random
    import re

    _DDLC_TAG_OR_INTERP_RE = re.compile(r"(\[\[|\]\]|\{\{|\}\}|\{[^}]*\}|\[[^\]]*\])")

    def ddlc_moving_text(txt, intensidad=1):
        """Aplica variación de tamaño/espaciado por carácter preservando etiquetas e interpolaciones."""
        if txt is None:
            return ""
        texto = str(txt)
        if intensidad <= 0:
            return texto
        salida = []
        delta_k = min(6, 1 + intensidad)
        partes = _DDLC_TAG_OR_INTERP_RE.split(texto)
        for parte in partes:
            if not parte:
                continue
            if (
                parte in ("[[", "]]", "{{", "}}")
                or (parte.startswith("{") and parte.endswith("}"))
                or (parte.startswith("[") and parte.endswith("]"))
            ):
                salida.append(parte)
                continue
            for ch in parte:
                if ch.isspace():
                    salida.append(ch)
                elif ch == "[":
                    salida.append("[[")
                elif ch == "{":
                    salida.append("{{")
                elif ch in "]}":
                    salida.append(ch)
                else:
                    k = random.randint(-delta_k, delta_k)
                    if intensidad >= 2 and random.random() < 0.25:
                        color = random.choice(["#ff4d6d", "#e6e6e6", "#ff99aa"])
                        salida.append("{k=%d}{color=%s}%s{/color}{/k}" % (k, color, ch))
                    else:
                        salida.append("{k=%d}%s{/k}" % (k, ch))
        return "".join(salida)

    def _ddlc_jitter_tag(tag, argument, contents):
        intensidad = 1
        if argument:
            try:
                intensidad = max(1, int(argument))
            except ValueError:
                intensidad = 1
        nuevo = []
        for kind, text in contents:
            if kind == renpy.TEXT_TEXT:
                for ch in text:
                    if ch.isspace():
                        nuevo.append((renpy.TEXT_TEXT, ch))
                    else:
                        k = random.randint(-intensidad * 2, intensidad * 2)
                        nuevo.append((renpy.TEXT_TAG, "k={}".format(k)))
                        nuevo.append((renpy.TEXT_TEXT, ch))
                        nuevo.append((renpy.TEXT_TAG, "/k"))
            else:
                nuevo.append((kind, text))
        return nuevo

    config.custom_text_tags["jitter"] = _ddlc_jitter_tag
