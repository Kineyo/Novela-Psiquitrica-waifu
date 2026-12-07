## =============================================================================
## RUTA DE RUDDY (Paciente 3 — 26 años, Exatleta de Redcliff, Pabellón B)
## Archivo exclusivo de @writer-ruddy
## =============================================================================

# -----------------------------------------------------------------------------
# SESIONES EN EL CONSULTORIO (Acto 1, Acto 2, Acto 3 y Bucle 2)
# -----------------------------------------------------------------------------
label sesion_ruddy(dia_actual, bucle_actual):

    scene bg_consultorio with fade
    play music "audio/bgm_consultorio.ogg" if_changed fadein 1.0

    # =========================================================================
    # BUCLE 2: DEFORMACIONES, DÉJÀ VU Y LA AUSENCIA DE LISBETH
    # =========================================================================
    if bucle_actual == 2:

        if dia_actual <= 3:
            if "ruddy_b2_d1_3" not in flags:
                $ flags.add("ruddy_b2_d1_3")
                show dante pensativo at left with dissolve
                show ruddy tensa at right, ddlc_deform with dissolve

                "Ruddy entra en el consultorio antes de que termines de abrir la carpeta. Por una fracción de segundo, su silueta parece vibrar contra la pared blanca, como si el proyector de la realidad hubiera perdido el foco."
                "El olor a lluvia húmeda y linimento deportivo que siempre la acompaña se mezcla con un tufo extraño a ozono quemado. Ella se detiene a medio paso, observando la esquina vacía junto a la estantería."
                r "No te quedes mirándome así, doctor. Sí, ya sé que nos vimos ayer... o anteayer... o hace demasiado tiempo."

                show dante sorprendido at left
                d "(Ella también siente el reinicio...) Acaba de empezar este ciclo, Ruddy, pero tienes razón en que no es la primera vez que estamos aquí. ¿Cómo pasaste la noche?"

                show ruddy impaciente at right, ddlc_glitch
                r "Dormir es regalarle el cuello al enemigo. Cada vez que cierro los ojos siento que alguien intenta borrarme la línea de salida. Además..."
                "Se detiene en seco y se pasa los nudillos por la sien. Sus ojos recorren las cuatro sillas alineadas en el pasillo exterior que se ve por el cristal esmerilado."
                r "Éramos cinco en el grupo de la tarde, ¿verdad? Jude, Emma, la pintora de las manchas en los dedos, yo... y alguien más. Alguien que hablaba bajito, casi sin mover los hombros."

                show dante pensativo at left
                d "(Sé que falta una quinta persona... pero cada vez que intento fijar su nombre o su rostro en mi cabeza, el recuerdo se deshace.) En mis expedientes actuales solo figuran ustedes cuatro en esa franja."

                show ruddy tensa at right, ddlc_deform
                $ txt_b2_1 = glitch_text("Una voz demasiado suave en el Pabellón C.", 1)
                r "No me mientas con papeles, Dante. Tengo memoria muscular para contar cabezas en una pista. Falta alguien. [txt_b2_1]"
                r "Cada vez que miro esa esquina vacía del patio me dan ganas de ponerme en guardia, aunque no haya nadie."

                menu:
                    "¿Cómo respondes al déjà vu de Ruddy?"
                    "Validar su instinto sin asustarla":
                        show dante amable at left
                        d "Si tu cuerpo siente que falta una pieza, no voy a decirte que estás loca. Vamos a prestarle atención juntos."
                        show ruddy sorprendida at right, ddlc_reset
                        r "...Eres el único que no intenta taparme la boca con una pastilla cuando digo algo incómodo. Gracias."
                        $ mod_carino("ruddy", 4)
                        $ mod_stat("cordura", -2)
                    "Atribuirlo al cansancio del pabellón":
                        show dante neutral at left
                        d "El encierro juega malas pasadas con la memoria, Ruddy. Intenta descansar un poco hoy."
                        show ruddy enojada at right, ddlc_shake
                        r "No es cansancio. Es un hueco arrancado a la fuerza del tablero."
                        $ mod_carino("ruddy", -2)
                        $ mod_stat("cordura", -4)
            else:
                show dante pensativo at left with dissolve
                show ruddy tensa at right, ddlc_deform with dissolve
                r "Sigo mirando esa esquina vacía en el patio, doc. Mi cuerpo no se olvida de que éramos cinco."
                d "Lo sé, Ruddy. No bajes la guardia, pero intenta cuidar también tu descanso."
                $ mod_carino("ruddy", 2)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        elif dia_actual <= 7:
            if "ruddy_b2_d4_7" not in flags:
                $ flags.add("ruddy_b2_d4_7")
                show dante pensativo at left with dissolve
                show ruddy enojada at right, ddlc_deform with dissolve

                "Hoy Ruddy no camina en círculos: golpea suavemente la suela de su zapatilla contra el suelo, marcando un metrónomo nervioso. A su alrededor, el borde del marco de la puerta se distorsiona por un instante."
                r "Escúchame bien, Dante. Anoche volví a escuchar la puerta metálica del Ala Norte, pero no fue eso lo peor."
                r "Fue Emma."

                show dante sorprendido at left
                d "¿Emma? ¿Pasó algo con ella en el Pabellón B?"

                show ruddy tensa at right, ddlc_glitch
                r "Siempre caminaba pegada a la pared, pidiendo perdón por respirar. Pero ayer la vi mirándome desde el fondo del pasillo... sin parpadear. Como si supiera exactamente cuándo iba a doblar la esquina."
                $ txt_b2_2 = glitch_text("Como si alguien más hubiera tomado el silbato.", 2)
                r "[txt_b2_2]"

                show dante pensativo at left
                d "(Así que Emma también está marcando este pabellón...) Ha pasado por mucho, Ruddy. No la confrontes todavía; primero déjame averiguar qué está haciendo."

                show ruddy impaciente at right, ddlc_deform
                r "Yo conozco esa mirada, doctor. La vi en los directivos de Redcliff antes de que me rompieran la carrera. Alguien está moviendo las fichas mientras todos fingimos que este hospital es normal."
                r "Y sigo sin tragarme las malditas cápsulas azules de la Hermana Nathaly. Ayer encontré una disuelta en mi jarra de agua."

                menu:
                    "¿Qué haces ante su advertencia?"
                    "Prometerle revisar las rondas de medicación":
                        show dante amable at left
                        d "No vuelvas a beber de esa jarra. Hoy mismo revisaré los registros de enfermería y estaré atento a Emma."
                        show ruddy sorprendida at right, ddlc_reset
                        r "Bien. Al menos uno de los dos mantiene los ojos abiertos. No te separes mucho de mí esta semana, ¿vale?"
                        $ mod_carino("ruddy", 5)
                        $ mod_stat("cordura", -3)
                    "Pedirle que no confronte a Emma ni a Nathaly":
                        show dante neutral at left
                        d "No actúes por tu cuenta, Ruddy. Si te ven alterada, aumentarán tu dosis."
                        show ruddy enojada at right, ddlc_reset
                        r "¿Aumentarla? Ya ni siquiera sé si esas pastillas me duermen a mí o duermen lo que queda de este lugar."
                        $ mod_carino("ruddy", 1)
                        $ mod_stat("cordura", -5)
            else:
                show dante pensativo at left with dissolve
                show ruddy tensa at right, ddlc_deform with dissolve
                r "No he vuelto a probar agua de la jarra y sigo vigilando a Emma de reojo. ¿Averiguaste algo en enfermería?"
                d "Estoy tras la pista, Ruddy. Sigue alerta y no te expongas."
                $ mod_carino("ruddy", 2)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        elif dia_actual <= 10:
            if "ruddy_b2_d8_10" not in flags:
                $ flags.add("ruddy_b2_d8_10")
                show dante neutral at left with dissolve
                show ruddy tensa at right, ddlc_glitch with dissolve

                "Al entrar Ruddy, la lámpara del consultorio parpadea tres veces. En el reflejo del cristal de tu escritorio, por un segundo ves a Ruddy con el uniforme deportivo de Redcliff cubierto de hollín y sangre seca."
                r "Dante... dime la verdad. ¿Cuántas veces hemos tenido esta conversación?"

                show dante sorprendido at left
                d "Ruddy, ¿por qué preguntas eso?"

                show ruddy tensa at right, ddlc_deform
                r "Porque me sé tus respuestas antes de que abras la boca. Sé que llevas un abrigo carmesí debajo de la bata. Sé que cuando te pones nervioso te tocas el cuello."
                r "Y sé que en el primer intento... había una chica de pelo claro que sonreía demasiado dulce para estar encerrada aquí. Ya no está. Nadie dice su nombre, pero el aire sigue oliendo a ella."

                $ txt_b2_3 = glitch_text("No quiero volver a empezar desde el día uno.", 2)
                show ruddy enojada at right, ddlc_shake
                r "[txt_b2_3]"
                "Golpea el borde de tu escritorio con la palma abierta. El golpe suena hueco, como si la madera fuera cartón pintado."

                menu:
                    "Sostenerle la mirada y anclarla en el presente":
                        show dante amable at left
                        d "Escúchame, Ruddy. No importa cuántas veces quieran reiniciar este pasillo, yo te recuerdo. Recuerdo Redcliff, recuerdo tu fuerza y no voy a dejarte sola."
                        show ruddy sorprendida at right, ddlc_deform
                        r "...Maldita sea, Dante. Si esto es una trampa, eres el único motivo por el que sigo corriendo hacia la salida."
                        $ mod_carino("ruddy", 6)
                        $ mod_stat("cordura", -4)
                    "Intentar calmarla con técnica de respiración":
                        show dante pensativo at left
                        d "Respira conmigo, Ruddy. Cuatro segundos dentro, cuatro fuera. Estás a salvo aquí."
                        show ruddy impaciente at right, ddlc_glitch
                        r "No estoy a salvo. Estamos atrapados en una pista que da vueltas sobre sí misma."
                        $ mod_carino("ruddy", 2)
                        $ mod_stat("cordura", -6)
            else:
                show dante pensativo at left with dissolve
                show ruddy tensa at right, ddlc_deform with dissolve
                r "Los recuerdos de este ciclo y el anterior se me siguen cruzando, Dante. Pero sé de qué lado estás."
                d "No pienso dejar que el ciclo nos doblegue, Ruddy."
                $ mod_carino("ruddy", 2)
                $ mod_stat("cordura", -2)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        else:
            # Días 11-14 del Bucle 2: Resistencia extrema contra la deformación del mundo
            if "ruddy_b2_d11_14" not in flags:
                $ flags.add("ruddy_b2_d11_14")
                show dante pensativo at left with dissolve
                show ruddy enojada at right, ddlc_deform with dissolve

                "Las paredes del consultorio parecen respirar hacia adentro. Ruddy tiene los nudillos vendados con tiras de sábana y una expresión de determinación feroz pese a la distorsión visual que recorre su silueta."
                "Incluso con el aire espeso y la luz parpadeando en tonos rojizos, se mantiene erguida en postura de combate, negándose a ceder un solo centímetro de espacio."
                $ txt_b2_4 = glitch_text("El código intenta sedarme, doctor.", 3)
                r "[txt_b2_4]"
                r "Anoche sentí las piernas pesadas como plomo sin haber tomado nada. Como si una mano invisible hubiera bajado el deslizador de mi energía a cero mientras sonaba la campana del pabellón."
                r "Me tiré al suelo frío, hice flexiones hasta que me sangraron los codos y grité contra la almohada hasta recuperar el aire. No voy a ser otra muñeca rota como las del Ala Norte, ni voy a dejar que me reescriban la voluntad."

                show dante sorprendido at left
                d "Ruddy, tus manos... Están empapando las vendas. Déjame curarte eso ahora mismo."

                show ruddy tensa at right, ddlc_glitch
                r "Después. Si me siento ahora, siento que la silla va a tragarme. Escúchame bien: si el hospital vuelve a cerrarse hoy, si Emma o Nathaly intentan borrar la salida, no me sueltes."
                r "En Redcliff me expulsaron por defender a alguien que no podía pelear solo, y me pasé años odiando haber sido demasiado débil para detenerlos a todos. Aquí no pienso perder a nadie más. Ni siquiera a ti, abrigo carmesí."
                d "No voy a dejarte sola, Ruddy. Si tenemos que derribar cada puerta del Pabellón B para salir, lo haremos juntos."
                show ruddy sorprendida at right, ddlc_deform
                r "...Qué terco eres, Dante. Me alegra que estés en mi esquina del cuadrilátero."

                $ mod_carino("ruddy", 5)
                $ mod_stat("cordura", -5)
            else:
                show dante pensativo at left with dissolve
                show ruddy enojada at right, ddlc_deform with dissolve
                r "Sigo en pie, abrigo carmesí. Cada golpe en la pared suena más cerca de abrirse paso."
                d "Aguanta conmigo hasta el final de la semana, Ruddy."
                $ mod_carino("ruddy", 2)
                $ mod_stat("cordura", -2)

            hide ruddy with dissolve
            hide dante with dissolve
            return

    # =========================================================================
    # BUCLE 1 — ACTO 1 (Días 1-5): ESTÉTICA SIMULADOR DE CITAS Y CONFIANZA
    # =========================================================================
    if dia_actual <= 5:

        if dia_actual == 1:
            show dante amable at left with dissolve
            show ruddy tensa at right with dissolve

            "Ruddy entra en tu consultorio y, fiel a su costumbre, inspecciona las esquinas de la sala antes de acercarse al escritorio."
            r "Vaya, sigues aquí. La mayoría de los médicos nuevos piden traslado al segundo día cuando ven las cerraduras del Pabellón B."

            show dante neutral at left
            d "Me gusta terminar lo que empiezo, Ruddy. ¿Prefieres quedarte de pie o damos un pequeño paseo por la sala mientras hablamos?"

            show ruddy sorprendida at right
            r "¿Un paseo? Normalmente me atan a la silla con la mirada hasta que me pongo a gritar. Eres raro, doc."

            show ruddy impaciente at right
            r "Mira, te lo voy a poner fácil: yo no necesito que me psicoanalices la infancia. Solo quiero saber si eres de los que firman recetas sin mirar."

            menu:
                "¿Qué le respondes en esta primera sesión real?"
                "Prometer que ninguna receta saldrá sin su consentimiento":
                    show dante amable at left
                    d "No voy a medicar a nadie para que sea más cómodo de vigilar. Si algo te hace mal, me lo dices de frente."
                    show ruddy sorprendida at right
                    r "...Ja. Casi te creo, abrigo carmesí. Está bien, te daré el beneficio de la duda."
                    $ mod_carino("ruddy", 5)
                    $ mod_stat("cordura", 2)
                "Preguntar por su rutina deportiva anterior":
                    show dante pensativo at left
                    d "Leí en tu ficha que eras atleta en Redcliff. ¿Qué disciplina practicabas?"
                    show ruddy tensa at right
                    r "Pruebas combinadas. Velocidad, vallas y algo de boxeo para descargar. Pero eso ya es historia vieja."
                    $ mod_carino("ruddy", 2)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        elif dia_actual == 2:
            show dante amable at left with dissolve
            show ruddy impaciente at right with dissolve

            "Ruddy llega con el cabello húmedo de sudor y una toalla pequeña alrededor del cuello. Huele a lluvia fría y césped recién cortado."
            r "Acabo de hacer diez series de velocidad en el patio antes de que la Hermana Nathaly saliera con su campanita de horarios."

            show dante neutral at left
            d "Parece que no pierdes el ritmo ni aquí dentro. ¿Te sientes mejor después de entrenar?"

            show ruddy tensa at right
            r "Es la única forma de saber que mi cabeza sigue siendo mía. Si dejo que el cuerpo se apague, las pastillas de la noche empiezan a ganar terreno."
            "Se apoya en el borde de tu escritorio, mucho más cerca que ayer, observando tu taza de café."
            r "Oye, doc... ¿tú haces algo aparte de leer carpetas tristes? Tienes pinta de no haber corrido ni para alcanzar el autobús."

            menu:
                "Seguirle la broma con calidez":
                    show dante amable at left
                    d "Oye, subo las escaleras del Pabellón A sin perder el aliento. Un día de estos te acepto una carrera en el patio."
                    show ruddy sorprendida at right
                    "Por primera vez desde que la conociste, una sonrisa genuina y desafiante le suaviza el rostro."
                    r "¡Trato hecho! Cuando te saque dos vueltas de ventaja no quiero excusas médicas."
                    $ mod_carino("ruddy", 5)
                    $ mod_stat("cordura", 3)
                "Recordarle que debe cuidar sus pulsaciones":
                    show dante pensativo at left
                    d "Entrenar es bueno, Ruddy, pero sobreexigirte sin hidratarte bien puede jugarte en contra."
                    show ruddy impaciente at right
                    r "Sí, sí, mamá. Ya tomo agua cuando no me vigilan."
                    $ mod_carino("ruddy", 2)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        elif dia_actual == 3:
            show dante neutral at left with dissolve
            show ruddy tensa at right with dissolve

            "Hoy Ruddy se sienta en la silla, aunque la gira ligeramente para tener la puerta dentro de su campo visual."
            d "Veo que hoy le diste una oportunidad a la silla."

            show ruddy impaciente at right
            r "No te emociones. Solo es para que no pienses que te tengo miedo. Además, hoy no dormí bien y las piernas me pesan un poco."

            show dante pensativo at left
            d "¿Pesadillas?"

            show ruddy tensa at right
            r "El mismo ruido de siempre: vestuarios cerrados con llave, gritos amortiguados y flashes de cámaras que nadie quiso publicar."
            "Aprieta los puños sobre sus rodillas y respira hondo."
            r "En Redcliff me llamaban problemática porque no bajaba la cabeza. Aquí me llaman enferma porque no sonrío cuando me dan órdenes. A veces me pregunto qué ves tú cuando me miras."

            menu:
                "Responder con honestidad y cercanía":
                    show dante amable at left
                    d "Veo a alguien que estuvo demasiado tiempo protegiendo a los demás sin que nadie la protegiera a ella."
                    show ruddy sorprendida at right
                    "Ruddy aparta la vista rápidamente hacia la ventana, pero notas un rubor leve bajo el ceño fruncido."
                    r "...No digas cursilerías tan de golpe, Dante. No estoy acostumbrada a que un médico hable así."
                    $ mod_carino("ruddy", 6)
                    $ mod_stat("cordura", 2)
                "Mantener un tono clínico comprensivo":
                    show dante neutral at left
                    d "Veo a una persona con una respuesta de alerta muy alta. Tiene sentido después de lo que viviste."
                    show ruddy tensa at right
                    r "Alerta... Sí, supongo que esa palabra es más justa que 'explosiva'."
                    $ mod_carino("ruddy", 3)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        elif dia_actual == 4:
            show dante amable at left with dissolve
            show ruddy sorprendida at right with dissolve

            "Antes de sentarse, Ruddy saca del bolsillo de su chaqueta deportiva una pequeña barra de cereal aplastada y la deja sobre tu escritorio."
            r "La robé de la cocina antes de que el Sr. Gonzales cerrara la despensa. No me mires así, tienes ojeras y apuesto a que ni desayunaste bien."

            show dante sorprendido at left
            d "¿Es para mí? Gracias, Ruddy. No esperaba esto."

            show ruddy tensa at right
            r "No te acostumbres. Es solo para que no te desmayes en medio de las sesiones con Jude; esa mujer agota hasta a las piedras."
            "Se sienta frente a ti y apoya la barbilla en la mano, mirándote con una mezcla de curiosidad y calidez contenida."
            r "Sabes... Emma me dijo ayer que eres la primera persona en meses que la escucha sin interrumpirla. Hasta Lanna anda menos inquieta desde que llegaste."

            show dante amable at left
            d "¿Y tú? ¿También estás un poco menos inquieta?"

            show ruddy impaciente at right
            r "Yo nunca bajo la guardia, doc. Pero... digamos que cuando toca sesión contigo, no siento ganas de patear la puerta."
            $ mod_carino("ruddy", 5)
            $ mod_stat("cordura", 3)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        else:
            # Día 5: Primera confidencia seria sobre los sedantes
            show dante pensativo at left with dissolve
            show ruddy tensa at right with dissolve

            "Ruddy cierra la puerta con más cuidado de lo habitual y se inclina hacia tu escritorio, bajando la voz."
            r "Dante, necesito preguntarte algo sin que lo anotes en esa carpeta."

            show dante neutral at left
            d "Dejo el bolígrafo aquí. Te escucho."

            show ruddy enojada at right
            r "Los sedantes que reparte la Hermana Nathaly a las diez de la noche... no son los mismos que figuran en la pizarra de enfermería."
            r "Los primeros días me los tragué y al despertar sentía un sabor metálico en la boca, como si me hubieran borrado tres horas de memoria. Empecé a esconderlos debajo de la lengua y escupirlos en el lavabo."

            show dante sorprendido at left
            d "¿Estás segura de eso, Ruddy? Cambiar la medicación sin orden médica es una falta gravísima."

            show ruddy tensa at right
            r "Estoy tan segura como de que respiro. Mira a Emma cuando toma su dosis: pasa de temblar a quedarse mirando la pared como un maniquí. No sé qué demonios prueban en este hospital, pero no pienso dejar que me apaguen la mente."

            menu:
                "Agradecerle su confianza y prometer discreción":
                    show dante amable at left
                    d "Gracias por decírmelo, Ruddy. No lo anotaré aquí. Voy a investigar qué compuestos están usando en farmacia."
                    show ruddy sorprendida at right
                    r "Sabía que podía confiar en ti. Ten cuidado con Nathaly... sonríe menos cuando alguien empieza a hacer preguntas."
                    $ mod_carino("ruddy", 6)
                    $ mod_stat("cordura", -2)
                    if "ruddy_alerta_sedantes" not in flags:
                        $ flags.add("ruddy_alerta_sedantes")
                "Aconsejarle precaución para no meterse en problemas":
                    show dante pensativo at left
                    d "Si te descubren tirando la medicación, te pondrán bajo vigilancia estricta. Ten mucho cuidado."
                    show ruddy impaciente at right
                    r "Siempre tengo cuidado. Por eso sigo de pie."
                    $ mod_carino("ruddy", 3)

            hide ruddy with dissolve
            hide dante with dissolve
            return

    # =========================================================================
    # BUCLE 1 — ACTO 2 (Días 6-10): SOSPECHA CRECIENTE Y TRASFONDO COMPLETO
    # =========================================================================
    elif dia_actual <= 10:

        if dia_actual <= 7:
            if "ruddy_b1_d6_7" not in flags:
                $ flags.add("ruddy_b1_d6_7")
                show dante pensativo at left with dissolve
                show ruddy tensa at right with dissolve

                "El ambiente en el hospital ha cambiado. Las luces del pasillo zumban más fuerte que al principio de la semana. Ruddy entra con la mandíbula apretada."
                r "Me preguntaste por Redcliff el otro día. ¿De verdad quieres saber por qué dice 'Trastorno Explosivo' en mi hoja?"

                show dante amable at left
                d "Solo si tú quieres contármelo, Ruddy."

                show ruddy enojada at right
                r "A los diecinueve años era la mejor promesa de los suburbios industriales. Tenía beca, entrenador privado y un equipo que era como mi familia."
                r "Hasta que una noche volví tarde al gimnasio por mis zapatillas y escuché llorar a Mateo, el chico más joven del equipo juvenil. El coordinador médico del club lo tenía acorralado en la sala de fisioterapia, chantajeándolo con falsificarle los análisis si hablaba."

                show dante sorprendido at left
                d "Dios mío..."

                show ruddy tensa at right
                r "No lo pensé dos veces. Entré, le rompí la nariz de un derechazo y saqué a Mateo de ahí. ¿Sabes qué pasó al día siguiente? El patrocinador del club tenía acciones en una clínica privada."
                r "Compraron el silencio de la federación, expulsaron a Mateo por 'bajo rendimiento' y a mí me colgaron la etiqueta de violenta incontrolable. Cuando intenté denunciar ante la junta médica, terminé aquí."
                r "Mi rabia no es una enfermedad, Dante. Es lo único que me impide olvidar lo que hicieron."

                menu:
                    "Reafirmar que su reacción fue de valentía, no de locura":
                        show dante amable at left
                        d "Defendiste a alguien vulnerable cuando los adultos de traje miraron hacia otro lado. Eso no es un trastorno, Ruddy; es coraje."
                        show ruddy sorprendida at right
                        "Ruddy parpadea con fuerza, conteniendo una emoción que lleva años enterrada bajo capas de defensa."
                        r "...Ojalá alguien hubiera dicho eso en aquella audiencia. Gracias, Dante."
                        $ mod_carino("ruddy", 7)
                        $ mod_stat("cordura", 2)
                    "Preguntar por el nombre del patrocinador":
                        show dante pensativo at left
                        d "¿Recuerdas el nombre de esa clínica privada o del patrocinador?"
                        show ruddy enojada at right
                        r "Fundación Vesper... y hace tres días vi ese mismo sello en una caja de suministros que descargaron junto al Ala Norte."
                        $ mod_carino("ruddy", 4)
                        $ mod_stat("cordura", -2)
                        if "ruddy_pista_vesper" not in flags:
                            $ flags.add("ruddy_pista_vesper")
                            $ pistas_ala_norte += 1
            else:
                show dante pensativo at left with dissolve
                show ruddy tensa at right with dissolve
                r "Todavía me hierve la sangre cuando pienso en Redcliff, pero hablarlo ayer me quitó un peso de los hombros, doc."
                d "No vas a cargar con esa injusticia tú sola, Ruddy."
                $ mod_carino("ruddy", 2)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        elif dia_actual <= 9:
            if "ruddy_b1_d8_9" not in flags:
                $ flags.add("ruddy_b1_d8_9")
                show dante pensativo at left with dissolve
                show ruddy impaciente at right, ddlc_shake with dissolve

                "Ruddy se detiene en el umbral antes de entrar, mirando el reloj de pared de tu consultorio."
                r "Dante, dime qué hora marca tu reloj de muñeca."

                show dante sorprendido at left
                d "Las diez y cuarto. ¿Por qué?"

                show ruddy tensa at right, ddlc_reset
                r "Porque hace veinte minutos también eran las diez y cuarto cuando pasé frente a la enfermería. Y afuera en el patio, el mismo cuervo ha volado de izquierda a derecha cuatro veces seguidas haciendo exactamente el mismo graznido."

                show dante pensativo at left
                d "Quizás el reloj de enfermería está averiado..."

                show ruddy enojada at right, ddlc_glitch
                $ txt_a2_1 = glitch_text("Algo en este edificio está atascado en una repetición.", 1)
                r "[txt_a2_1]"
                r "Y no es solo el tiempo. ¿Has hablado con Lisbeth últimamente? Ayer la vi en el pasillo del Pabellón C mirándome como si estuviera leyendo mi expediente en voz alta sin mover los labios."
                r "Cuando pasé a su lado, el aire se puso helado y sentí un zumbido en los oídos, igual que cuando te noquean en un combate."

                $ mod_carino("ruddy", 4)
                $ mod_stat("cordura", -4)
            else:
                show dante pensativo at left with dissolve
                show ruddy impaciente at right with dissolve
                r "Los relojes del pasillo siguen desfasados y Lisbeth no ha dejado de mirarme desde lejos. Mantén los ojos abiertos, Dante."
                d "Lo haré, Ruddy. Gracias por avisarme."
                $ mod_carino("ruddy", 2)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        else:
            # Día 10: Descubrimiento de alteraciones en el consultorio
            show dante pensativo at left with dissolve
            show ruddy tensa at right with dissolve

            "Mientras conversan, Ruddy señala la carpeta abierta sobre tu mesa."
            r "Espera. ¿Qué escribiste ahí abajo?"

            show dante sorprendido at left
            d "Solo anotaciones de tu progreso en el patio..."

            show ruddy enojada at right, ddlc_glitch
            "Ruddy da la vuelta al escritorio y toma la hoja. La tinta negra de tu última línea parece haberse corrido formando letras que no recuerdas haber escrito."
            $ txt_a2_2 = glitch_text("Paciente 3 muestra resistencia excesiva. Recomendar aislamiento.", 2)
            r "'[txt_a2_2]'. ¿Esto lo escribiste tú, Dante?"

            show dante sorprendido at left
            d "¡No! Te juro que yo no escribí eso. Hace un minuto ponía que estabas respondiendo bien al acompañamiento."

            show ruddy tensa at right, ddlc_reset
            "Ruddy suelta la hoja y te mira fijamente a los ojos. Busca cualquier rastro de engaño en tu rostro, y al no encontrarlo, exhala lentamente."
            r "Te creo. Porque tus manos están temblando igual que las mías. Alguien —o algo— está reescribiendo las reglas de este lugar mientras miramos hacia otro lado."
            $ mod_carino("ruddy", 5)
            $ mod_stat("cordura", -5)

            hide ruddy with dissolve
            hide dante with dissolve
            return

    # =========================================================================
    # BUCLE 1 — ACTO 3 (Días 11-14): RESISTENCIA FÍSICA CONTRA EL COLAPSO
    # =========================================================================
    else:

        if dia_actual <= 12:
            if "ruddy_b1_d11_12" not in flags:
                $ flags.add("ruddy_b1_d11_12")
                show dante pensativo at left with dissolve
                show ruddy enojada at right, ddlc_glitch with dissolve

                "El cielo tras la ventana del consultorio tiene un tinte carmesí enfermizo. Las líneas del marco parecen temblar como si la habitación entera estuviera hecha de estática."
                r "¡No te atrevas a cerrar esa puerta, Dante! Los pasillos del Pabellón B se están encogiendo o yo me estoy volviendo loca."

                show dante sorprendido at left
                d "Ruddy, quédate aquí conmigo. ¿Qué pasó allá afuera?"

                show ruddy tensa at right, ddlc_deform
                r "Intentaron llevarme a la enfermería a la fuerza. Dos sombras sin rostro claro, repitiendo las mismas palabras de la Hermana Nathaly como una grabación rayada."
                r "Cuando me sujetaron los brazos, sentí que el mundo quería obligarme a decir 'sí, estoy enferma, necesito descansar'. ¡Mi propia boca intentaba pronunciar esas palabras sola!"
                $ txt_a3_1 = glitch_text("Me mordí el labio hasta sangrar para no decirlo.", 2)
                r "[txt_a3_1] Y entonces los empujé contra la pared y corrí hasta aquí."

                menu:
                    "Tomar sus manos para ayudarla a estabilizarse":
                        show dante amable at left
                        d "Mírame, Ruddy. Estás aquí conmigo. Nadie va a ponerte palabras en la boca mientras yo esté despierto."
                        show ruddy sorprendida at right, ddlc_glitch
                        "Sus manos arden y tiemblan, pero sus dedos se aferran a los tuyos con una fuerza que te devuelve la sensación de realidad."
                        r "No me sueltes, Dante. Si este maldito lugar se viene abajo, lo vamos a atravesar a golpes."
                        $ mod_carino("ruddy", 7)
                        $ mod_stat("cordura", -4)
                    "Revisar si alguien la siguió":
                        show dante pensativo at left
                        d "Espera junto a la ventana, voy a trabar la cerradura con la silla."
                        show ruddy enojada at right, ddlc_reset
                        r "Buena idea. Hoy no entra nadie."
                        $ mod_carino("ruddy", 4)
                        $ mod_stat("cordura", -6)
            else:
                show dante pensativo at left with dissolve
                show ruddy enojada at right, ddlc_glitch with dissolve
                r "Los pasillos siguen estrechándose cuando nadie los mira, pero no pienso rendirme."
                d "Quédate cerca de la puerta abierta hasta que termine el turno, Ruddy."
                $ mod_carino("ruddy", 2)
                $ mod_stat("cordura", -2)

            hide ruddy with dissolve
            hide dante with dissolve
            return

        else:
            # Días 13-14: Clímax de resistencia antes del cierre del Bucle 1
            if "ruddy_b1_d13_14" not in flags:
                $ flags.add("ruddy_b1_d13_14")
                show dante pensativo at left with dissolve
                show ruddy tensa at right, ddlc_deform with dissolve

                "Un zumbido grave hace vibrar los cristales. El expediente sobre tu mesa muestra fragmentos de texto que se borran y reescriben ante tus ojos."
                $ txt_a3_2 = glitch_text("Lisbeth está en todas partes del archivo...", 3)
                r "[txt_a3_2]"

                show dante sorprendido at left
                d "¿Lisbeth? ¿Ella te dijo algo?"

                show ruddy enojada at right, ddlc_glitch
                r "No hizo falta que hablara. La vi en el reflejo de cada ventana del pasillo, sonriendo mientras las demás se quedaban mudas."
                r "Escúchame, Dante. Si todo esto se reinicia, si alguien borra el tablero... prométeme que vas a buscarme en el patio. Aunque no me acuerde de todo, mi cuerpo va a recordar que tú eres de los míos."

                show dante amable at left
                d "Te lo prometo, Ruddy. No importa lo que pase hoy, te encontraré."

                show ruddy sorprendida at right, ddlc_reset
                "Ruddy asiente con dureza, limpia una gota de sangre de su labio partido y apoya su frente brevemente contra tu hombro antes de retroceder."
                r "Más te vale cumplirlo, abrigo carmesí. Ahora ve... termina lo que tengas que hacer con ese expediente."
                $ mod_carino("ruddy", 6)
                $ mod_stat("cordura", -5)
            else:
                show dante amable at left with dissolve
                show ruddy tensa at right, ddlc_deform with dissolve
                r "El aire está a punto de estallar, abrigo carmesí. No olvides tu promesa si todo se reinicia."
                d "No la olvidaré, Ruddy."
                $ mod_carino("ruddy", 2)
                $ mod_stat("cordura", -2)

            hide ruddy with dissolve
            hide dante with dissolve
            return


