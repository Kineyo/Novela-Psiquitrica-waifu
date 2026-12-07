## ============================================================================
## ALA NORTE (ZONA CLAUSURADA / NÚCLEO DEL MISTERIO)
## Label: zona_ala_norte
## ============================================================================

label zona_ala_norte:
    scene bg_ala_norte with fade

    if bucle == 2:
        scene bg_ala_norte at ddlc_tint_red with fade
        show dante sorprendido at left, ddlc_shake with dissolve
        "La doble puerta del Ala Norte ya no tiene cadenas. El aire que sale del interior huele a ozono, papel viejo y ceniza de Oakhaven."
        if emma_consciente:
            if "ala_norte_emma_bucle2_vista" not in flags:
                $ flags.add("ala_norte_emma_bucle2_vista")
                show emma triste at right, ddlc_deform with dissolve
                $ _emma_norte = glitch_text("No entres más profundo, Dante... Todo lo que había aquí nos destruyó una vez.", 2)
                e "[_emma_norte]"
                e "Si terminas de abrir este archivo, tendremos que enfrentar lo que quede cuando el hospital desaparezca."
                hide emma with dissolve
            else:
                "Sientes la presencia silenciosa de Emma detrás de ti, observando el umbral abierto sin volver a pronunciar palabra."
        if "pista_ala_norte_bucle2" not in flags:
            "En el umbral recoges una placa de cristal quemada con los códigos de los cinco expedientes."
            $ pistas_ala_norte += 1
            $ flags.add("pista_ala_norte_bucle2")
            $ mod_stat("cordura", -8)
            "Pistas del Ala Norte: [pistas_ala_norte]."
        return

    if acto == 1 or pistas_ala_norte < 2:
        show dante pensativo at left, ddlc_reset with dissolve
        "Un portón de acero gris bloquea el acceso al Ala Norte. Un letrero descolorido advierte: 'ACCESO RESTRINGIDO — CUARENTENA INDEFINIDA'."
        "A través de la mirilla opaca solo distingues un corredor oscuro y un zumbido constante."
        if "pista_ala_norte_puerta" not in flags:
            "Junto al marco inferior encuentras una tarjeta de acceso rota con el logotipo compartido de San Judas y Valmont."
            $ pistas_ala_norte += 1
            $ flags.add("pista_ala_norte_puerta")
            "Has encontrado una pista del Ala Norte. (Total de pistas: [pistas_ala_norte])"
        elif "pista_gonzales_llave" in flags:
            "Pruebas la llave maestra del Sr. Gonzales: gira en la primera cerradura, pero el portón cuenta con una doble cerradura conectada a un lector interno. Aún necesitas reunir más pistas y el código de acceso para abrirla."
        else:
            "La puerta principal cuenta con una doble cerradura reforzada. Sin la llave adecuada ni más información sobre el acceso interno, no puedes avanzar más allá."
    elif acto == 2:
        show dante sorprendido at left, ddlc_reset with dissolve
        if "pista_gonzales_llave" in flags:
            "Gracias a la llave maestra del Sr. Gonzales y a las pistas que has reunido, la segunda cerradura de la puerta lateral cede ligeramente y logras entreabrir el acceso unos centímetros."
        else:
            "El candado de la puerta lateral cede ligeramente gracias a las pistas que has reunido. Logras entreabrir el acceso unos centímetros."
        "Al otro lado no hay camas de cuarentena: ves escritorios con monitores antiguos, cables gruesos y carpetas con el sello 'PROYECTO CARMESÍ'."
        if "pista_ala_norte_registro" not in flags:
            "Antes de que se oigan pasos en el pasillo, alcanzas a fotografiar un listado de ingresos que vincula a Jude, Emma, Ruddy, Lisbeth y Lanna."
            $ pistas_ala_norte += 1
            $ flags.add("pista_ala_norte_registro")
            $ mod_stat("cordura", -7)
            "Has encontrado una pista decisiva del Ala Norte. (Total de pistas: [pistas_ala_norte])"
        else:
            "Ya fotografiaste el listado del Proyecto Carmesí. Se oyen pasos al otro extremo del corredor y prefieres cerrar antes de ser descubierto."
    else:
        scene bg_ala_norte at ddlc_glitch with fade
        show dante sorprendido at left, ddlc_shake with dissolve
        "La puerta del Ala Norte está completamente abierta. Las paredes de concreto se disuelven en columnas de texto y datos clínicos."
        if "ala_norte_lisbeth_acto3_vista" not in flags:
            $ flags.add("ala_norte_lisbeth_acto3_vista")
            show lisbeth inquietante at right, ddlc_glitch with dissolve
            $ _lis_norte = glitch_text("Al fin llegaste hasta aquí, Dante. Pero la verdad no está en estas carpetas... está en quién controla tu pantalla.", 2)
            li "[_lis_norte]"
            hide lisbeth with dissolve
        else:
            "Los monitores del fondo parpadean con líneas de código residual, pero la silueta de Lisbeth ya no responde desde la pantalla."
        if "pista_ala_norte_servidor" not in flags:
            $ pistas_ala_norte += 1
            $ flags.add("pista_ala_norte_servidor")
            $ mod_stat("cordura", -10)
            "Has desbloqueado el registro central del Ala Norte. (Total de pistas: [pistas_ala_norte])"

    return
