## ============================================================================
## PLANTA ALTA Y DIRECCIÓN
## Label: zona_planta_alta
## ============================================================================

label zona_planta_alta:
    $ _accion_realizada = True
    scene bg_planta_alta with fade

    if bucle == 2:
        show dante pensativo at left with dissolve
        "La planta alta huele a cera vieja y papel quemado. Los retratos de antiguos directores parecen mirarte con los ojos ligeramente desviados."
        if emma_consciente:
            "Escuchas pasos suaves detrás de la barandilla, pero al girar solo ves la silueta de Emma desvanecerse entre columnas."
    elif acto == 1:
        "La planta alta alberga las oficinas administrativas, el archivo histórico y el balcón interior que da al patio."
    elif acto == 2:
        "Las carpetas apiladas frente a Dirección llevan etiquetas de colores que nadie te explicó en tu inducción."
    else:
        scene bg_planta_alta at ddlc_shake with fade
        "Los archivadores de la planta alta están abiertos de par en par, pero las hojas en su interior solo contienen líneas repetidas de fechas y nombres tachados."

    menu:
        "¿Qué haces en la Planta Alta?"

        "Hablar con la Hermana Nathaly frente a Dirección":
            call evento_nathaly(dia, bucle)

        "Escuchar los susurros de William en el hueco de la escalera":
            call evento_william(dia, bucle)

        "Hablar con Jude en el balcón superior":
            call evento_planta_alta_jude

        "Hablar con Emma junto a los ventanales":
            call evento_planta_alta_emma

        "Hablar con Ruddy cerca del pasillo de enfermería":
            call evento_planta_alta_ruddy

        "Hablar con Lanna frente a los cuadros antiguos":
            call evento_planta_alta_lanna

        "Hablar con Lisbeth junto al archivo" if not lisbeth_eliminada and bucle == 1:
            call evento_planta_alta_lisbeth

        "Revisar el archivador metálico sin candado":
            if "pista_planta_alta_encontrada" not in flags:
                show dante sorprendido at left
                "Entre informes de mantenimiento encuentras un memorándum firmado por Valmont Capital autorizando 'traslados reservados desde el Orfanato Santa Clara hacia el Ala Norte'."
                $ pistas_ala_norte += 1
                $ flags.add("pista_planta_alta_encontrada")
                $ mod_stat("cordura", -5)
                "Has encontrado una pista clave del Ala Norte. (Total de pistas: [pistas_ala_norte])"
            else:
                "El archivador ya fue revisado. Los demás cajones están sellados con llave."

        "Regresar al pasillo principal":
            $ _accion_realizada = False

    return