# -----------------------------------------------------------------------------
# EVENTO DE LOCACIÓN: EL PATIO
# -----------------------------------------------------------------------------
label evento_patio_ruddy:

    scene bg_patio with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.0

    if bucle == 2:
        if "ruddy_patio_b2" not in flags:
            $ flags.add("ruddy_patio_b2")
            show dante pensativo at left with dissolve
            show ruddy tensa at right, ddlc_deform with dissolve

            "Encuentras a Ruddy corriendo en el perímetro del patio. Cada vez que pasa frente al banco vacío de la esquina oeste, frena bruscamente y mira hacia atrás."
            r "Dante... dime que tú también sientes ese hueco frío ahí."

            show dante sorprendido at left
            d "¿En el banco?"

            show ruddy impaciente at right, ddlc_glitch
            $ txt_pat_b2 = glitch_text("Había alguien ahí leyendo en silencio.", 2)
            r "[txt_pat_b2] No recuerdo su cara, pero recuerdo la sensación de que nos observaba mientras yo hacía abdominales."
            r "Estoy corriendo más rápido que nunca y aun así siento que el patio mide tres metros menos que ayer."

            menu:
                "Caminar junto a ella por el borde del patio":
                    show dante amable at left
                    d "Da igual lo que hayan borrado de ese banco, Ruddy. Sigue moviéndote; yo vigilo tu espalda."
                    show ruddy sorprendida at right, ddlc_reset
                    r "Contigo detrás, hasta este patio roto parece respirable."
                    $ mod_carino("ruddy", 4)
                    $ mod_stat("cordura", -2)
                "Observar el muro perimetral en busca de salidas":
                    show dante pensativo at left
                    d "Las rejas tienen candados nuevos. Alguien no quiere que nadie salga hoy."
                    show ruddy enojada at right, ddlc_shake
                    r "Ningún candado aguanta para siempre si encuentras la palanca adecuada."
                    $ mod_carino("ruddy", 3)
                    $ mod_stat("cordura", -3)
        else:
            show dante pensativo at left with dissolve
            show ruddy tensa at right, ddlc_deform with dissolve
            r "Las rejas siguen cerradas y ese banco sigue helado. No perdamos el ritmo, doc."
            d "Sigue entrenando, Ruddy. Yo vigilo el perímetro."

        hide ruddy with dissolve
        hide dante with dissolve
        return

    elif acto == 1:
        if "ruddy_patio_a1" not in flags:
            $ flags.add("ruddy_patio_a1")
            show dante amable at left with dissolve
            show ruddy impaciente at right with dissolve

            "En el patio, Ruddy lanza combinaciones rápidas al aire con una técnica impecable. Sus zapatillas gastadas golpean el cemento húmedo con un ritmo preciso, casi hipnótico. Al verte llegar, baja la guardia, se seca la frente con el antebrazo y toma su botella de agua."
            r "Vaya, el doctor salió de su cueva. ¿Vienes a tomar el aire o a evaluarme en terreno abierto?"

            show dante amable at left
            d "Vine a estirar las piernas. Y reconozco que tienes muy buena guardia; se nota que entrenaste en serio."

            show ruddy sorprendida at right
            r "¡Ja! Por fin alguien que sabe distinguir un jab de un manotazo. En Redcliff mi entrenador decía que tenía la izquierda más rápida del distrito... antes de que todo se fuera al demonio."
            "Te lanza una toalla limpia para que te sientes en el banco junto a ella. El sol de la tarde atraviesa las ramas desnudas y dibuja sombras alargadas sobre la grava."
            r "Aquí afuera, lejos del olor a cloro de la Hermana Nathaly, casi parece un parque normal. Siéntate un minuto, Dante. Mira, tómame el pulso si quieres comprobar que no estoy al borde de un ataque."

            show dante sorprendido at left
            "Ruddy extiende su muñeca hacia ti con una sonrisa medio burlona, medio expectante. Su piel está caliente por el esfuerzo y su pulso late fuerte y constante bajo tus dedos."
            d "Fuerte y regular. Estás en mejor forma que todo el personal médico junto."

            show ruddy tensa at right
            r "Más te vale recordarlo cuando la directora diga que necesito descanso en cama. Ahora cuéntame tú: ¿por qué un tipo tan joven se metió a trabajar en este manicomio?"

            menu:
                "Contarle que buscabas ayudar a quienes nadie escucha":
                    show dante amable at left
                    d "Vi demasiados diagnósticos escritos con prisa. Personas encerradas solo porque incomodaban a alguien. Quería estar donde pudiera marcar una diferencia real."
                    show ruddy tensa at right
                    r "Ten cuidado con ese corazón tan grande, doc. Este hospital se come enteros a los idealistas. Pero... me alegra que hayas venido. En serio."
                    $ mod_carino("ruddy", 5)
                    $ mod_stat("cordura", 3)
                "Bromear diciendo que te atrajo el uniforme":
                    show dante neutral at left
                    d "En realidad solo quería lucir la bata blanca sobre el abrigo carmesí."
                    show ruddy sorprendida at right
                    r "¡Jaja! Qué idiota eres. Al menos tienes sentido del humor, que falta hace entre estas paredes."
                    $ mod_carino("ruddy", 4)
                    $ mod_stat("cordura", 2)
        else:
            show dante amable at left with dissolve
            show ruddy impaciente at right with dissolve
            r "Estoy completando la última serie de sombra antes de que nos llamen adentro, doc."
            d "No te exijas de más, Ruddy. Nos vemos luego."

        hide ruddy with dissolve
        hide dante with dissolve
        return

    elif acto == 2:
        if "ruddy_patio_a2" not in flags:
            $ flags.add("ruddy_patio_a2")
            show dante pensativo at left with dissolve
            show ruddy tensa at right with dissolve

            "Ruddy está junto a la valla metálica del patio, midiendo a ojo la distancia entre los barrotes y observando las ventanas oscuras del Ala Norte. No está haciendo ejercicio: está memorizando ángulos muertos."
            r "Mira hacia arriba, Dante. La tercera ventana de la izquierda. ¿Ves movimiento?"

            show dante pensativo at left
            d "Solo cortinas gruesas... Espera. Algo brilló ahí dentro, como una lente o un cristal."

            show ruddy enojada at right
            r "No somos pacientes en recuperación, somos ratas de observación. Cada tarde a las cinco, Nathaly mira hacia este patio desde allá arriba con una libreta en la mano."
            r "Y no es solo ella. Hace un rato pasó el carro de lavandería y vi sábanas manchadas de un rojo demasiado oscuro para ser vino de misa. Por eso entreno aquí: quiero que vea que sus sedantes no me doblan."
            d "Ten cuidado, Ruddy. Si nota que la estás vigilando, cerrará el acceso al patio."
            r "Entonces mejor que aprovechemos cada minuto aquí afuera para mirar hacia donde no quieren que miremos."
            $ mod_carino("ruddy", 4)
            $ mod_stat("cordura", -2)
        else:
            show dante pensativo at left with dissolve
            show ruddy tensa at right with dissolve
            r "Las cortinas de la tercera ventana siguen cerradas. Si vuelve a asomarse alguien, te aviso."
            d "Disimula cuando mires arriba, Ruddy. No le demos motivos a Nathaly."

        hide ruddy with dissolve
        hide dante with dissolve
        return

    else:
        # Acto 3
        if "ruddy_patio_a3" not in flags:
            $ flags.add("ruddy_patio_a3")
            show dante sorprendido at left with dissolve
            show ruddy enojada at right, ddlc_glitch with dissolve

            "El viento del patio no mueve las hojas de los árboles, que permanecen congeladas en un ángulo antinatural. Ruddy golpea el tronco de un árbol viejo hasta astillar la corteza."
            $ txt_pat_a3 = glitch_text("¡Ni siquiera el viento funciona bien hoy!", 2)
            r "[txt_pat_a3]"
            r "Dante, el mundo está fallando. Si nos quedamos quietos aquí afuera, siento que nos va a tragar la estática. ¡Muévete conmigo, no dejes de hablarme!"

            show dante amable at left
            d "Estoy aquí, Ruddy. Escucha mi voz. No te voy a dejar desaparecer en este ruido."

            show ruddy tensa at right, ddlc_deform
            r "Bien... sigue hablando. Lo que sea, pero no te calles."
            $ mod_carino("ruddy", 5)
            $ mod_stat("cordura", -4)
        else:
            show dante pensativo at left with dissolve
            show ruddy tensa at right, ddlc_deform with dissolve
            r "El aire sigue quieto como una foto, Dante. Volvamos adentro antes de que empeore."

        hide ruddy with dissolve
        hide dante with dissolve
        return


