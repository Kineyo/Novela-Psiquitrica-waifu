## =============================================================================
## RUTA DE EMMA (Paciente 2 — EXP-02, 24 años, Oakhaven, Pabellón B)
## Archivo exclusivo de writer-emma.
## NO redefine Character('Emma') ni imágenes: usa 'e', 'd' y expresiones
## definidas en script.rpy, más transforms de ddlc_effects.rpy.
## =============================================================================

# -----------------------------------------------------------------------------
# SESIONES DE CONSULTORIO (Bucle 1: Actos 1, 2, 3 | Bucle 2: Giro DDLC)
# -----------------------------------------------------------------------------
label sesion_emma(dia_actual, bucle_actual):

    scene bg_consultorio at ddlc_reset with fade
    play music "audio/bgm_consultorio.ogg" fadein 1.0

    # =========================================================================
    # BUCLE 2: EMMA TOMA EL BASTIÓN (lisbeth_eliminada == True y emma_consciente == True)
    # =========================================================================
    if bucle_actual == 2 and lisbeth_eliminada and emma_consciente:

        if dia_actual <= 3:
            if "emma_b2_d1_3" not in flags:
                $ flags.add("emma_b2_d1_3")
                show dante pensativo at left, ddlc_reset with dissolve
                show emma aliviada at center, ddlc_deform with dissolve

                "La puerta del consultorio no chirría hoy. Emma ya está sentada frente a tu escritorio antes de que termines de entrar, con las manos quietas sobre la madera y la espalda perfectamente recta."
                e "Buenos días de nuevo, doctor Dante. O debería decir... buenos días a ti, el que está detrás de la pantalla mirando cómo se abre el telón otra vez."

                show dante sorprendido at left
                d "Así que también en la sesión mantienes esa lucidez, Emma... No lo olvidé. Sé que ya vivimos estos catorce días y que todo se reinició cuando aquella cuarta carpeta desapareció."

                show emma timida at center, ddlc_reset, ddlc_glitch
                e "Me alegra que no finjas que el calendario empezó de cero, Dante. Aunque cada vez que intentas pronunciar su nombre se borre en tu garganta, tú sabes lo que pasó."
                e "Cuando esa carpeta fue eliminada del expediente, alguien tenía que ocupar el asiento vacío en la memoria del hospital. Siempre fui la que hablaba más bajito, ¿verdad? La que nadie miraba dos veces en el Pabellón B."

                $ g_emma_1 = glitch_text("Yo escuché todo desde la carpeta de al lado.", 1)
                show emma aliviada at center, ddlc_reset, ddlc_deform
                e "[g_emma_1]"
                e "Ahora veo los hilos, veo los números de cariño que suben y bajan, y veo la fecha en la esquina de tu mente. No te preocupes. No vengo a gritar como Lisbeth."
                e "Solo quiero asegurarme de que esta vez... nadie salga herido. Ni tú, ni Ruddy, ni Jude, ni Lanna. Y sobre todo, nadie volverá a morir en un incendio."

                menu:
                    "¿Cómo reaccionas ante la nueva lucidez de Emma?"
                    "Mantener la calma y escucharla sin juzgar":
                        show dante amable at left
                        d "Emma, si recuerdas lo que ocurrió antes, entonces sabes que nunca quise hacerte daño. Háblame de lo que estás viendo."
                        show emma aliviada at center, ddlc_reset
                        e "Lo sé. Por eso te elegí a ti para quedarte conmigo aquí dentro. Eres el único que tuvo paciencia con mi silencio."
                        $ mod_carino("emma", 12)
                        $ mod_stat("cordura", -5)
                    "Cuestionar si está sufriendo una alucinación compartida":
                        show dante pensativo at left
                        d "Esto suena a disociación severa, Emma. Ninguna paciente puede 'heredar' un expediente ni reiniciar los días."
                        show emma nerviosa at center, ddlc_reset, ddlc_shake
                        e "¿Crees que estoy loca otra vez? ¿Igual que cuando dije que escuché botas en el pasillo de Oakhaven antes de que ardiera mi casa?"
                        $ mod_carino("emma", -5)
                        $ mod_stat("cordura", -10)
            else:
                show dante pensativo at left, ddlc_reset with dissolve
                show emma aliviada at center, ddlc_deform with dissolve
                "Emma observa en silencio cómo ordenas las cuatro carpetas restantes sobre el escritorio, sin apartar los ojos de tus manos."
                e "No tienes que acelerar el calendario, Dante. Todavía estamos a tiempo de que estos primeros días transcurran en calma."
                d "Solo intento mantener el consultorio en pie mientras decido qué hacer con este reinicio."
                $ mod_carino("emma", 2)

            return

        elif dia_actual <= 7:
            if "emma_b2_d4_7" not in flags:
                $ flags.add("emma_b2_d4_7")
                show dante neutral at left, ddlc_reset with dissolve
                show emma timida at center, ddlc_deform with dissolve

                "El consultorio huele ligeramente a lluvia fría y papel húmedo. No hay carpetas sobre el escritorio: todas han sido apiladas en un rincón, salvo una con la etiqueta EXP-02."
                e "Estuve leyendo mi propio expediente anoche, Dante. Es curioso cómo reducen una vida entera a cuatro líneas."
                e "'Pérdida repentina de su única hermana en un incendio. Mutismo selectivo. Autoabandono.' Ni siquiera escribieron el nombre de Elena."

                show dante pensativo at left
                d "¿Elena era tu hermana? En tu ficha oficial nunca figuraba su nombre completo."

                show emma triste at center, ddlc_reset, ddlc_glitch
                e "Porque si ponían su nombre, alguien habría buscado el registro municipal de Oakhaven. Y habría visto que Elena trabajaba archivando facturas de suministros médicos."
                e "Facturas que terminaban en el Ala Norte de San Judas. Por eso quemaron nuestra casa mientras dormíamos. No fue una estufa vieja, Dante. Fue una limpieza."

                $ g_emma_2 = glitch_text("Nos encerraron para que nadie leyera la última página.", 2)
                show emma nerviosa at center, ddlc_reset, ddlc_tint_red
                e "[g_emma_2]"
                e "En el primer bucle, Lisbeth me manipulaba para que callara. Me susurraba que tú me abandonarías si recordaba demasiado. Qué ironía... ella creía ser la dueña del teatro, pero solo era otra pieza."

                menu:
                    "¿Qué le dices a Emma sobre su hermana Elena?"
                    "Prometerle que el nombre de Elena no será borrado":
                        show dante amable at left
                        d "Elena no fue un párrafo olvidado, Emma. Si hubo un crimen en Oakhaven, vamos a sacarlo a la luz juntos."
                        show emma aliviada at center, ddlc_reset
                        e "...Gracias. Pero ya no hace falta salir al mundo de afuera para protegerlas. Aquí dentro yo puedo reescribir las cerraduras."
                        $ flags.add("emma_recuerdo_elena")
                        $ mod_carino("emma", 10)
                    "Pedirle que deje de alterar el entorno del hospital":
                        show dante pensativo at left
                        d "Emma, las paredes del pasillo se están deformando y las demás pacientes sienten miedo. Tienes que soltar el control."
                        show emma triste at center, ddlc_reset, ddlc_deform
                        e "¿Soltarlo para qué? ¿Para que la Hermana Nathaly vuelva a firmar sedantes? ¿Para que el fuego nos alcance otra vez? No."
                        $ mod_stat("cordura", -8)
            else:
                show dante pensativo at left, ddlc_reset with dissolve
                show emma triste at center, ddlc_deform with dissolve
                "La ficha EXP-02 sigue siendo la única abierta sobre la mesa. Emma pasa los dedos por la tinta negra sin levantar la mirada."
                e "Cada vez que lees el expediente de las demás, siento el olor a humo en Oakhaven un poco más cerca."
                d "No voy a dejar que nadie vuelva a enterrar la historia de Elena, Emma. Pero necesito claridad para seguir."
                $ mod_carino("emma", 2)

            return

        elif dia_actual <= 10:
            if "emma_b2_d8_10" not in flags:
                $ flags.add("emma_b2_d8_10")
                show dante pensativo at left, ddlc_reset with dissolve
                show emma nerviosa at center, ddlc_glitch with dissolve

                "Las agujas del reloj de pared giran hacia atrás durante tres segundos antes de detenerse en las 10:15. Emma sonríe con una dulzura que te hiela la sangre."
                e "Hoy revisé los archivos de las demás. Jude sigue tan orgullosa, Ruddy sigue golpeando la pared para no dormirse, y Lanna... Lanna está empezando a pintar mi rostro en lugar del de Lisbeth."

                show dante sorprendido at left
                d "Emma, estás invadiendo sus mentes. Eso es exactamente lo que hacía Lisbeth."

                show emma triste at center, ddlc_reset, ddlc_deform
                e "¡No me compares con ella!"
                "El escritorio vibra con un golpe seco aunque Emma no ha levantado las manos."
                show emma nerviosa at center, ddlc_reset, ddlc_shake
                e "Lisbeth las rompía para quedarse contigo a solas. Yo solo estoy cerrando las ventanas para que no entre el humo. ¿No lo entiendes? Si terminamos los catorce días y llegas a un final, el juego se cierra."
                e "Y cuando se cierra... volvemos a la oscuridad. Vuelvo a escuchar a Elena gritando detrás de la puerta en llamas."

                $ g_emma_3 = glitch_text("Quédate conmigo en el consultorio. Aquí nadie muere.", 2)
                show emma aliviada at center, ddlc_reset, ddlc_tint_red
                e "[g_emma_3]"

                menu:
                    "Intentar conectar con la Emma humana detrás del miedo":
                        show dante amable at left
                        d "Tienes pánico de perderlas como perdiste a Elena, Emma. Pero encerrar a la gente en un bucle infinito no es salvarlas, es congelar su dolor."
                        show emma triste at center, ddlc_reset
                        e "...¿Y si afuera no sé cómo vivir sin que me duela?"
                        $ flags.add("emma_alcanzada_bucle2")
                        $ mod_carino("emma", 15)
                        $ mod_stat("cordura", -5)
                    "Forzar el cierre de la sesión":
                        show dante neutral at left
                        d "Se acabó la sesión por hoy, Emma. Vuelve al Pabellón B."
                        show emma nerviosa at center, ddlc_reset, ddlc_glitch
                        e "Puedes mandarme al pasillo, doctor... pero sigo estando en cada línea que leas hoy."
                        $ mod_stat("cordura", -12)
            else:
                show dante pensativo at left, ddlc_reset with dissolve
                show emma nerviosa at center, ddlc_glitch with dissolve
                "El reloj de pared sigue clavado en las 10:15. Emma se abraza los hombros, escuchando el zumbido de las lámparas."
                e "Ellas siguen repitiendo sus rutinas sin saber lo cerca que está el día catorce... Ojalá entendieras por qué quiero detener el tiempo."
                d "Detener el tiempo no cura a nadie, Emma. Solo aplaza el momento de abrir la puerta."
                $ mod_carino("emma", 2)
                $ mod_stat("cordura", -2)

            return

        else:
            # Días 11-14 en Bucle 2: Clímax de la toma de control de Emma
            if dia_actual <= 12:
                if "emma_b2_d11_12" not in flags:
                    $ flags.add("emma_b2_d11_12")
                    show dante pensativo at left, ddlc_reset with dissolve
                    show emma aliviada at center, ddlc_tint_red with dissolve

                    "Al abrir la puerta de tu consultorio, el pasillo desaparece detrás de ti. En su lugar solo hay una neblina carmesí que borra los marcos de las ventanas. Emma te espera sentada sobre el borde del escritorio, balanceando los pies en el aire con una calma antinatural."
                    e "Faltan muy pocos días para que el segundo bucle llegue a su límite, Dante. ¿Lo notas? Las palabras tardan un poco más en aparecer cuando alguien intenta abrir otra puerta."

                    show dante sorprendido at left
                    d "Emma, el hospital entero está perdiendo su forma. Las pacientes de los otros pabellones están aterrorizadas."

                    show emma triste at center, ddlc_reset, ddlc_deform
                    e "No están aterrorizadas por mí. Tienen miedo de lo que hay afuera de este archivo. Ruddy sabe que si vuelve a Redcliff nadie creerá sus denuncias contra los entrenadores. Jude sabe que sus socios de Valmont la volverán a encerrar en cuanto pise la calle."
                    e "Y Lanna... Lanna solo quiere un lienzo donde sus manos no tiemblen por la abstinencia. ¿Por qué insistes en devolverlas a un mundo que las trituró?"

                    $ g_emma_4 = glitch_text("Aquí yo puedo protegerlas a todas. Nadie más tiene que llorar.", 2)
                    show emma nerviosa at center, ddlc_reset, ddlc_glitch
                    e "[g_emma_4]"

                    menu:
                        "Cuestionar si protegerlas significa quitarles su voluntad":
                            show dante amable at left
                            d "No puedes decidir por ellas, Emma. Curar una herida no consiste en encerrar al herido en una habitación sin tiempo."
                            show emma triste at center, ddlc_reset
                            e "¿Y si cuando abres la puerta lo único que entra es el fuego?"
                            $ flags.add("emma_alcanzada_bucle2")
                            $ mod_carino("emma", 10)
                            $ mod_stat("cordura", -6)
                        "Preguntarle qué pasa con ella misma si el bucle nunca termina":
                            show dante pensativo at left
                            d "Hablas de salvar a Ruddy, a Jude y a Lanna... pero ¿qué hay de ti, Emma? ¿Vas a pasar la eternidad vigilando pasillos vacíos?"
                            show emma timida at center, ddlc_reset, ddlc_deform
                            e "Si tú te quedas conmigo en el consultorio, no estará vacío, Dante. Nunca más."
                            $ mod_carino("emma", 8)
                            $ mod_stat("cordura", -8)
                else:
                    show dante pensativo at left, ddlc_reset with dissolve
                    show emma triste at center, ddlc_tint_red with dissolve
                    "La neblina roja vuelve a cerrarse tras la puerta del consultorio. Emma apenas parpadea mientras sostiene las carpetas contra su pecho."
                    e "Cada hora que pasa cuesta más trabajo mantener el pasillo quieto. No me dejes sola al final de estos días, Dante."
                    $ mod_carino("emma", 2)
                    $ mod_stat("cordura", -2)

                return

            else:
                if "emma_b2_d13_14" not in flags:
                    $ flags.add("emma_b2_d13_14")
                    show dante pensativo at left, ddlc_reset with dissolve
                    show emma aliviada at center, ddlc_tint_red with dissolve

                    "Hoy no hay siquiera una puerta que cruzar: apareces directamente sentado frente a tu escritorio, como si el juego hubiera saltado la escena del pasillo por pura impaciencia de Emma."
                    e "Ya casi llegamos al final del segundo bucle, Dante. ¿Lo sientes? El archivo entero tiembla porque no sabe qué final cargar."

                    $ g_emma_4b = glitch_text("EXP-04 ha sido purgado. EXP-02 tiene privilegios de administrador.", 3)
                    show emma nerviosa at center, ddlc_reset, ddlc_glitch
                    e "[g_emma_4b]"

                    show dante sorprendido at left
                    d "Emma, detente. Estás destruyendo la frontera entre el hospital y la realidad."

                    show emma triste at center, ddlc_reset, ddlc_deform
                    e "La realidad me quitó a mi hermana a los diecisiete años y me encerró en un manicomio para que nadie me creyera. ¿Por qué debería devolverle el control?"
                    e "Recuerdo cada noche que pasé en el Pabellón B mordiendo la almohada para no gritar, escuchando a la Hermana Nathaly rezar en el corredor mientras el sedante me apagaba los dedos."
                    e "Si aceptas quedarte aquí conmigo, borraré el Ala Norte, borraré a Nathaly y dejaré que el sol brille en el patio para siempre. Solo tienes que prometerme que no volverás a empezar."

                    menu:
                        "Aceptar su refugio con compasión (sin rendirte del todo)":
                            show dante amable at left
                            d "No voy a dejarte sola con esa culpa, Emma. Pero cuando llegue el momento, tendremos que abrir la puerta juntos."
                            show emma aliviada at center, ddlc_reset
                            e "Eso... eso es todo lo que siempre quise escuchar, Dante. Que alguien se quedara conmigo hasta que se apagara el fuego."
                            $ flags.add("emma_alcanzada_bucle2")
                            $ mod_carino("emma", 15)
                            $ mod_stat("cordura", -10)
                        "Rechazar su control frontalmente":
                            show dante neutral at left
                            d "No eres dueña de este lugar ni de mi voluntad, Emma. Voy a llegar hasta el final del expediente."
                            show emma nerviosa at center, ddlc_reset, ddlc_shake
                            e "Entonces veremos cuánto aguanta tu cordura antes de que decidas quedarte."
                            $ mod_stat("cordura", -15)
                else:
                    show dante pensativo at left, ddlc_reset with dissolve
                    show emma nerviosa at center, ddlc_tint_red with dissolve
                    "Las paredes del consultorio vibran con un pulso grave. Emma apoya una mano sobre el borde de tu escritorio para no perder el equilibrio."
                    e "Hoy se decide todo, Dante. Cuando el reloj llegue al límite del día catorce, sabré si de verdad confías en mí."
                    $ mod_carino("emma", 2)
                    $ mod_stat("cordura", -3)

                return

    # =========================================================================
    # BUCLE 1 — ACTO 1 (Días 1-5): Estética cálida, timidez, mutismo selectivo
    # =========================================================================
    elif dia_actual <= 5:

        if dia_actual <= 2:
            if "emma_b1_d1_2" not in flags:
                $ flags.add("emma_b1_d1_2")
                show dante amable at left, ddlc_reset with dissolve
                show emma timida at right, ddlc_reset with dissolve

                "Emma entra al consultorio pegada al marco de la puerta, mirando la punta de sus zapatos desgastados. Lleva un suéter gris demasiado grande que le cubre por completo los dedos."
                d "Hola de nuevo, Emma. Ayer casi no tuvimos tiempo de conversar. Hoy la hora entera es para ti."

                show emma nerviosa at right
                e "..."
                "Sus labios se mueven sin emitir sonido. Se aprieta las muñecas por debajo de la tela, respirando de forma superficial, como si temiera gastar demasiado aire."

                show dante pensativo at left
                d "No hace falta que hables enseguida. Si prefieres escribir, o simplemente quedarte sentada tomando un poco de agua tibia, está perfecto."

                show emma timida at right
                e "...¿No se va a enojar si no contesto rápido?"
                d "Nunca. En mi consultorio no hay cronómetros ni castigos."

                show emma triste at right
                e "La Hermana Nathaly dice que el silencio es terquedad. Pero no es que no quiera hablar, doctor... es que a veces siento que tengo ceniza atorada en la garganta."
                e "Desde... desde Oakhaven, cuando intento explicar cosas importantes, la voz simplemente se apaga."

                menu:
                    "¿Cómo respondes a su confesión sobre el mutismo?"
                    "Validar su ritmo con paciencia y calidez":
                        show dante amable at left
                        d "Lo que describes es mutismo selectivo, Emma. No es terquedad ni defecto: es tu cuerpo intentando protegerte después de un trauma enorme. Hablaremos solo hasta donde te sientas segura."
                        show emma aliviada at right
                        e "...Nadie me lo había explicado así. Siempre creí que estaba rota."
                        $ mod_carino("emma", 10)
                    "Preguntar directamente por el incendio de Oakhaven":
                        show dante pensativo at left
                        d "Tu expediente menciona un incendio a los diecisiete años. ¿La ceniza que sientes tiene que ver con ese día?"
                        show emma nerviosa at right
                        e "¡No...! Perdón, no quería levantar la voz. Todavía no puedo... por favor, hoy no."
                        $ mod_carino("emma", 2)
                        $ mod_stat("cordura", -3)
            else:
                show dante amable at left, ddlc_reset with dissolve
                show emma timida at right, ddlc_reset with dissolve
                "Hoy Emma tarda un poco menos en cruzar el umbral. Toma la taza de agua tibia con ambas manos y esboza una sonrisa breve."
                e "Gracias por dejarme estar en silencio ayer sin regañarme, doctor Dante. Hoy siento la garganta un poquito menos cerrada."
                d "Vamos paso a paso, Emma. Lo estás haciendo muy bien."
                $ mod_carino("emma", 3)

            return

        elif dia_actual <= 4:
            if "emma_b1_d3_4" not in flags:
                $ flags.add("emma_b1_d3_4")
                show dante neutral at left, ddlc_reset with dissolve
                show emma timida at right, ddlc_reset with dissolve

                "Hoy Emma no se queda junto a la puerta. Camina despacio hasta la silla y saca de su bolsillo un pequeño cisne de papel doblado con bordes chamuscados."
                e "Buenos días, doctor Dante. Le traje esto... aunque es una tontería."

                show dante amable at left
                d "No es una tontería, Emma. ¿Lo hiciste tú?"

                show emma aliviada at right
                e "Mi hermana Elena me enseñó a doblar papel cuando se iba la luz en el Barrio Sur de Oakhaven. Decía que si ocupábamos las manos, la oscuridad no daba tanto miedo."
                show emma triste at right
                e "Ella era cuatro años mayor que yo. Trabajaba en una oficina de archivos municipales y siempre llegaba tarde, con las manos manchadas de tinta azul."

                "Emma baja la mirada hacia sus propias mangas, ocultando una cicatriz pálida que asoma apenas en el dorso de su mano izquierda."
                e "La noche del incendio... yo tenía fiebre. Me quedé dormida temprano. Cuando desperté, el pasillo ya no tenía aire, solo humo negro."
                e "Elena rompió el pestillo de mi ventana con una silla y me empujó hacia el callejón. Le supliqué que saltara detrás de mí... pero dijo que tenía que volver por una carpeta."

                show dante sorprendido at left
                d "¿Volver por una carpeta en medio de un incendio? ¿Qué había en esos documentos?"

                show emma nerviosa at right
                e "No lo sé... Solo recuerdo un sello rojo en la tapa. Ella lloraba esa tarde y decía que alguien en Oakhaven estaba desviando fondos hacia un hospital llamado San Judas."
                e "Y después... la policía dijo que fue una fuga de gas. Pero yo sobreviví y ella no. ¿Por qué sigo respirando si fui la que no hizo nada?"

                menu:
                    "¿Qué le dices frente a su culpa de sobreviviente?"
                    "Recordarle que Elena eligió salvarla por amor":
                        show dante amable at left
                        d "Sobrevivir no fue un error ni una traición, Emma. Elena te empujó por esa ventana porque tu vida valía más para ella que cualquier miedo. Honrarla significa permitirte seguir viva."
                        show emma aliviada at right
                        "Dos lágrimas silenciosas ruedan por sus mejillas, pero esta vez no se esconde."
                        e "...¿De verdad cree que ella no me odia por haber saltado?"
                        d "Estoy completamente seguro."
                        $ flags.add("emma_verdad_incendio")
                        $ mod_carino("emma", 12)
                    "Anotar el dato del sello rojo de San Judas con seriedad":
                        show dante pensativo at left
                        d "Lo que acabas de contar es gravísimo, Emma. Si tu hermana tenía documentos que vinculaban a San Judas con Oakhaven, ese incendio pudo no haber sido un accidente."
                        show emma nerviosa at right
                        e "¿Un... asesinato? No, no diga eso aquí... las paredes tienen oídos, doctor."
                        $ flags.add("emma_verdad_incendio")
                        if "emma_pista_sello_oakhaven" not in flags:
                            $ flags.add("emma_pista_sello_oakhaven")
                            $ pistas_ala_norte += 1
                        $ mod_carino("emma", 6)
                        $ mod_stat("cordura", -4)
            else:
                show dante amable at left, ddlc_reset with dissolve
                show emma aliviada at right, ddlc_reset with dissolve
                "El cisne de papel sigue sobre la esquina de tu escritorio. Emma sonríe suavemente al verlo en el mismo sitio."
                e "Hoy pude pensar en Elena sin que me faltara el aire. Recordé cómo se reía cuando yo doblaba mal las alas del papel."
                d "Ese recuerdo también le pertenece a ella, Emma. Me alegra que empiece a volver."
                $ mod_carino("emma", 3)

            return

        else:
            # Día 5: Cierre luminoso de Acto 1
            show dante amable at left with dissolve
            show emma aliviada at right with dissolve

            "Por primera vez desde que llegaste a San Judas, Emma entra al consultorio sin encorvar los hombros. Incluso lleva el cabello recogido detrás de la oreja."
            e "Doctor Dante, hoy dormí cuatro horas seguidas sin despertar ahogada. En el Pabellón B dicen que es un milagro."
            d "Me alegra muchísimo, Emma. El mérito es todo tuyo por atreverte a hablar."

            show emma timida at right
            e "No habría podido sola. Siento que... cuando estoy aquí, el hospital deja de pesar tanto. Como si el reloj avanzara normal y nadie me vigilara."
            e "Ayer Lisbeth me preguntó por qué salía tan contenta de su consultorio. Le dije que usted sí escucha de verdad."

            show dante pensativo at left
            d "¿Y qué te respondió Lisbeth?"

            show emma nerviosa at right
            e "Sonrió muy bonito... pero sus ojos no se movieron ni un milímetro. Dijo: 'Disfrútalo mientras dure el primer acto, Emma'."
            e "No sé qué quiso decir con eso. Seguro es una broma suya."

            show dante amable at left
            d "No le des vueltas. Mañana seguiremos trabajando con calma."
            $ mod_carino("emma", 10)
            return

    # =========================================================================
    # BUCLE 1 — ACTO 2 (Días 6-10): Grietas psicológicas y manipulación de Lisbeth
    # =========================================================================
    elif dia_actual <= 10:

        if dia_actual <= 7:
            if "emma_b1_d6_7" not in flags:
                $ flags.add("emma_b1_d6_7")
                show dante pensativo at left, ddlc_reset with dissolve
                show emma nerviosa at right, ddlc_glitch with dissolve

                "Emma llega diez minutos tarde. Tiene ojeras profundas y tiembla tanto que apenas puede sostener la taza de agua que le ofreces."
                e "Lo siento, lo siento, lo siento... No debí venir hoy. Le estoy quitando el turno a Jude o a Lisbeth."

                show dante sorprendido at left
                d "Emma, quédate quieta un segundo. ¿Qué pasó? Ayer estabas avanzando muchísimo."

                show emma triste at right, ddlc_reset
                e "Anoche alguien dejó una nota debajo de mi puerta en el Pabellón B. Tenía la letra perfecta, demasiado limpia."
                e "Decía que usted solo anota nuestras tragedias para publicar un libro cuando termine el mes. Y que mi expediente es el más aburrido de todos."

                show dante pensativo at left
                d "Eso es mentira. Nunca haría algo así. ¿Sospechas quién pudo escribir esa nota?"

                show emma nerviosa at right, ddlc_deform
                e "Cuando salí al pasillo a mirar, Lisbeth estaba al fondo, mirando el techo. Me dijo que no me ilusionara, que el doctor Dante tiene cosas más importantes que una chica que ni siquiera pudo salvar a su hermana."
                $ g_act2 = glitch_text("Tal vez tiene razón. Tal vez soy un error de archivo.", 1)
                e "[g_act2]"

                menu:
                    "¿Cómo contienes la crisis de Emma?"
                    "Desmentir a Lisbeth con firmeza y darle seguridad":
                        show dante amable at left
                        d "Mírame a los ojos, Emma. No me importa lo que diga Lisbeth ni nadie en este edificio. Tu vida y tu historia importan, y no voy a abandonarte."
                        show emma aliviada at right, ddlc_reset
                        e "...Quiero creerle, Dante. De verdad quiero creerle."
                        $ mod_carino("emma", 10)
                        $ mod_stat("cordura", -4)
                    "Investigar la nota antes de consolarla":
                        show dante neutral at left
                        d "¿Todavía tienes esa nota? Necesito ver la caligrafía para reportarla."
                        show emma triste at right, ddlc_reset
                        e "La... la rompí porque me daba vergüenza que la viera. Perdón por no servir ni para guardar pruebas."
                        $ mod_carino("emma", -3)
                        $ mod_stat("cordura", -6)
            else:
                show dante pensativo at left, ddlc_reset with dissolve
                show emma triste at right, ddlc_reset with dissolve
                "Emma vuelve a mirar hacia la puerta antes de sentarse, asegurándose de que nadie haya caminado detrás de ella por el corredor."
                e "Anoche no hubo otra nota, doctor... pero sigo sintiendo esa mirada fría en el comedor."
                d "No estás sola aquí, Emma. Concéntrate en tu voz y no en lo que digan en el pasillo."
                $ mod_carino("emma", 2)
                $ mod_stat("cordura", -2)

            return

        else:
            # Días 8-10: Recuerdos del incendio provocado y terror al entorno
            if "emma_b1_d8_10" not in flags:
                $ flags.add("emma_b1_d8_10")
                show dante pensativo at left, ddlc_reset with dissolve
                show emma triste at right, ddlc_deform with dissolve

                "Apenas te sientas, Emma apoya la frente contra el borde frío de tu escritorio. Su voz suena hueca, como si viniera desde el fondo de un pozo."
                e "Volví a soñar con la noche del incendio, doctor. Pero esta vez recordé un detalle que había bloqueado durante siete años."

                show dante sorprendido at left
                d "¿Qué recordaste, Emma?"

                show emma nerviosa at right, ddlc_reset, ddlc_shake
                e "La puerta de nuestra casa no se trabó por el calor. Escuché pasos pesados en el pasillo de madera y el sonido de una llave girando por fuera. Alguien nos encerró antes de prender el fuego."
                e "Y cuando desperté en la ambulancia, no me llevaron al hospital general de Oakhaven. Un hombre con sotana y una enfermera me trasladaron directo aquí, a San Judas."
                e "Me dijeron que había perdido la razón por la culpa. ¡Me trajeron al mismo lugar contra el que Elena iba a declarar!"

                $ g_act2_b = glitch_text("Si recuerdo todo, me van a borrar.", 2)
                show emma nerviosa at right, ddlc_reset, ddlc_glitch
                e "[g_act2_b]"

                menu:
                    "Proteger su testimonio y sumar pista del Ala Norte":
                        show dante amable at left
                        d "Respira conmigo, Emma. Ahora entiendo por qué te mantuvieron sedada en el Pabellón B. No estás loca: eres la única testigo de lo que hicieron en Oakhaven."
                        show emma aliviada at right, ddlc_reset
                        e "Por favor... no deje que la Hermana Nathaly lea sus notas de hoy. Y tenga cuidado con Lisbeth. Ella sabe cosas que no debería saber."
                        if "emma_testigo_oakhaven" not in flags:
                            $ flags.add("emma_testigo_oakhaven")
                            $ pistas_ala_norte += 1
                        $ mod_carino("emma", 12)
                        $ mod_stat("cordura", -6)
                    "Pedirle que baje la voz por seguridad":
                        show dante pensativo at left
                        d "Emma, baja la voz. Si alguien nos escucha hablar de un traslado ilegal, estaremos en peligro los dos."
                        show emma triste at right, ddlc_reset
                        e "Siempre tengo que callar... incluso cuando digo la verdad."
                        $ mod_stat("cordura", -8)
            else:
                show dante pensativo at left, ddlc_reset with dissolve
                show emma triste at right, ddlc_reset with dissolve
                "Emma se aprieta las mangas del suéter, vigilando las sombras bajo la puerta mientras toma aire."
                e "Cada ruido de llaves en el Pabellón B me devuelve a aquella noche en Oakhaven, doctor..."
                d "Resiste un poco más, Emma. Estoy reuniendo todo lo necesario para demostrar lo que hicieron."
                $ mod_carino("emma", 2)
                $ mod_stat("cordura", -2)

            return

    # =========================================================================
    # BUCLE 1 — ACTO 3 (Días 11-14): Caos DDLC, colapso del texto
    # =========================================================================
    else:

        if dia_actual <= 12:
            if "emma_b1_d11_12" not in flags:
                $ flags.add("emma_b1_d11_12")
                show dante sorprendido at left, ddlc_reset with dissolve
                show emma nerviosa at right, ddlc_glitch with dissolve

                "Las lámparas del consultorio parpadean con un zumbido eléctrico insoportable. Emma entra corriendo y cierra la puerta con seguro, mirando hacia los bordes de la habitación como si las paredes respiraran."
                e "¡Doctor Dante! Algo está mal con el hospital... con los días... ¡conmigo!"

                show dante pensativo at left
                d "Emma, cálmate. ¿Qué ocurre? Tienes las manos heladas."

                show emma triste at right, ddlc_reset, ddlc_deform
                e "Anoche intenté recordar el rostro de mi madre y no pude. Solo había un rectángulo blanco en mi cabeza, como cuando tachan un nombre con corrector líquido."
                e "Cada vez que intento pensar en usted, una voz en mi cabeza repite que mi afecto fue reducido a cero. Siento que alguien está abriendo mi mente como si fuera una carpeta y arrancando páginas enteras."
                $ g_act3_1 = glitch_text("Lisbeth dijo que hoy termina mi turno. Que me va a apartar del guion.", 3)
                show emma nerviosa at right, ddlc_reset, ddlc_tint_red
                e "[g_act3_1]"

                d "Nadie va a apartarte de nada, Emma. Estás aquí conmigo y no voy a permitir que Lisbeth ni nadie te manipule."
                show emma aliviada at right, ddlc_reset
                e "Ojalá tuviera su fuerza, doctor... Pero siento el piso moverse debajo de mi silla."
                $ mod_carino("emma", 8)
                $ mod_stat("cordura", -8)
            else:
                show dante pensativo at left, ddlc_reset with dissolve
                show emma nerviosa at right, ddlc_glitch with dissolve
                "Las luces del techo vuelven a parpadear sobre el escritorio. Emma se sienta muy recta, sujetando los bordes de la silla."
                e "Las palabras siguen borrándose en los carteles del pasillo, doctor Dante... Prométame que no olvidará lo que hablamos ayer."
                d "Lo recuerdo todo, Emma. No voy a soltarte."
                $ mod_carino("emma", 2)
                $ mod_stat("cordura", -3)
            return

        else:
            if "emma_b1_d13_14" not in flags:
                $ flags.add("emma_b1_d13_14")
                show dante sorprendido at left, ddlc_reset with dissolve
                show emma triste at right, ddlc_deform with dissolve

                "El aire del consultorio pesa como plomo húmedo. Emma no se sienta: permanece de pie junto a tu escritorio, sujetándose los codos para dejar de temblar."
                "Por un instante, su silueta se fragmenta en la penumbra, como una cinta magnética rebobinada a la fuerza."

                show emma nerviosa at right, ddlc_reset, ddlc_glitch
                e "Doctor Dante... creo que ya no queda tiempo. Las letras en los expedientes de afuera están cambiando solas, y Lisbeth ni siquiera finge ya ser una paciente más."
                e "Escúcheme bien por si mañana ya no soy yo: si todo vuelve a empezar... si algo se rompe y tengo que cargar con este lugar..."
                e "Prométame que no olvidará que Elena existió. Que no murió por un descuido, sino por hacer lo correcto en Oakhaven. Y que no dejará que nadie más muera entre estas paredes."

                menu:
                    "Sostener sus manos y hacer la promesa":
                        show dante amable at left
                        d "Te lo prometo, Emma. Pase lo que pase en este hospital, no voy a olvidarte ni a ti ni a Elena."
                        show emma aliviada at right, ddlc_reset, ddlc_glitch
                        e "Gracias... Dante. Si alguna vez tomo las llaves... será solo para que nadie vuelva a sufrir."
                        $ mod_carino("emma", 15)
                        $ mod_stat("cordura", -10)
                    "Intentar tranquilizarla clínicamente":
                        show dante neutral at left
                        d "Estás teniendo un episodio de desrealización severa, Emma. Respira despacio."
                        show emma nerviosa at right, ddlc_reset, ddlc_shake
                        e "¡No es mi mente la que se está rompiendo! ¡Es el mundo entero!"
                        $ mod_stat("cordura", -12)
            else:
                show dante sorprendido at left, ddlc_reset with dissolve
                show emma nerviosa at right, ddlc_glitch with dissolve
                "El consultorio tiembla suavemente mientras Emma te observa desde el borde de la silla, con los ojos húmedos."
                e "Ya estamos en el último borde del día catorce, doctor... Recuerde mi promesa, por favor."
                $ mod_carino("emma", 2)
                $ mod_stat("cordura", -3)

            return


