## ============================================================================
## PABELLÓN DE HABITACIONES (Pabellones A, B y C)
## Label: zona_habitaciones
## ============================================================================

label zona_habitaciones:
    $ _accion_realizada = True
    scene bg_habitaciones with fade

    if bucle == 2:
        show dante pensativo at left with dissolve
        "El corredor de habitaciones está en penumbra. Las placas metálicas de las puertas brillan con un tono rojizo; la cuarta puerta del Pabellón C parece haber sido pintada encima."
    elif acto == 1:
        "Recorres el ala de dormitorios. Cada pabellón mantiene su propio silencio: puertas pesadas en el Pabellón A, murmullos en el B y una calma fría en el C."
    elif acto == 2:
        "Al pasar frente a las habitaciones percibes que varias cerraduras fueron forzadas desde adentro en algún momento."
    else:
        scene bg_habitaciones at ddlc_tint_red with fade
        "Las puertas del corredor parecen multiplicarse en perspectiva. Cada número de habitación parpadea antes de estabilizarse."

    menu:
        "¿Qué habitación deseas visitar?"

        "Pabellón A — Habitación de Jude":
            call evento_habitacion_jude

        "Pabellón B — Habitación de Emma":
            call evento_habitacion_emma

        "Pabellón B — Habitación de Ruddy":
            call evento_habitacion_ruddy

        "Pabellón C — Habitación de Lanna":
            call evento_habitacion_lanna

        "Pabellón C — Habitación de Lisbeth" if not lisbeth_eliminada and bucle == 1:
            call evento_habitacion_lisbeth

        "Pabellón C — Puerta C-04 [[ELIMINADA]" if lisbeth_eliminada or bucle == 2:
            if "puerta_c04_vista" not in flags:
                $ flags.add("puerta_c04_vista")
                show dante sorprendido at left, ddlc_glitch with dissolve
                $ _puerta_err = glitch_text("HABITACIÓN C-04 // REGISTRO PURGADO", 2)
                "Abres la puerta C-04. No hay cama, ni ventana, ni paredes reales: solo un cuarto blanco donde flotan fragmentos de texto ilegible: \"[_puerta_err]\"."
                if emma_consciente:
                    show emma nerviosa at right, ddlc_deform with dissolve
                    e "Cierra la puerta, Dante. Ya no queda nadie ahí dentro... ahora todo el expediente está conmigo."
                    hide emma with dissolve
                $ mod_stat("cordura", -6)
            else:
                show dante pensativo at left, ddlc_reset with dissolve
                "La puerta C-04 permanece cubierta de pintura fresca. Al apoyar la mano en el picaporte, solo percibes un zumbido sordo tras la madera."

        "Revisar el carro de lavandería del pasillo":
            if "pista_habitaciones_encontrada" not in flags:
                show dante pensativo at left, ddlc_reset
                "Oculto bajo sábanas limpias hallas un brazalete de identificación infantil con el nombre 'SANTA CLARA — SUJETO 04'."
                $ pistas_ala_norte += 1
                $ flags.add("pista_habitaciones_encontrada")
                $ mod_stat("cordura", -4)
                "Has encontrado una pista del Ala Norte. (Total de pistas: [pistas_ala_norte])"
            else:
                "El carro de lavandería solo contiene toallas dobladas y jabón neutro."

        "Volver al pasillo":
            $ _accion_realizada = False

    return