# -----------------------------------------------------------------------------
# EVENTO DE LOCACIÓN: HABITACIONES (PABELLÓN B)
# -----------------------------------------------------------------------------
label evento_habitacion_ruddy:

    scene bg_habitaciones with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.0

    if bucle == 2:
        if "ruddy_hab_b2" not in flags:
            $ flags.add("ruddy_hab_b2")
            show dante pensativo at left with dissolve
            show ruddy tensa at right, ddlc_deform with dissolve

            "La habitación de Ruddy en el Pabellón B es austera, casi monástica, pero hoy las líneas de las baldosas parecen torcerse hacia la cama."
            r "Cierra la puerta, rápido. Mira lo que encontré debajo de mi almohada esta mañana."

            show dante sorprendido at left
            "Saca un pañuelo de tela donde hay varias cápsulas azules... y junto a ellas, una cinta de pelo blanca que no pertenece a ninguna de las cuatro pacientes actuales."

            show ruddy impaciente at right, ddlc_glitch
            $ txt_hab_b2 = glitch_text("No sé de quién es, pero me da escalofríos tocarla.", 2)
            r "[txt_hab_b2]"
            r "Y mira el marco de la puerta por dentro. Alguien raspó cuatro letras con las uñas y luego las tachó."

            show dante pensativo at left
            d "L... I... S... El resto está borrado."

            show ruddy tensa at right, ddlc_deform
            r "Cada vez que intento recordar el resto del nombre me duele la nuca. Pero sé que Emma sabe algo, Dante. La escuché susurrar en el pasillo anoche, como si hablara con la habitación vacía."
            $ mod_carino("ruddy", 5)
            $ mod_stat("cordura", -4)
        else:
            show dante pensativo at left with dissolve
            show ruddy tensa at right, ddlc_deform with dissolve
            r "Esas letras raspadas siguen en el marco de la puerta. No dejes que Emma se acerque a esta habitación."
            d "Estaré atento al Pabellón B, Ruddy."

        hide ruddy with dissolve
        hide dante with dissolve
        return

    elif acto == 1:
        if "ruddy_hab_a1" not in flags:
            $ flags.add("ruddy_hab_a1")
            show dante amable at left with dissolve
            show ruddy sorprendida at right with dissolve

            "Tocas suavemente la puerta de la habitación 3B. Ruddy abre apenas una rendija y, al ver que eres tú, te deja pasar antes de volver a echar un vistazo al pasillo."
            r "Vaya visita. Cuidado donde pisas, tengo el suelo limpio para hacer abdominales y la baldosa de la esquina está un poco suelta."

            show dante neutral at left
            "Sobre su mesita de noche no hay adornos ni flores, salvo una medalla de bronce despintada con la inscripción 'Redcliff — 400m Vallas' y una libreta de tapas negras muy gastada."
            d "Conservas tu medalla. Debió costarte años de esfuerzo ganarla."

            show ruddy tensa at right
            r "Cinco años levantándome a las cinco de la mañana mientras las fábricas de Redcliff echaban humo gris sobre la pista. Es lo único que no pudieron quitarme cuando me expulsaron. Me recuerda quién era antes de que me colgaran una etiqueta en la frente."
            "Se sienta en el borde de la cama y te hace un gesto para que ocupes la única silla metálica del cuarto. Por un momento, el silencio entre ambos resulta extrañamente cómodo."
            r "Oye, Dante... si algún día salgo de aquí, te invito a correr por el paseo marítimo de Redcliff. Allí el aire huele a sal y gasolina, no a encierro. Y después nos compramos un café caliente en el puesto del muelle."

            menu:
                "Aceptar la invitación con sinceridad":
                    show dante amable at left
                    d "Acepto. Me entrenarás para no quedar en ridículo en la primera cuesta."
                    show ruddy sorprendida at right
                    r "¡Trato hecho! No te rajes después, doctor."
                    $ mod_carino("ruddy", 5)
                    $ mod_stat("cordura", 3)
                "Preguntar qué anota en su libreta":
                    show dante pensativo at left
                    d "¿Y esa libreta? ¿Diario de entrenamiento?"
                    show ruddy impaciente at right
                    r "Horarios de guardias, turnos de enfermería y mis marcas de tiempo. Hay que estar preparada."
                    $ mod_carino("ruddy", 3)
        else:
            show dante amable at left with dissolve
            show ruddy tensa at right with dissolve
            r "La medalla sigue en su sitio y mi libreta también. Gracias por pasarte a comprobar cómo estoy, doc."
            d "Descansa cuando puedas, Ruddy."

        hide ruddy with dissolve
        hide dante with dissolve
        return

    else:
        # Acto 2 o Acto 3 en habitaciones
        if "ruddy_hab_a23" not in flags:
            $ flags.add("ruddy_hab_a23")
            show dante pensativo at left with dissolve
            show ruddy enojada at right, ddlc_shake with dissolve

            "Ruddy levanta una esquina del colchón y te muestra un frasco improvisado envuelto en gasas: contiene más de una docena de píldoras azules intactas."
            r "Toda mi ración de la última semana. ¿Sabes qué pasa cuando las dejas en agua caliente? Se disuelven dejando una película aceitosa con olor químico."
            r "La Hermana Nathaly no nos está curando, Dante. Nos está borrando la resistencia para que aceptemos lo que hacen en el Ala Norte."

            if acto == 3:
                $ flags.add("ruddy_hab_a3")
                show ruddy tensa at right, ddlc_glitch
                $ txt_hab_a3 = glitch_text("Y la puerta de este cuarto ya no abre hacia el mismo pasillo.", 2)
                r "[txt_hab_a3] Quédate atento, esta noche va a pasar algo grave."

            if "ruddy_pista_pastillas" not in flags:
                $ flags.add("ruddy_pista_pastillas")
                $ pistas_ala_norte += 1

            $ mod_carino("ruddy", 5)
            $ mod_stat("cordura", -3)
        elif acto == 3 and "ruddy_hab_a3" not in flags:
            $ flags.add("ruddy_hab_a3")
            show dante pensativo at left with dissolve
            show ruddy tensa at right, ddlc_glitch with dissolve
            $ txt_hab_a3 = glitch_text("Y la puerta de este cuarto ya no abre hacia el mismo pasillo.", 2)
            r "[txt_hab_a3] Quédate atento, esta noche va a pasar algo grave."
        else:
            show dante pensativo at left with dissolve
            show ruddy tensa at right with dissolve
            r "Las cápsulas siguen guardadas bajo el colchón como evidencia. No volveré a tragar ni una."
            d "Bien hecho, Ruddy. No dejes que las encuentren en la ronda."

        hide ruddy with dissolve
        hide dante with dissolve
        return