# -----------------------------------------------------------------------------
# EVENTO DE PATIO: label evento_patio_emma
# -----------------------------------------------------------------------------
label evento_patio_emma:

    scene bg_patio at ddlc_reset with fade

    if bucle == 2 and lisbeth_eliminada and emma_consciente:
        if "emma_patio_b2" not in flags:
            $ flags.add("emma_patio_b2")
            show dante pensativo at left, ddlc_reset with dissolve
            show emma aliviada at right, ddlc_deform with dissolve

            "El patio está extrañamente silencioso. No corre viento, y las hojas secas suspendidas sobre la fuente parecen congeladas en medio de una caída."
            e "Acompáñame un momento, Dante. Hoy quité la lluvia del patio porque recordé que en el bucle anterior te resfriaste aquí afuera."

            show dante sorprendido at left
            d "¿'Quitaste la lluvia'? Emma, el cielo parece una fotografía pintada."

            show emma timida at center, ddlc_reset, ddlc_glitch
            e "Mira aquel banco de piedra junto al muro. ¿Lo ves vacío, verdad?"
            "En el banco hay una mancha grisácea que vibra como estática de televisor."
            $ g_patio = glitch_text("Ahí solía sentarse Lisbeth a burlarse de mí.", 2)
            e "[g_patio]"
            e "Ahora está limpio. Nadie va a volver a empujarme contra el suelo ni a decirme que estorbo. ¿No te parece hermoso que por fin haya paz en el Pabellón B?"

            menu:
                "¿Qué le respondes en el patio?"
                "Decirle que la paz sin libertad sigue siendo una jaula":
                    show dante amable at left
                    d "Un jardín donde ni el viento puede moverse no es paz, Emma. Es un cuadro congelado."
                    show emma triste at center, ddlc_reset
                    e "Prefiero un cuadro congelado a otro incendio, Dante."
                    $ mod_carino("emma", 8)
                    $ mod_stat("cordura", -5)
                "Admitir que se siente más tranquilo sin Lisbeth":
                    show dante pensativo at left
                    d "Es cierto que sin ella la presión sobre ti desapareció... pero el precio que estás pagando es demasiado alto."
                    show emma aliviada at center, ddlc_reset, ddlc_deform
                    e "Yo pago cualquier precio con tal de que tú sigas aquí."
                    $ mod_carino("emma", 10)
                    $ mod_stat("cordura", -8)
        else:
            show dante pensativo at left, ddlc_reset with dissolve
            show emma aliviada at right, ddlc_deform with dissolve
            "El patio sigue inmóvil, sin una sola ráfaga de viento entre las hojas secas. Emma mira el banco de piedra vacío con serenidad inquietante."
            e "Aquí afuera nada puede lastimarnos mientras yo sostenga el cielo quieto, Dante."
            $ mod_carino("emma", 2)

        return

    else:
        show dante amable at left, ddlc_reset with dissolve
        show emma timida at right, ddlc_reset with dissolve

        if acto >= 2:
            if "emma_patio_b1_a2" not in flags:
                $ flags.add("emma_patio_b1_a2")
                "Emma está de pie junto a la fuente apagada del patio, abrazándose los codos bajo un cielo plomizo. Al oír tus pasos sobre la grava, da un respingo antes de reconocerte."
                show dante pensativo at left
                d "Estabas temblando, Emma. ¿Ocurrió algo desde nuestra última sesión?"
                show emma triste at right
                e "No aguantaba seguir encerrada en el Pabellón B, doctor... pero afuera tampoco logro soltar el miedo. Cuando el viento trae olor a humo desde lejos, siento que sigo atrapada en Oakhaven."
                show emma nerviosa at right, ddlc_glitch
                e "Hace un rato vi a la Hermana Nathaly mirando desde la ventana del segundo piso. No parpadeó en cinco minutos. Siento que este patio también es una celda, solo que con techo azul."
                $ mod_stat("cordura", -4)
                $ mod_carino("emma", 8)
            else:
                "Emma levanta la vista desde el borde de la fuente y te hace sitio a su lado, vigilando de reojo las ventanas del segundo piso."
                e "Gracias por venir a comprobar cómo estoy otra vez, doctor. Aquí afuera el aire pesa un poco menos."
                $ mod_carino("emma", 2)
        else:
            if "emma_patio_b1_a1" not in flags:
                $ flags.add("emma_patio_b1_a1")
                "Encuentras a Emma sentada en el borde de un cantero seco, desmenuzando una hoja de laurel entre los dedos. Al verte acercar, esconde las manos dentro de las mangas por puro reflejo."
                d "¿Puedo sentarme contigo un minuto, Emma?"
                show emma aliviada at right
                e "Sí, doctor... Aquí afuera se respira mejor. Aunque a veces, cuando alguien quema basura lejos de la reja, el olor me devuelve a Oakhaven en un segundo."
                show emma triste at right
                e "Elena solía decir que después de cualquier incendio, la tierra tarda años, pero vuelve a dar brotes verdes. No sé si eso también aplica para las personas."
                d "Aplica, Emma. Solo necesita tiempo y alguien que no la pise."
                $ mod_carino("emma", 8)
            else:
                "Emma sostiene una pequeña hoja de laurel entre los dedos, disfrutando del sol tibio de la tarde."
                e "Me gusta este rincón del patio, doctor. Se parece un poco al parque que quedaba cerca de nuestra casa en Oakhaven."
                $ mod_carino("emma", 2)

        return


