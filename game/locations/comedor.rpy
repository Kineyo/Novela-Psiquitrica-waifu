## ============================================================================
## COMEDOR DEL HOSPITAL
## Label: zona_comedor
## ============================================================================

label zona_comedor:
    $ _accion_realizada = True
    scene bg_comedor with fade

    if bucle == 2:
        show dante pensativo at left with dissolve
        "El comedor está casi desierto. Cuatro bandejas intactas reposan en las mesas, pero una quinta silla fue apartada contra la pared."
        if emma_consciente:
            "Sobre el mostrador hay una nota escrita con lápiz: 'Come algo, por favor. No quiero que te debilites dentro del bucle.'"
    elif acto == 1:
        "El comedor huele a caldo caliente y pan tostado. Es el único rincón de San Judas donde la tensión clínica parece ceder por unos minutos."
    elif acto == 2:
        "Las conversaciones en el comedor se apagan apenas entras. El personal evita mirarte directamente."
    else:
        scene bg_comedor at ddlc_shake with fade
        "Las bandejas del comedor están alineadas con simetría matemática, todas con la misma porción congelada en el tiempo."

    menu:
        "¿Qué haces en el comedor?"

        "Tomar café y comer algo (+Comida / +Cordura)":
            if bucle == 2 or acto == 3:
                "Te sientas a comer en silencio. La comida sabe plana, como si solo cumpliera la función de mantener tus estadísticas estables."
                $ mod_stat("comida", 20)
                $ mod_stat("cordura", 4)
            else:
                "Pides un plato caliente y un café cargado. Recuperas energía para lo que queda de la tarde."
                $ mod_stat("comida", 25)
                $ mod_stat("cordura", 4)

        "Charlar con el Sr. Gonzales junto a la barra":
            call evento_gonzales(dia, bucle)

        "Revisar el libro de entregas de cocina":
            if "pista_comedor_encontrada" not in flags:
                show dante pensativo at left
                "En el reverso del libro de suministros hay anotaciones de raciones nocturnas enviadas al 'Sector Norte — Personal de Guardia' durante los últimos cinco años, pese a que el ala figura clausurada."
                $ pistas_ala_norte += 1
                $ flags.add("pista_comedor_encontrada")
                $ mod_stat("cordura", -3)
                "Has encontrado una pista del Ala Norte. (Total de pistas: [pistas_ala_norte])"
            else:
                "El libro de entregas no muestra más anotaciones fuera de lo común."

        "Salir del comedor":
            $ _accion_realizada = False

    return
