## Bucle principal de días, franjas y doble bucle DDLC — Expediente Carmesí

label mostrar_transicion_expediente:
    show screen transicion_expediente with dissolve
    $ renpy.pause(1.6, hard=False)
    hide screen transicion_expediente with fade
    return


label ciclo_principal:
    $ asegurar_fecha_base()
    $ dia = 1
    $ bucle = 1
    $ acto = 1
    $ franja = "manana"
    $ hud_visible = True

    while dia <= max_dias:
        $ actualizar_acto()
        if cordura <= 0:
            jump final_colapso_mental

        call mostrar_transicion_expediente

        # ---------------------------------------------------------------------
        # FRANJA 1: MAÑANA (Casa del protagonista)
        # ---------------------------------------------------------------------
        $ franja = "manana"
        call rutina_manana_casa
        if cordura <= 0:
            jump final_colapso_mental

        # ---------------------------------------------------------------------
        # FRANJA 2: CONSULTORIO (Lore diario + Sesiones clínicas)
        # ---------------------------------------------------------------------
        $ franja = "consultorio"
        call lore_dante_intro_dia(dia, bucle)
        call sesiones_del_dia(dia, bucle)
        if cordura <= 0:
            jump final_colapso_mental

        $ _reinicio_bucle = False
        if bucle == 1 and (dia >= max_dias or lisbeth_eliminada):
            if not lisbeth_eliminada:
                call climax_lisbeth_bucle1
                if cordura <= 0:
                    jump final_colapso_mental
            call transicion_bucle_2
            $ _reinicio_bucle = True

        if not _reinicio_bucle:
            # -----------------------------------------------------------------
            # FRANJA 3: TARDE (Exploración del hospital)
            # -----------------------------------------------------------------
            $ franja = "tarde"
            call exploracion_tarde
            if cordura <= 0:
                jump final_colapso_mental

            # -----------------------------------------------------------------
            # FRANJA 4: NOCHE (Casa del protagonista)
            # -----------------------------------------------------------------
            $ franja = "noche"
            call rutina_noche_casa
            if cordura <= 0:
                jump final_colapso_mental

            # Desgaste diario base y avance de jornada
            $ mod_stat("comida", -10)
            $ mod_stat("sueno", -28)
            if comida <= 0:
                $ mod_stat("cordura", -6)
                $ renpy.notify("El hambre agota tu mente (-6 Cordura)")
            if sueno <= 0:
                $ mod_stat("cordura", -6)
                $ renpy.notify("El insomnio fractura tu cordura (-6 Cordura)")
            if cordura <= 0:
                jump final_colapso_mental
            $ dia += 1

    # Al completar los 14 días del Bucle 2, resolver el final
    jump resolucion_finales


label transicion_bucle_2:
    $ hud_visible = False
    stop music fadeout 0.8

    scene black with dissolve
    $ _msg_err = glitch_text("ERROR CRITICO: ARCHIVO 'lisbeth.chr' ELIMINADO", 3)
    "[_msg_err]"

    show emma timida at center with dissolve
    show emma timida at center, ddlc_glitch
    $ _msg_emma1 = glitch_text("...¿Doctor Dante? Todo... todo acaba de reiniciarse.", 1)
    e "[_msg_emma1]"
    show emma nerviosa at center, ddlc_deform
    e "Ahora puedo verlo todo. El expediente, los días, las decisiones... Ella ya no está aquí para manipularnos."
    show emma aliviada at center, ddlc_deform
    e "No te preocupes. Esta vez yo cuidaré de este lugar. Volveremos al día uno... juntos."
    hide emma with dissolve

    # Reinicio de estado para el Bucle 2 manteniendo flags persistentes
    $ bucle = 2
    $ dia = 1
    $ acto = 1
    $ franja = "manana"
    $ lisbeth_eliminada = True
    $ emma_consciente = True
    $ carino["lisbeth"] = 0
    $ comida = max(60, comida)
    $ sueno = max(60, sueno)
    $ cordura = max(75, cordura)
    $ agregar_flag("bucle_1_completado")
    $ agregar_flag("emma_bastion_activo")
    call mostrar_transicion_expediente
    $ hud_visible = True
    return