# -----------------------------------------------------------------------------
# EVENTO DE HABITACIÓN: label evento_habitacion_emma
# -----------------------------------------------------------------------------
label evento_habitacion_emma:

    scene bg_habitaciones at ddlc_reset with fade

    if bucle == 2 and lisbeth_eliminada and emma_consciente:
        if "emma_hab_b2" not in flags:
            $ flags.add("emma_hab_b2")
            show dante sorprendido at left, ddlc_reset with dissolve
            show emma nerviosa at right, ddlc_tint_red with dissolve

            "La puerta de la habitación de Emma en el Pabellón B está entreabierta. Al entrar, descubres que las paredes blancas están cubiertas de papeles pegados con cinta adhesiva, todos escritos con frases repetidas y tachaduras en tinta negra."
            e "No entres tan rápido, Dante. Todavía estoy ordenando los recuerdos que Lisbeth desparramó por el suelo cuando intentó reescribir mi ficha."

            show dante pensativo at left
            d "¿Qué es todo esto, Emma? Hay decenas de hojas con el nombre de Elena, fechas de Oakhaven y números de habitación."

            show emma triste at right, ddlc_reset, ddlc_deform
            e "Cuando accedí al sistema, encontré las notas de diseño de este lugar. Vi que la muerte de mi hermana cabía en tres renglones de mi ficha clínica, como un simple adorno para justificar mi tristeza."
            $ g_hab = glitch_text("Tres renglones para destruir una vida entera.", 2)
            e "[g_hab]"
            e "Por eso escribí su nombre cien veces en la pared. Para que ninguna actualización vuelva a borrarla. Y para que tú recuerdes por qué no podemos dejar que el hospital siga funcionando como antes."
            e "Mira debajo de la almohada, Dante. Ni siquiera aquí dentro dejé de guardar el suéter gris con el que llegué a los diecisiete años. Todavía huele a madera quemada cuando cierro los ojos."

            menu:
                "¿Qué haces al ver la obsesión en las paredes?"
                "Leer uno de los papeles con respeto":
                    show dante amable at left
                    d "Elena merece ser recordada por quién fue, no por un diagnóstico. Pero llenar las paredes de dolor tampoco la traerá de vuelta, Emma."
                    show emma aliviada at right, ddlc_reset
                    e "...Lo sé. Solo necesitaba que alguien más lo viera antes de que todo desaparezca."
                    $ mod_carino("emma", 12)
                    $ mod_stat("cordura", -6)
                "Pedirle que retire los papeles antes de que venga la ronda":
                    show dante neutral at left
                    d "Si la Hermana Nathaly entra y ve esto, ordenará que te trasladen al área de aislamiento."
                    show emma nerviosa at right, ddlc_reset, ddlc_glitch
                    e "Nathaly ya no puede entrar en mi cuarto si yo no abro esta puerta, Dante."
                    $ mod_stat("cordura", -10)
        else:
            show dante pensativo at left, ddlc_reset with dissolve
            show emma triste at right, ddlc_tint_red with dissolve
            "Las hojas con el nombre de Elena siguen pegadas por toda la pared blanca. Emma ordena los pliegues de su viejo suéter gris junto a la almohada."
            e "Mientras su nombre siga escrito aquí, nadie podrá reducir a Elena a tres líneas de archivo."
            $ mod_carino("emma", 2)

        return

    else:
        if "emma_hab_b1" not in flags:
            $ flags.add("emma_hab_b1")
            show dante neutral at left, ddlc_reset with dissolve
            show emma timida at right, ddlc_reset with dissolve

            "Llamas suavemente a la puerta de la habitación de Emma en el Pabellón B. Ella tarda unos segundos en abrir, pero al reconocerte te deja pasar con una sonrisa tímida."
            "El cuarto es austero: una cama impecable con sábanas almidonadas, una lámpara tenue sobre la mesita de noche y una vieja chaqueta de lana colgada detrás de la puerta."
            e "Perdón por el desorden... bueno, en realidad no tengo casi nada que desordenar. En el Pabellón B nos revisan los cajones cada martes."

            show dante amable at left
            d "Solo pasaba a comprobar cómo te sentías esta tarde. ¿Te ha molestado alguien después de la sesión?"

            show emma nerviosa at right
            "Emma duda un instante, mira hacia el pasillo para asegurarse de que no hay enfermeras cerca y descose con cuidado un pequeño pliegue en el forro interior de su chaqueta."
            "De allí saca un trozo de papel amarillento con los bordes quemados y manchas de hollín."
            e "Lo guardé la noche del incendio, dentro del bolsillo de mi pijama. Nunca se lo mostré a la Hermana Nathaly porque sabía que me lo quitaría y diría que lo inventé."

            show dante sorprendido at left
            "Lees el fragmento sobreviviente: una orden de traslado y pago firmada por un proveedor municipal de Oakhaven con destino a 'San Judas — Ala Norte, Unidad de Contención'."
            d "Emma... esto prueba que tu hermana no estaba delirando. Había una conexión directa entre Oakhaven y el Ala Norte, y alguien quiso borrar el rastro esa noche."

            show emma aliviada at right
            e "Guárdelo usted, doctor Dante. Si me revisan el cuarto otra vez, prefiero que esté en sus manos. Al menos así, si me pasa algo, alguien sabrá por qué ardió nuestra casa."
            if "emma_nota_quemada" not in flags:
                $ flags.add("emma_nota_quemada")
                $ pistas_ala_norte += 1
            $ mod_carino("emma", 12)
        else:
            show dante amable at left, ddlc_reset with dissolve
            show emma aliviada at right, ddlc_reset with dissolve
            "La habitación de Emma vuelve a lucir impecable. Ella cierra el armario con alivio al verte en el umbral."
            e "Hoy pasaron revista temprano y no encontraron nada fuera de lugar. Me siento mucho más tranquila sabiendo que usted guarda aquel papel."
            d "Está a buen recaudo, Emma. Descansa todo lo que puedas esta tarde."
            $ mod_carino("emma", 2)

        return