# -----------------------------------------------------------------------------
# EVENTO DE LOCACIÓN: PLANTA ALTA (ACCESO AL ALA NORTE)
# -----------------------------------------------------------------------------
label evento_planta_alta_ruddy:

    scene bg_planta_alta with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.0

    if bucle == 2:
        if "ruddy_planta_b2" not in flags:
            $ flags.add("ruddy_planta_b2")
            show dante pensativo at left with dissolve
            show ruddy enojada at right, ddlc_deform with dissolve

            "En la planta alta, junto a la reja sellada que conduce al Ala Norte, Ruddy fuerza con cuidado una rejilla de ventilación usando una cuchara doblada."
            r "¡Shhh! Mira esto, Dante. Hay corriente de aire que viene desde adentro, y huele a papel quemado y ozono."

            show dante sorprendido at left
            d "Ten cuidado, si el Sr. Gonzales o Nathaly suben ahora..."

            show ruddy tensa at right, ddlc_glitch
            $ txt_pa_b2 = glitch_text("El aire trae voces que no deberían existir.", 2)
            r "[txt_pa_b2]"
            r "Escucho a alguien llorando... pero suena como una grabación repetida. Y ahí abajo, en la esquina del conducto, hay una carpeta con el sello de la Fundación Vesper."

            if "ruddy_pista_planta_alta_b2" not in flags:
                $ flags.add("ruddy_pista_planta_alta_b2")
                $ pistas_ala_norte += 1

            $ mod_carino("ruddy", 5)
            $ mod_stat("cordura", -4)
        else:
            show dante pensativo at left with dissolve
            show ruddy tensa at right, ddlc_deform with dissolve
            r "Ya aseguramos esa carpeta del conducto. Bajemos antes de que suba alguien de vigilancia."
            d "Sí, no conviene quedarnos frente a la reja."

        hide ruddy with dissolve
        hide dante with dissolve
        return

    else:
        if "ruddy_planta_b1" not in flags:
            $ flags.add("ruddy_planta_b1")
            show dante pensativo at left with dissolve
            show ruddy tensa at right with dissolve

            "Subes a la planta alta y encuentras a Ruddy agachada frente al carrito de suministros olvidado junto a la puerta del Ala Norte."
            r "Llegas justo a tiempo, doc. Mira las etiquetas de estas cajas antes de que vuelva el turno de noche."

            show dante sorprendido at left
            d "'Lote S-14 — Uso exclusivo Ala Norte — Fundación Vesper'... Es el mismo nombre que mencionaste de Redcliff."

            show ruddy enojada at right
            r "Te lo dije. La misma gente que me encerró por defender a mi compañero está pagando las facturas secretas de este hospital."
            r "Si encontramos la llave maestra —o convencemos al Sr. Gonzales de que nos ayude— podemos abrir esa puerta y sacar la verdad a la luz."

            if "ruddy_pista_planta_alta" not in flags:
                $ flags.add("ruddy_pista_planta_alta")
                $ pistas_ala_norte += 1

            menu:
                "Guardar una etiqueta de envío como prueba":
                    show dante amable at left
                    d "Me llevo esta etiqueta despegada. Es prueba directa de que reciben suministros no declarados."
                    show ruddy sorprendida at right
                    r "Así me gusta, Dante. Ya no solo escuchas: también peleas."
                    $ mod_carino("ruddy", 5)
                    $ mod_stat("cordura", -2)
                "Dejar todo intacto para no alertar a Nathaly":
                    show dante neutral at left
                    d "No toquemos nada todavía o sabrán que estuvimos aquí. Memoricemos el número de lote."
                    show ruddy tensa at right
                    r "S-14. No se me va a olvidar."
                    $ mod_carino("ruddy", 3)
        else:
            show dante pensativo at left with dissolve
            show ruddy tensa at right with dissolve
            r "Ya retiraron el carrito del pasillo, pero el lote S-14 de la Fundación Vesper quedó registrado."
            d "Bajemos al corredor antes de que cambie la guardia, Ruddy."

        hide ruddy with dissolve
        hide dante with dissolve
        return


