## Pantalla de Expedientes Clínicos
## Muestra la ficha de cada personaje en formato de carpeta clínica.

init python:
    EXPEDIENTES_DATA = [
        {
            "id": "EXP-01",
            "nombre": "Jude",
            "edad": "35 años",
            "rol": "Paciente — Pabellón A",
            "imagen": "images/jude_arrogante.png",
            "origen": "Distrito Alto de Valmont",
            "historia": "Viene de una familia aristocrática de Valmont. A los 24 años heredó la dirección de una firma privada tras la misteriosa ruina de sus socios, y fue internada por delirios de superioridad extrema, hostilidad hacia el personal y aislamiento agresivo.",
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

default expediente_seleccionado = 0

screen expedientes():

    tag menu

    use game_menu(_("Expedientes")):

        hbox:
            spacing 28
            xfill True
            yfill True

            ## Pestañas laterales de la carpeta clínica
            vbox:
                xsize 300
                spacing 10

                text _("ARCHIVO CLÍNICO"):
                    size 22
                    bold True
                    color "#e04f5f"

                viewport:
                    ysize 680
                    scrollbars "vertical"
                    mousewheel True

                    vbox:
                        spacing 8

                        for idx, ficha in enumerate(EXPEDIENTES_DATA):
                            textbutton "[ficha['id']] • [ficha['nombre']]":
                                xsize 275
                                padding (16, 10)
                                action SetVariable("expediente_seleccionado", idx)
                                selected (expediente_seleccionado == idx)
                                idle_background Solid("#2a1e24cc")
                                hover_background Solid("#8c1d24e6")
                                selected_background Solid("#c9343af2")
                                text_size 21
                                text_color "#f2ede6"

            ## Carpeta / Hoja de expediente seleccionado
            $ actual = EXPEDIENTES_DATA[expediente_seleccionado]

            frame:
                xfill True
                ysize 730
                padding (32, 28)
                background Solid("#f3ebd9f5")

                hbox:
                    spacing 30
                    xfill True
                    yfill True

                    ## Información clínica (izquierda)
                    vbox:
                        xsize 560
                        spacing 14

                        frame:
                            xfill True
                            padding (14, 8)
                            background Solid("#8c1d24")
                            text _("EXPEDIENTE CONFIDENCIAL  |  [actual['id']]"):
                                size 20
                                bold True
                                color "#ffffff"

                        text "[actual['nombre']]":
                            size 44
                            bold True
                            color "#1f1a20"

                        text "[actual['rol']]  •  [actual['edad']]":
                            size 22
                            bold True
                            color "#7a1c24"

                        text _("Procedencia: [actual['origen']]"):
                            size 21
                            color "#3d353b"

                        null height 4

                        text _("HISTORIAL DE INGRESO"):
                            size 20
                            bold True
                            color "#7a1c24"

                        text "[actual['historia']]":
                            size 22
                            color "#262226"
                            line_spacing 4

                        null height 6

                        frame:
                            xfill True
                            padding (16, 14)
                            background Solid("#e5d7be")
                            vbox:
                                spacing 6
                                text _("DIAGNÓSTICO"):
                                    size 19
                                    bold True
                                    color "#8c1d24"
                                text "[actual['diagnostico']]":
                                    size 22
                                    bold True
                                    color "#1f1a20"

                    ## Fotografía / Sprite del personaje (derecha)
                    frame:
                        xfill True
                        yfill True
                        padding (10, 10)
                        background Solid("#e5d7be")
                        add actual["imagen"]:
                            fit "contain"
                            xalign 0.5
                            yalign 1.0