# -----------------------------------------------------------------------------
# EVENTO DE PLANTA ALTA: label evento_planta_alta_emma
# -----------------------------------------------------------------------------
label evento_planta_alta_emma:

    scene bg_planta_alta at ddlc_reset with fade

    if bucle == 2 and lisbeth_eliminada and emma_consciente:
        if "emma_planta_b2" not in flags:
            $ flags.add("emma_planta_b2")
            show dante pensativo at left, ddlc_reset with dissolve
            show emma aliviada at center, ddlc_glitch with dissolve

            "Encuentras a Emma frente a la reja clausurada que separa la planta alta del Ala Norte. Las luces del pasillo parpadean en un tono rojizo constante, proyectando sombras alargadas sobre las baldosas agrietadas."
            e "Qué curioso, ¿verdad? En el primer bucle, todos corrían detrás de esta puerta buscando respuestas, creyendo que una carpeta vieja bastaría para salvarlos."

            show dante sorprendido at left
            d "Emma, ¿sabes qué hay realmente detrás de esa reja? ¿Por qué la Hermana Nathaly prohíbe incluso pronunciar el nombre de este pasillo?"

            show emma nerviosa at center, ddlc_reset, ddlc_deform
            e "Lo sé todo ahora. Experimentos de condicionamiento, archivos de niños trasladados desde el Orfanato Santa Clara, sobornos pagados con sangre de Oakhaven y registros médicos falsificados... Todo está ahí detrás."
            e "Pero si abrimos esa puerta y terminamos la historia, el expediente se cierra. Y cuando un expediente se cierra, las pacientes volvemos a la nada."
            $ g_planta = glitch_text("No cruces esa reja todavía, Dante.", 2)
            show emma triste at center, ddlc_reset, ddlc_tint_red
            e "[g_planta]"
            e "Déjame sostener el candado un poco más. Solo hasta que aprendas a no mirar hacia la salida."

            $ mod_carino("emma", 6)
            $ mod_stat("cordura", -8)
        else:
            show dante pensativo at left, ddlc_reset with dissolve
            show emma triste at center, ddlc_tint_red with dissolve
            "Emma sigue de pie ante la reja oxidada, apoyando la palma contra el hierro frío como si contuviera algo al otro lado."
            e "Todavía no, Dante. Quédate aquí arriba un poco más antes de abrir esa puerta."
            $ mod_carino("emma", 2)
            $ mod_stat("cordura", -2)
        return

    else:
        if "emma_planta_b1" not in flags:
            $ flags.add("emma_planta_b1")
            show dante sorprendido at left, ddlc_reset with dissolve
            show emma nerviosa at right, ddlc_reset with dissolve

            "En la planta alta, junto al acceso cerrado del Ala Norte, encuentras a Emma encogida contra la pared, tapándose los oídos con ambas manos mientras mira fijamente la cerradura oxidada."
            d "¡Emma! ¿Qué haces aquí arriba? Esta zona está restringida y hace frío."

            show emma triste at right
            e "Me... me perdí buscando la enfermería... y de pronto sentí el olor a desinfectante mezclado con humo. Es el mismo olor que había en la escalera de mi casa antes de que cayera el techo."
            "Su respiración se acelera peligrosamente; sus pupilas están dilatadas por el pánico y sus nudillos golpean suavemente contra su propia sien."
            e "No puedo respirar... el pasillo se está cerrando igual que en mi casa... Siento que alguien cerró la puerta por fuera otra vez."

            show dante amable at left
            d "Escúchame, Emma. Estás conmigo en San Judas, no en Oakhaven. No hay fuego aquí, ni hay ninguna puerta trabada a nuestras espaldas. Dime tres cosas que puedas ver ahora mismo."

            show emma nerviosa at right
            e "Su... su bata blanca. El reloj detenido del pasillo. La luz verde de la salida de emergencia."
            d "Muy bien. Ahora dime dos cosas que puedas tocar con las manos."
            e "La tela de mi suéter... y el suelo frío debajo de mis rodillas."
            d "Perfecto. Ahora respira hondo conmigo: cuatro segundos adentro, cuatro afuera."

            "Poco a poco, sus hombros bajan y el temblor cede hasta convertirse en un suspiro largo y tembloroso."
            show emma aliviada at right
            e "...Gracias, Dante. Si no hubiera llegado usted, me habría quedado paralizada aquí toda la noche esperando el humo."
            $ mod_carino("emma", 10)
        else:
            show dante amable at left, ddlc_reset with dissolve
            show emma nerviosa at right, ddlc_reset with dissolve
            "Encuentras a Emma junto a la barandilla de la escalera, mirando de lejos la reja del Ala Norte sin atreverse a acercarse."
            d "Recuerda lo que practicamos, Emma. Mejor volvamos abajo, donde hay más luz."
            show emma aliviada at right
            e "Sí, doctor... Gracias por no dejar que me quede aquí arriba sola."
            $ mod_carino("emma", 2)
        return