# -----------------------------------------------------------------------------
# FINALES DE RUDDY
# -----------------------------------------------------------------------------
label final_ruddy_bueno:

    $ hud_visible = False
    scene bg_pasillo with fade
    play music "audio/bgm_casa.ogg" fadein 1.5

    show dante amable at left with dissolve
    show ruddy sorprendida at right with dissolve

    "Las sirenas lejanas rompen por fin el silencio opresivo de San Judas. La puerta principal está abierta de par en par y el aire frío de la madrugada barre el olor a desinfectante antiguo que impregnaba cada corredor."
    "Con las etiquetas de la Fundación Vesper, las muestras intactas de los sedantes que Ruddy guardó bajo su colchón y tu testimonio médico respaldado por los registros de enfermería, la intervención judicial no tardó en llegar."
    "En la sala de guardia, la Hermana Nathaly guarda un silencio pétreo mientras los inspectores precintan los archivos del Ala Norte. Ya no hay campanas ni turnos de vigilancia que puedan retenerlas."

    show ruddy tensa at right
    r "No puedo creerlo... de verdad salimos de ahí. Respirar sin contar los pasos hasta la puerta se siente hasta raro."
    "Ruddy tiene los nudillos vendados y la respiración agitada, pero sus ojos brillan con una lucidez limpia, libre por primera vez de la niebla química, de las pesadillas repetidas y de las paredes blancas."

    show dante amable at left
    d "Se acabó, Ruddy. Nadie va a volver a encerrarte con un diagnóstico inventado. Y con los documentos que encontramos sobre la Fundación Vesper, tu caso en Redcliff y el de Mateo también se van a reabrir."

    show ruddy sorprendida at right
    "Se queda en silencio un segundo, mirando cómo el sol empieza a teñir de oro la carretera vacía y el vaho de vuestras respiraciones se mezcla en el aire helado. Luego te da un golpe suave en el hombro y entrelaza sus dedos con los tuyos."
    r "Oye, abrigo carmesí... me debes una carrera en el paseo marítimo. Y esta vez no hay horarios, ni campanas, ni nadie mirándonos desde una ventana."

    show dante amable at left
    d "Cuando quieras, campeona. Tenemos todo el camino por delante, y esta vez no pienso dejarte correr sola."

    "FINAL BUENO DE RUDDY — Carrera hacia la luz."
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return


