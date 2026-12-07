## Pantalla de Expedientes Clínicos Dinámicos
## Reacciona dinámicamente a: acto, bucle, lisbeth_eliminada y emma_consciente.

init python:
    EXPEDIENTES_DATA = [
        {
            "id": "EXP-01",
            "nombre": "Jude",
            "edad": "35 años",
            "rol": "Paciente — Pabellón A",
            "imagen": "images/jude_arrogante.png",
            "origen": "Distrito Alto de Valmont",
            "historia": "Viene de una familia aristocrática de Valmont. A los 24 años, tras la muerte de sus padres, heredó la dirección de la firma familiar junto a sus socios Henrik y Marlowe, quienes terminaron traicionándola; fue internada por supuestos delirios de superioridad extrema, hostilidad hacia el personal y aislamiento agresivo.",
            "diagnostico": "Trastorno Narcisista de la Personalidad con rasgos paranoides."
        },
        {
            "id": "EXP-02",
            "nombre": "Emma",
            "edad": "24 años",
            "rol": "Paciente — Pabellón B",
            "imagen": "images/emma_timida.png",
            "origen": "Barrio Sur de Oakhaven",
            "historia": "Viene de un hogar humilde en Oakhaven. A los 17 años sufrió la pérdida repentina de su única hermana en un incendio, y fue internada por mutismo selectivo, crisis de ansiedad severa y conductas de autoabandono.",
            "diagnostico": "Trastorno Depresivo Mayor con ansiedad social crónica."
        },
        {
            "id": "EXP-03",
            "nombre": "Ruddy",
            "edad": "26 años",
            "rol": "Paciente — Pabellón B",
            "imagen": "images/ruddy_tensa.png",
            "origen": "Zona Industrial de Redcliff",
            "historia": "Viene de los suburbios industriales de Redcliff. A los 19 años abandonó su entrenamiento deportivo tras un altercado grave, y fue internada por estallidos compulsivos de ira, hiperactividad nocturna y desconfianza hacia la autoridad.",
            "diagnostico": "Trastorno Explosivo Intermitente e impulsividad severa."
        },
        {
            "id": "EXP-04",
            "nombre": "Lisbeth",
            "edad": "20 años",
            "rol": "Paciente — Pabellón C",
            "imagen": "images/lisbeth_neutral.png",
            "origen": "Orfanato Santa Clara",
            "historia": "Viene del antiguo Orfanato Santa Clara en las afueras. A los 14 años sobrevivió a un cierre abrupto de la institución bajo circunstancias nunca aclaradas, y fue internada por disociación emocional y fijación obsesiva con el silencio.",
            "diagnostico": "Trastorno Disociativo con afecto plano y rasgos obsesivos."
        },
        {
            "id": "EXP-05",
            "nombre": "Lanna",
            "edad": "29 años",
            "rol": "Paciente — Pabellón C",
            "imagen": "images/lanna_impredecible.png",
            "origen": "Colonia Bohemia de Mirador",
            "historia": "Viene de los talleres artísticos de Mirador. A los 23 años perdió el reconocimiento de su obra tras un colapso nervioso, y fue internada por abuso de sustancias, alucinaciones cromáticas y episodios maníacos impredecibles.",
            "diagnostico": "Trastorno Bipolar tipo I con dependencia química."
        },
        {
            "id": "EXP-06",
            "nombre": "William",
            "edad": "28 años",
            "rol": "Paciente Secundario — Ala Norte",
            "imagen": "images/william_extrano.png",
            "origen": "Pueblo costero de Blackport",
            "historia": "Viene de Blackport. A los 27 años aseguró haber presenciado un ritual en una capilla abandonada, y fue internado por insomnio prolongado, soliloquios constantes y la convicción de sufrir una posesión.",
            "diagnostico": "Psicosis paranoide con alucinaciones auditivas."
        },
        {
            "id": "STAFF-01",
            "nombre": "Dr. Dante",
            "edad": "25 años",
            "rol": "Psiquiatra Asignado (Protagonista)",
            "imagen": "images/dante_amable.png",
            "origen": "Facultad Central de Medicina",
            "historia": "Viene de la capital tras graduarse con honores en psiquiatría clínica. A los 25 años aceptó la vacante en San Judas pese a la mala fama del recinto, decidido a escuchar a quienes el sistema dio por perdidos.",
            "diagnostico": "Personal médico — Sin historial patológico."
        },
        {
            "id": "STAFF-02",
            "nombre": "Hermana Nathaly",
            "edad": "49 años",
            "rol": "Directora del Hospital",
            "imagen": "images/nathaly_estricta.png",
            "origen": "Orden de San Judas",
            "historia": "Viene de una orden religiosa estricta. A los 32 años asumió la dirección administrativa del hospital, imponiendo disciplina rígida y hermetismo absoluto sobre los archivos del ala norte.",
            "diagnostico": "Personal directivo — Rigidez dogmática."
        },
        {
            "id": "STAFF-03",
            "nombre": "Sr. Gonzales",
            "edad": "52 años",
            "rol": "Encargado de Mantenimiento",
            "imagen": "images/gonzales_amigable.png",
            "origen": "Barrio Antiguo de San Judas",
            "historia": "Viene del vecindario cercano al hospital. A los 30 años comenzó a trabajar como conserje y ha visto pasar a decenas de médicos, conservando la calma y un manojo de llaves para casi cualquier puerta.",
            "diagnostico": "Personal de apoyo — Resiliencia ejemplar."
        }
    ]

    def get_expedientes_dinamicos(acto_actual=1, bucle_actual=1, lisbeth_elim=False, emma_cons=False):
        fichas = []
        for base in EXPEDIENTES_DATA:
            f = dict(base)
            f["nota_oculta"] = ""
            f["corrupto"] = False
            fid = f["id"]

            if bucle_actual == 2 or lisbeth_elim:
                if fid == "EXP-04":
                    f["nombre"] = "{s}Lisbeth{/s} [ARCHIVO ELIMINADO]"
                    f["edad"] = "?? años"
                    f["rol"] = "[REGISTRO PURGADO — PABELLÓN C]"
                    f["imagen"] = "images/lisbeth_inquietante.png"
                    f["origen"] = "[DATOS CORRUPTOS // SANTA CLARA]"
                    f["historia"] = "El contenido de este expediente fue sobrescrito tras el colapso del Bucle 1. Solo quedan marcas de borrado y líneas de código rotas."
                    f["diagnostico"] = "ERROR: Sujeto eliminado del archivo activo."
                    f["nota_oculta"] = "No vuelvas a buscarla. Ya no puede tocar tus decisiones."
                    f["corrupto"] = True
                elif fid == "EXP-02":
                    f["imagen"] = "images/emma_nerviosa.png" if emma_cons else f["imagen"]
                    f["rol"] = "Paciente — Pabellón B [CONSCIENCIA ACTIVA]" if emma_cons else f["rol"]
                    f["historia"] = (
                        "El incendio en Oakhaven fue provocado para encubrir pruebas vinculadas a San Judas. "
                        "En este segundo ciclo, Emma recuerda cada palabra del Bucle 1."
                    )
                    f["diagnostico"] = "Culpa del sobreviviente // Hiperconsciencia del sistema."
                    f["nota_oculta"] = (
                        "\"Ahora yo sostengo el expediente, Dante. Quédate aquí conmigo y nadie volverá a sufrir.\""
                        if emma_cons else "Algo en su mirada parece recordar cosas que aún no han pasado."
                    )
                    f["corrupto"] = bool(emma_cons)
                elif fid == "EXP-01":
                    f["historia"] += "\n\n[ANEXO BUCLE 2]: Sus socios en Valmont financiaban el Ala Norte. Siente que ya libró esta batalla antes."
                    f["nota_oculta"] = "Déjà vu persistente respecto a una cuarta paciente en el Pabellón C."
                elif fid == "EXP-03":
                    f["historia"] += "\n\n[ANEXO BUCLE 2]: Rechaza los sedantes con mayor fuerza; pregunta constantemente por 'la chica que falta'."
                    f["nota_oculta"] = "Sus reflejos reaccionan antes de que ocurran los eventos."
                elif fid == "EXP-05":
                    f["imagen"] = "images/lanna_frustrada.png"
                    f["historia"] += "\n\n[ANEXO BUCLE 2]: Sus lienzos muestran siluetas deformadas y un espacio vacío donde antes pintaba cuatro rostros."
                    f["nota_oculta"] = "Pinta el contorno exacto de la habitación C-04 vacía."
                elif fid == "EXP-06":
                    f["imagen"] = "images/william_alterado.png"
                    f["diagnostico"] = "Testigo de las costuras entre el Bucle 1 y el Bucle 2."
                    f["nota_oculta"] = "\"Cambiaron de dueña, doctor... pero la jaula sigue cerrada.\""
                elif fid == "STAFF-01":
                    f["nota_oculta"] = "Eres el único que conserva la llave para cerrar ambos bucles."

            elif acto_actual == 2:
                if fid == "EXP-01":
                    f["nota_oculta"] = "Nota al margen: El diagnóstico narcisista fue redactado sin firma médica válida."
                elif fid == "EXP-02":
                    f["nota_oculta"] = "Nota al margen: El informe policial de Oakhaven fue sellado por orden privada."
                elif fid == "EXP-03":
                    f["nota_oculta"] = "Nota al margen: La Hermana Nathaly duplicó su dosis de sedantes esta semana."
                elif fid == "EXP-04":
                    f["imagen"] = "images/lisbeth_pensativa.png"
                    f["diagnostico"] = "Trastorno Disociativo... [LÍNEA TACHADA: Observa directamente al evaluador]."
                    f["nota_oculta"] = "¿Notas que estás leyendo esto desde el menú, jugador?"
                    f["corrupto"] = True
                elif fid == "EXP-05":
                    f["nota_oculta"] = "Sus bocetos reproducen planos exactos del Ala Norte."
                elif fid == "EXP-06":
                    f["imagen"] = "images/william_susurrando.png"
                    f["nota_oculta"] = "\"Las variables de cariño están siendo alteradas.\""

            elif acto_actual >= 3:
                f["corrupto"] = True
                if fid == "EXP-04":
                    f["imagen"] = "images/lisbeth_inquietante.png"
                    f["rol"] = "ARQUITECTA DEL ARCHIVO — PABELLÓN C"
                    f["historia"] = "Santa Clara fue solo el comienzo. Cuando entendí que todo este hospital cabía en unas líneas de texto, decidí quedarme solo contigo."
                    f["diagnostico"] = "SOLO TÚ Y YO EN EL EXPEDIENTE."
                    f["nota_oculta"] = "No intentes borrarme."
                else:
                    f["diagnostico"] = "{s}" + f["diagnostico"] + "{/s}  [CONTROLADO POR EXP-04]"
                    f["nota_oculta"] = "Este expediente ya no importa. Vuelve con Lisbeth."

            fichas.append(f)
        return fichas