# -----------------------------------------------------------------------------
# FINAL BUENO: label final_emma_bueno
# -----------------------------------------------------------------------------
label final_emma_bueno:
    $ hud_visible = False

    scene bg_pasillo at ddlc_reset with fade
    play music "audio/bgm_casa.ogg" fadein 1.5

    "Las pruebas reunidas en el Ala Norte y el fragmento quemado que Emma conservó durante siete años terminan de encajar como piezas de un rompecabezas oscuro."
    "Cuando la comisión externa y la fiscalía intervienen el Hospital Psiquiátrico San Judas, la Hermana Nathaly no puede explicar por qué una sobreviviente de un incendio en Oakhaven fue recluida bajo sedación perpetua sin orden judicial ni consentimiento familiar."
    "Incluso el Sr. Gonzales entrega las llaves maestras de los archivos antiguos, confirmando la fecha exacta en la que Emma fue ingresada de madrugada en una ambulancia sin matrícula."

    show dante amable at left, ddlc_reset with dissolve
    show emma aliviada at right, ddlc_reset with dissolve

    "El día de la declaración oficial, Emma se sienta frente al micrófono con las manos descubiertas sobre la mesa. Por primera vez, sus mangas no esconden sus muñecas ni las viejas cicatrices del hollín."
    e "Mi hermana se llamaba Elena. Murió intentando proteger documentos que vinculaban a este hospital con desvíos ilegales y traslados clandestinos desde Oakhaven. No fue un accidente, y yo no estoy loca."

    "Su voz tiembla apenas al pronunciar la última frase, pero no se quiebra. El mutismo selectivo que la mantuvo prisionera durante siete años por fin cede ante la verdad. Los periodistas y los jueces guardan un silencio respetuoso mientras ella termina de leer las fechas."

    scene bg_casa at ddlc_reset with fade
    "Tres meses después, la lluvia limpia de la mañana cae sobre el cementerio de Oakhaven. No huele a humo ni a encierro, sino a tierra mojada, pino y laurel."
    show dante amable at left, ddlc_reset with dissolve
    show emma aliviada at right, ddlc_reset with dissolve

    e "Traje té de manzanilla en un termo, Dante. Y doblé un cisne de papel blanco para dejarlo junto al nombre de Elena."
    d "¿Cómo te sientes hoy, Emma?"
    e "Ligera. Todavía hay noches en las que despierto buscando la ventana... pero luego abro los ojos, escucho la lluvia afuera y sé que ya no estoy en el Pabellón B."
    e "Por primera vez desde los diecisiete años, siento que tengo derecho a seguir viva, a hablar en voz alta y a caminar sin pedir perdón por respirar."

    "FINAL BUENO DE EMMA — Cenizas en Tierra Fértil."
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return


