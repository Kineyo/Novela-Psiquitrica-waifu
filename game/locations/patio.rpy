## ============================================================================
## EXPLORACIÓN DE LA TARDE Y PATIO DEL HOSPITAL
## Label principal de tarde: exploracion_tarde
## ============================================================================

label exploracion_tarde:
    $ _acciones_tarde = 2

    while _acciones_tarde > 0:
        scene bg_pasillo with fade
        play music "audio/bgm_pasillo.ogg" fadein 1.0

        if bucle == 2:
            show dante pensativo at left, ddlc_reset with dissolve
            if emma_consciente:
                $ _tarde_txt = glitch_text("¿A dónde irás ahora, Dante? (Turnos restantes: {})".format(_acciones_tarde), 1)
                "[_tarde_txt]"
            else:
                "La tarde cae sobre San Judas con una quietud antinatural. (Turnos restantes: [_acciones_tarde])"
        elif acto == 1:
            show dante neutral at left, ddlc_reset with dissolve
            "Las sesiones de la tarde concluyeron. Tienes tiempo para recorrer el hospital antes de regresar a casa. (Turnos restantes: [_acciones_tarde])"
        elif acto == 2:
            show dante pensativo at left, ddlc_reset with dissolve
            "Las luces del corredor parpadean con más frecuencia que ayer. Algo se mueve bajo la rutina del hospital. (Turnos restantes: [_acciones_tarde])"
        else:
            show dante sorprendido at left, ddlc_shake with dissolve
            "El pasillo parece estirarse más allá de sus planos originales. Cada puerta vibra con un pulso eléctrico. (Turnos restantes: [_acciones_tarde])"

        menu:
            "¿Qué zona del hospital deseas visitar? (Restantes: [_acciones_tarde])"

            "Patio interior":
                $ _accion_realizada = True
                call zona_patio
                if _accion_realizada:
                    $ _acciones_tarde -= 1

            "Planta Alta y Dirección":
                $ _accion_realizada = True
                call zona_planta_alta
                if _accion_realizada:
                    $ _acciones_tarde -= 1

            "Pabellón de Habitaciones":
                $ _accion_realizada = True
                call zona_habitaciones
                if _accion_realizada:
                    $ _acciones_tarde -= 1

            "Comedor del Personal":
                $ _accion_realizada = True
                call zona_comedor
                if _accion_realizada:
                    $ _acciones_tarde -= 1

            "Puerta del Ala Norte":
                $ _accion_realizada = True
                call zona_ala_norte
                if _accion_realizada:
                    $ _acciones_tarde -= 1

            "Terminar la jornada y volver a casa":
                $ _acciones_tarde = 0

    return


label zona_patio:
    $ _accion_realizada = True
    scene bg_patio with fade
    play music "audio/bgm_pasillo.ogg" fadein 1.0

    if bucle == 2:
        show dante pensativo at left, ddlc_reset with dissolve
        "El patio está cubierto por una neblina grisácea. El banco de piedra donde solía sentarse alguien del Pabellón C permanece vacío, con la pintura descascarada."
        if emma_consciente:
            "Las hojas de los árboles no caen: se quedan suspendidas un segundo antes de tocar el suelo."
    elif acto == 1:
        "El aire fresco del patio interior alivia el olor a desinfectante. Algunos pacientes aprovechan la hora libre bajo la vigilancia discreta de los muros altos."
    elif acto == 2:
        "El cielo sobre el patio luce encapotado. Las sombras de los barrotes se alargan sobre el césped húmedo."
    else:
        scene bg_patio at ddlc_tint_red with fade
        "El patio parece un decorado recortado contra un cielo sin nubes ni pájaros. El viento suena como estática de radio."

    menu:
        "¿Con quién hablas o qué haces en el patio?"

        "Acercarte a Ruddy junto a las barras de ejercicio":
            call evento_patio_ruddy

        "Buscar a Lanna cerca de los bancos del jardín":
            call evento_patio_lanna

        "Hablar con Emma bajo el porche":
            call evento_patio_emma

        "Conversar con Jude junto a la fuente":
            call evento_patio_jude

        "Buscar a Lisbeth en el banco del fondo" if not lisbeth_eliminada and bucle == 1:
            call evento_patio_lisbeth

        "Examinar el banco vacío del fondo" if lisbeth_eliminada or bucle == 2:
            if "patio_banco_vacio_visto" not in flags:
                $ flags.add("patio_banco_vacio_visto")
                show dante sorprendido at left, ddlc_shake with dissolve
                $ _echo_lis = glitch_text("EXP-04 // NO ENCONTRADO", 2)
                "Te acercas al banco de piedra. Donde debería haber alguien leyendo, solo hay una grieta en el concreto con letras grabadas: \"[_echo_lis]\"."
                if emma_consciente:
                    show emma triste at right, ddlc_deform with dissolve
                    e "No mires ahí mucho tiempo, Dante... ese espacio ya no le pertenece a nadie."
                    hide emma with dissolve
                $ mod_stat("cordura", -4)
            else:
                show dante pensativo at left, ddlc_reset with dissolve
                "El banco de piedra sigue vacío bajo la neblina. La grieta en el concreto ya apenas deja distinguir la inscripción borrada."

        "Inspeccionar el cobertizo de jardinería":
            if "pista_patio_encontrada" not in flags:
                show dante pensativo at left, ddlc_reset
                "Detrás de unas cajas oxidadas descubres un fajo de recibos de incineración fechados hace seis años, con el sello del Ala Norte."
                $ pistas_ala_norte += 1
                $ flags.add("pista_patio_encontrada")
                $ mod_stat("cordura", -3)
                "Has encontrado una pista del Ala Norte. (Total de pistas: [pistas_ala_norte])"
            else:
                "Ya revisaste el cobertizo; solo quedan herramientas de poda y tierra húmeda."

        "Volver al pasillo":
            $ _accion_realizada = False

    return