label final_ruddy_tragico:

    $ hud_visible = False
    scene bg_habitaciones with fade
    play music "audio/bgm_consultorio.ogg" fadein 1.5

    show dante pensativo at left with dissolve
    show ruddy enojada at right, ddlc_deform with dissolve

    "Las luces del Pabellón B parpadean en rojo tenue, proyectando sombras alargadas que se quiebran en las esquinas. Cuando llegas corriendo a la habitación 3B, dos enfermeros ya sujetan las correas de la camilla mientras la Hermana Nathaly sostiene la jeringa cargada."
    $ txt_fin_tr = glitch_text("¡No me toquen! ¡Dante, diles que no estoy loca!", 3)
    r "[txt_fin_tr]"

    show dante sorprendido at left
    d "¡Esperen! ¡Yo soy su médico asignado, no firmé esa orden de sedación! ¡Suelten las correas ahora mismo!"

    "Pero nadie te escucha. Tu voz suena amortiguada, como si hablaras detrás de un cristal grueso que se niega a romperse, o como si el propio guion del hospital hubiera silenciado tu autoridad."
    "Ruddy forcejea hasta que sus muñecas sangran contra el cuero, mirándote con una mezcla desgarradora de rabia, incredulidad y súplica."
    show ruddy tensa at right, ddlc_glitch
    r "Me dijiste... que no ibas a dejar que me apagaran... Que ibas a pelear conmigo..."

    "El émbolo baja lentamente. En cuestión de segundos, la tensión que mantuvo en pie a Ruddy durante años abandona sus hombros. Su respiración se vuelve superficial, mecánica. Su mirada fiera se vuelve vacía, fija en el techo blanco, exactamente igual que la de las sombras silenciosas que deambulan por el pasillo."
    hide ruddy with dissolve

    show dante pensativo at left
    d "Ruddy... perdóname. Llegué demasiado tarde."
    "En la mesita de noche, la medalla de bronce de Redcliff cae al suelo con un tintineo metálico antes de que las luces de la habitación se apaguen por completo."

    "FINAL TRÁGICO DE RUDDY — Silencio en la pista."
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return