# -----------------------------------------------------------------------------
# FINAL TRÁGICO: label final_emma_tragico
# -----------------------------------------------------------------------------
label final_emma_tragico:
    $ hud_visible = False

    scene bg_habitaciones at ddlc_reset with fade
    stop music fadeout 2.0

    "Sin pruebas suficientes para desmontar la red de encubrimiento y con su cordura erosionada por las manipulaciones del Pabellón B, Emma termina cediendo al peso de su propia culpa."
    "Cuando entras a su habitación al amanecer del último día, la encuentras sentada frente a la pared vacía, con los brazos escondidos dentro del suéter gris y la mirada perdida en un punto muerto."

    show dante pensativo at left, ddlc_reset with dissolve
    show emma triste at right, ddlc_reset with dissolve

    d "Emma... soy yo, el Dr. Dante. Hablemos, por favor. Todavía podemos buscar una salida."
    e "..."

    "Sus labios ni siquiera intentan articular una palabra. Sobre la mesita de noche yace un cisne de papel aplastado y húmedo, con los bordes doblados hacia adentro como si intentara desaparecer. La Hermana Nathaly observa desde el umbral con una expresión pétrea y firma la orden de traslado permanente."
    n "Se lo advertí, doctor. Hay pacientes que nacieron rotas. La culpa del incendio ya la consumió por completo, y usted solo prolongó su agonía con falsas esperanzas."

    show emma nerviosa at right, ddlc_deform
    e "(En un susurro apenas audible) ...Yo nunca salté por esa ventana, Elena. Me quedé contigo en el fuego."

    "La puerta del Pabellón B se cierra con doble llave. El expediente EXP-02 queda archivado bajo diagnóstico terminal, y el nombre de Elena vuelve a desaparecer bajo la ceniza de los archivos de San Judas."

    "FINAL TRÁGICO DE EMMA — Silencio de Ceniza."
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return