label sesiones_del_dia(dia_actual, bucle_actual):
    scene bg_consultorio at ddlc_reset with fade
    play music "audio/bgm_consultorio.ogg" if_changed fadein 1.0

    $ pacientes_atendidas_hoy = set()
    $ _max_sesiones = 2
    $ _salir_consultorio = False

    if bucle_actual == 2 and dia_actual == 1:
        show emma aliviada at center with dissolve
        show emma aliviada at center, ddlc_deform
        e "Bienvenido de vuelta al primer día, doctor. Qué curioso... parece que falta una carpeta sobre tu escritorio."
        hide emma with dissolve

    # Eventos clave del personal y secundarios en días determinados
    if dia_actual in (3, 8, 12):
        call evento_nathaly(dia_actual, bucle_actual)
        scene bg_consultorio at ddlc_reset with dissolve
        play music "audio/bgm_consultorio.ogg" if_changed fadein 1.0
    elif dia_actual in (4, 9, 13):
        call evento_gonzales(dia_actual, bucle_actual)
        scene bg_consultorio at ddlc_reset with dissolve
        play music "audio/bgm_consultorio.ogg" if_changed fadein 1.0
    elif dia_actual in (5, 10, 14):
        call evento_william(dia_actual, bucle_actual)
        scene bg_consultorio at ddlc_reset with dissolve
        play music "audio/bgm_consultorio.ogg" if_changed fadein 1.0

    while (not _salir_consultorio) and (len(pacientes_atendidas_hoy) < _max_sesiones) and not (bucle_actual == 1 and lisbeth_eliminada):
        scene bg_consultorio at ddlc_reset with dissolve
        play music "audio/bgm_consultorio.ogg" if_changed fadein 1.0
        $ _restantes = _max_sesiones - len(pacientes_atendidas_hoy)
        $ _titulo_menu = "Consultorio — Día {} (Sesiones restantes: {})".format(dia_actual, _restantes)
        if bucle_actual == 2 and acto >= 2:
            $ _titulo_menu = glitch_text(_titulo_menu, 1)

        menu:
            "[_titulo_menu]"

            "Atender a Jude (Pabellón A)" if "jude" not in pacientes_atendidas_hoy:
                $ pacientes_atendidas_hoy.add("jude")
                call sesion_jude(dia_actual, bucle_actual)

            "Atender a Emma (Pabellón B)" if "emma" not in pacientes_atendidas_hoy:
                $ pacientes_atendidas_hoy.add("emma")
                call sesion_emma(dia_actual, bucle_actual)

            "Atender a Ruddy (Pabellón B)" if "ruddy" not in pacientes_atendidas_hoy:
                $ pacientes_atendidas_hoy.add("ruddy")
                call sesion_ruddy(dia_actual, bucle_actual)

            "Atender a Lisbeth (Pabellón C)" if (not lisbeth_eliminada) and ("lisbeth" not in pacientes_atendidas_hoy):
                $ pacientes_atendidas_hoy.add("lisbeth")
                call sesion_lisbeth(dia_actual, bucle_actual)

            "[[ARCHIVO ELIMINADO — Lisbeth]" if lisbeth_eliminada and ("lisbeth" not in pacientes_atendidas_hoy):
                $ pacientes_atendidas_hoy.add("lisbeth")
                call sesion_lisbeth(dia_actual, bucle_actual)

            "Atender a Lanna (Pabellón C)" if "lanna" not in pacientes_atendidas_hoy:
                $ pacientes_atendidas_hoy.add("lanna")
                call sesion_lanna(dia_actual, bucle_actual)

            "Cerrar consultas por hoy" if len(pacientes_atendidas_hoy) >= 1:
                $ _salir_consultorio = True

    return


label resolucion_finales:
    $ hud_visible = False

    if cordura <= 0:
        jump final_colapso_mental

    # Selección de ruta por mayor cariño acumulado
    python:
        candidatas = ["jude", "emma", "ruddy", "lanna"]
        mejor_valor = max(carino.get(c, 0) for c in candidatas)
        empatadas = [c for c in candidatas if carino.get(c, 0) == mejor_valor]
        mejor_char = empatadas[0]

    # Si se descubrió la verdad del Ala Norte con cordura suficiente, final verdadero
    if pistas_ala_norte >= 8 and cordura >= 40:
        if mejor_valor < 50:
            jump final_verdadero
        menu:
            "Las puertas selladas del Ala Norte y los vínculos construidos en San Judas exigen una última decisión."
            "Abrir el Ala Norte y exponer toda la verdad de San Judas":
                jump final_verdadero
            "Priorizar tu vínculo personal con las pacientes":
                pass

    if len(empatadas) > 1 and mejor_valor >= 50:
        menu:
            "Varios vínculos alcanzaron la misma intensidad al cierre del expediente. ¿A quién priorizas?"
            "Jude (Pabellón A)" if "jude" in empatadas:
                $ mejor_char = "jude"
            "Emma (Pabellón B)" if "emma" in empatadas:
                $ mejor_char = "emma"
            "Ruddy (Pabellón B)" if "ruddy" in empatadas:
                $ mejor_char = "ruddy"
            "Lanna (Pabellón C)" if "lanna" in empatadas:
                $ mejor_char = "lanna"

    if mejor_char == "jude":
        if mejor_valor >= 50 and cordura >= 30:
            jump final_jude_bueno
        else:
            jump final_jude_tragico
    elif mejor_char == "emma":
        if not emma_consciente:
            if mejor_valor >= 50 and cordura >= 30:
                jump final_emma_bueno
            else:
                jump final_emma_tragico
        elif mejor_valor < 35:
            jump final_emma_tragico
        elif "emma_alcanzada_bucle2" in flags and mejor_valor >= 65 and cordura >= 45:
            menu:
                "El vínculo con Emma ha atravesado ambos bucles. Su expediente puede cerrarse definitivamente o quedar suspendido en su refugio."
                "Cerrar el expediente y cruzar hacia el exterior con Emma":
                    jump final_emma_bueno
                "Enfrentar el bastión de Emma al borde de la medianoche":
                    jump final_emma_bucle2
        else:
            jump final_emma_bucle2
    elif mejor_char == "ruddy":
        if mejor_valor >= 50 and cordura >= 30:
            jump final_ruddy_bueno
        else:
            jump final_ruddy_tragico
    else:
        if mejor_valor >= 50 and cordura >= 30:
            jump final_lanna_bueno
        else:
            jump final_lanna_tragico