default expediente_seleccionado = 0

screen expedientes():

    tag menu

    $ lista_expedientes = get_expedientes_dinamicos(acto, bucle, lisbeth_eliminada, emma_consciente)
    $ idx_seguro = min(expediente_seleccionado, len(lista_expedientes) - 1)
    $ actual = lista_expedientes[idx_seguro]
    $ es_modo_corrupto = (bucle == 2 or acto >= 3 or actual["corrupto"])

    use game_menu(_("Expedientes")):

        hbox:
            spacing 28
            xfill True
            yfill True

            ## Pestañas laterales de la carpeta clínica
            vbox:
                xsize 310
                spacing 10

                text (_("ARCHIVO [[ALTERADO]") if (bucle == 2 or acto >= 3) else _("ARCHIVO CLÍNICO")):
                    size 22
                    bold True
                    color ("#ff4d6d" if (bucle == 2 or acto >= 3) else "#e04f5f")

                viewport:
                    ysize 680
                    scrollbars "vertical"
                    mousewheel True

                    vbox:
                        spacing 8

                        for idx, ficha in enumerate(lista_expedientes):
                            textbutton "[ficha['id']] • [ficha['nombre']]":
                                xsize 285
                                padding (16, 10)
                                action SetVariable("expediente_seleccionado", idx)
                                selected (idx_seguro == idx)
                                idle_background Solid("#2a1e24cc")
                                hover_background Solid("#8c1d24e6")
                                selected_background Solid("#c9343af2")
                                text_size 20
                                text_color ("#ff99aa" if ficha["corrupto"] else "#f2ede6")

            ## Carpeta / Hoja de expediente seleccionado
            frame:
                xfill True
                ysize 730
                padding (32, 28)
                background Solid("#e8d5d5f5" if es_modo_corrupto else "#f3ebd9f5")

                hbox:
                    spacing 30
                    xfill True
                    yfill True

                    ## Información clínica (izquierda)
                    viewport:
                        xsize 585
                        yfill True
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        side_spacing 10

                        vbox:
                            xsize 555
                            spacing 12

                            frame:
                                xfill True
                                padding (14, 8)
                                background Solid("#590d16" if es_modo_corrupto else "#8c1d24")
                                text _("EXPEDIENTE CONFIDENCIAL  |  [actual['id']]"):
                                    size 20
                                    bold True
                                    color "#ffffff"

                            text "[actual['nombre']]":
                                size 36
                                bold True
                                color "#1f1a20"

                            text "[actual['rol']]  •  [actual['edad']]":
                                size 21
                                bold True
                                color "#7a1c24"

                            text _("Procedencia: [actual['origen']]"):
                                size 20
                                color "#3d353b"

                            null height 2

                            text _("HISTORIAL DE INGRESO"):
                                size 19
                                bold True
                                color "#7a1c24"

                            text "[actual['historia']]":
                                size 20
                                color "#262226"
                                line_spacing 4

                            null height 4

                            frame:
                                xfill True
                                padding (16, 12)
                                background Solid("#d9c2c2" if es_modo_corrupto else "#e5d7be")
                                vbox:
                                    spacing 6
                                    text _("DIAGNÓSTICO"):
                                        size 18
                                        bold True
                                        color "#8c1d24"
                                    text "[actual['diagnostico']]":
                                        size 20
                                        bold True
                                        color "#1f1a20"

                            if actual["nota_oculta"]:
                                frame:
                                    xfill True
                                    padding (14, 10)
                                    background Solid("#2b1218eb")
                                    text "[actual['nota_oculta']]":
                                        size 18
                                        italic True
                                        color "#ff99aa"

                    ## Fotografía / Sprite del personaje (derecha)
                    frame:
                        xfill True
                        yfill True
                        padding (10, 10)
                        background Solid("#d9c2c2" if es_modo_corrupto else "#e5d7be")
                        add actual["imagen"]:
                            fit "contain"
                            xalign 0.5
                            yalign 1.0