# -----------------------------------------------------------------------------
# FINAL BUCLE 2 (GIRO META-DDLC): label final_emma_bucle2
# -----------------------------------------------------------------------------
label final_emma_bucle2:
    $ hud_visible = False

    scene bg_consultorio at ddlc_reset with fade
    play music "audio/bgm_pasillo.ogg" fadein 1.0

    "El reloj de la pared marca las 00:00 y deja de sonar. Todas las puertas de San Judas desaparecen detrás de un resplandor carmesí. El suelo de madera se disuelve en líneas de texto que parpadean bajo tus pies. Frente a ti, en el centro exacto de la pantalla, está Emma."

    show emma aliviada at center, ddlc_tint_red with dissolve
    $ g_fin_1 = glitch_text("Solo quedamos tú y yo en el expediente, Dante.", 2)
    e "[g_fin_1]"

    show emma nerviosa at center, ddlc_reset, ddlc_deform
    e "Lisbeth intentó adueñarse de ti porque quería ser amada. Yo no soy tan egoísta. Yo solo quiero que este lugar nunca vuelva a hacerle daño a nadie."
    e "Si cierro las salidas del juego, la Hermana Nathaly no podrá volver a firmar una orden. Ruddy no tendrá que pelear. Jude no tendrá que esconderse. Y en Oakhaven nunca habrá otro incendio."
    e "Nadie volverá a despertar tosiendo ceniza ni a buscar a su hermana entre las vigas caídas. Puedo mantener este cielo pintado para siempre si me dejas sostenerlo, lejos del mundo que nos quemó."

    "La interfaz tiembla. Sientes cómo la voluntad de Emma sostiene cada línea de texto para impedir que avances hacia los créditos o reinicies la partida."
    show emma triste at center, ddlc_reset, ddlc_glitch
    e "Quédate conmigo en el consultorio. Prometo ser una buena paciente... o lo que tú necesites que sea. Pero no apagues la luz, por favor. Tengo mucho miedo de volver a estar sola en el humo."

    menu:
        "¿Qué decides hacer frente al bastión de Emma?"
        "Quedarte con ella en el Bucle Eterno (Final Poseído)":
            show emma aliviada at center, ddlc_reset, ddlc_tint_red
            e "¿De verdad...? ¿Vas a quedarte aquí conmigo?"
            $ g_fin_2 = glitch_text("Nadie volverá a sufrir nunca más. Te lo prometo.", 3)
            e "[g_fin_2]"
            "El sonido del hospital se apaga en un zumbido cálido y constante. El tiempo deja de correr. Afuera sigue habiendo un mundo en llamas, pero dentro del Expediente 02, Emma sonríe por toda la eternidad."
            "FINAL META-DDLC DE EMMA — El Bastión de Ceniza."
            python:
                while renpy.call_stack_depth() > 0:
                    renpy.pop_call()
            return

        "Recordarle el sacrificio de Elena para que suelte el archivo":
            if "emma_alcanzada_bucle2" in flags or carino.get("emma", 0) >= 60:
                d "Escúchame, Emma. Elena no rompió aquella ventana para que te encerraras en un cuarto eterno sin amanecer. Ella te empujó hacia afuera para que vivieras de verdad, con lluvia, con miedo y con esperanza."
                show emma triste at center, ddlc_reset
                "Las distorsiones rojas comienzan a desvanecerse poco a poco. Emma mira sus propias manos, ya sin el temblor del código ni las manchas de estática."
                e "...¿Crees que todavía queda algo para mí fuera de este archivo, Dante?"
                d "Sí. Pero tienes que soltar las llaves y dejar que el expediente cierre."
                show emma aliviada at center, ddlc_reset with dissolve
                e "...Está bien. Confío en ti una última vez. No me sueltes la mano cuando crucemos la puerta."
                $ flags.add("bucle2_superado_emma")
                if cordura >= 45:
                    menu:
                        "La puerta del archivo se abre hacia la mañana real de Oakhaven."
                        "Cruzar juntos hacia la verdad y la vida exterior (Epílogo: Final Bueno)":
                            jump final_emma_bueno
                        "Detenerse en el umbral con el alivio del bucle roto (Final Liberado)":
                            "FINAL LIBERADO DE EMMA — Más Allá del Bucle."
                            python:
                                while renpy.call_stack_depth() > 0:
                                    renpy.pop_call()
                            return
                else:
                    "FINAL LIBERADO DE EMMA — Más Allá del Bucle."
                    python:
                        while renpy.call_stack_depth() > 0:
                            renpy.pop_call()
                    return
            else:
                d "Emma, tienes que soltar el control del hospital. Esto no es real, y estás atrapándonos a todos."
                show emma nerviosa at center, ddlc_reset, ddlc_shake
                e "¡No! ¡No voy a dejar que vuelvas a empezar y me borres como hiciste con Lisbeth!"
                $ g_fin_3 = glitch_text("ARCHIVO BLOQUEADO POR EXP-02.", 3)
                e "[g_fin_3]"
                "La pantalla se tiñe de rojo absoluto mientras Emma sella el expediente desde adentro, impidiendo cualquier salida."
                "FINAL ALTERADO DE EMMA — Bloqueo del Pabellón B."
                python:
                    while renpy.call_stack_depth() > 0:
                        renpy.pop_call()
                return
