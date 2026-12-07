## HUD de estado clínico y transición de expediente — Expediente Carmesí

screen hud_estado():
    if not main_menu and hud_visible:
        $ _es_glitch = (bucle >= 2) or (acto >= 2) or (cordura <= 40)
        $ _intensidad = 2 if (bucle >= 2 or acto >= 3 or cordura <= 25) else 1
        $ _franja_txt = franja_legible()
        $ _dia_txt = "Día {}/{} · {}".format(dia, max_dias, _franja_txt)
        if bucle >= 2 and acto >= 2:
            $ _dia_txt = glitch_text(_dia_txt, 1)

        $ _border_color = "#e04f5f" if _es_glitch else "#c98a5b"
        $ _bg_color = "#160a10e0" if _es_glitch else "#120d14dc"
        $ _cordura_color = "#ff3b5c" if cordura <= 35 else ("#f0a848" if cordura <= 65 else "#68d391")

        # Borde exterior estilizado + tarjeta principal en esquina superior derecha
        frame:
            align (1.0, 0.0)
            offset (-24, 20)
            xsize 360
            padding (2, 2)
            background Solid(_border_color)
            at (ddlc_glitch if (bucle >= 2 or (acto >= 3 and cordura <= 40)) else hud_normal)

            frame:
                xfill True
                padding (16, 14)
                background Solid(_bg_color)

                vbox:
                    spacing 8

                    # Encabezado pequeño de día y franja (sin contador de bucle)
                    hbox:
                        xfill True
                        text "[_dia_txt]" size 17 bold True color "#f7efe6" yalign 0.5
                        text "♥" size 16 color _border_color xalign 1.0 yalign 0.5

                    add Solid("#ffffff22", ysize=1)

                    # Comida
                    hbox:
                        spacing 8
                        yalign 0.5
                        $ _lbl_comida = glitch_text("Comida", 1) if (bucle >= 2 and comida <= 30) else "Comida"
                        text "[_lbl_comida]" size 15 color "#e2d8dc" xsize 74
                        bar value comida range 100 xsize 194 ysize 12:
                            left_bar Solid("#e69933")
                            right_bar Solid("#2a1f26")
                        text "[comida]" size 15 bold True color "#f6c88a" xsize 34 text_align 1.0

                    # Sueño
                    hbox:
                        spacing 8
                        yalign 0.5
                        $ _lbl_sueno = glitch_text("Sueño", 1) if (bucle >= 2 and sueno <= 30) else "Sueño"
                        text "[_lbl_sueno]" size 15 color "#e2d8dc" xsize 74
                        bar value sueno range 100 xsize 194 ysize 12:
                            left_bar Solid("#6b9eff")
                            right_bar Solid("#2a1f26")
                        text "[sueno]" size 15 bold True color "#a8c6ff" xsize 34 text_align 1.0

                    # Cordura
                    hbox:
                        spacing 8
                        yalign 0.5
                        $ _lbl_cordura = glitch_text("Cordura", _intensidad) if _es_glitch else "Cordura"
                        text "[_lbl_cordura]" size 15 color "#e2d8dc" xsize 74
                        bar value cordura range 100 xsize 194 ysize 12:
                            left_bar Solid(_cordura_color)
                            right_bar Solid("#2a1f26")
                        text "[cordura]" size 15 bold True color _cordura_color xsize 34 text_align 1.0

                    add Solid("#ffffff22", ysize=1)

                    hbox:
                        xfill True
                        yalign 0.5
                        text "Ala Norte: [pistas_ala_norte]" size 14 color "#ff8fa3" yalign 0.5
                        textbutton "Expedientes":
                            xalign 1.0
                            padding (10, 4)
                            background Solid("#3a1520cc")
                            hover_background Solid("#b82835e6")
                            action ShowMenu("expedientes")
                            text_size 14
                            text_color "#f7efe6"
                            text_hover_color "#ffffff"


screen transicion_expediente():
    zorder 150
    $ _cod = codigo_expediente_actual()
    $ _sub = glitch_text("SANATORIO SAN JUDAS — REGISTRO ACTIVO", 2) if bucle >= 2 else "HOSPITAL PSIQUIÁTRICO SAN JUDAS — REGISTRO ACTIVO"

    add Solid("#090408ee")

    vbox:
        align (0.5, 0.5)
        spacing 18
        at (ddlc_glitch if bucle >= 2 else hud_normal)

        add Solid("#e04f5f" if bucle >= 2 else "#c98a5b", xsize=520, ysize=2) xalign 0.5

        text "[_cod]":
            xalign 0.5
            size 74
            bold True
            color ("#ff4d6d" if bucle >= 2 else "#f7efe6")
            outlines [(3, "#2b0810cc", 0, 0)]

        text "[_sub]":
            xalign 0.5
            size 22
            color ("#ff99aa" if bucle >= 2 else "#c98a5b")
            kerning 3

        add Solid("#e04f5f" if bucle >= 2 else "#c98a5b", xsize=520, ysize=2) xalign 0.5
