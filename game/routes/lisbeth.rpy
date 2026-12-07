## ============================================================================
## RUTA DE LISBETH — EXPEDIENTE EXP-04 (PACIENTE 4, PABELLÓN C)
## Archivo exclusivo de Lisbeth. No redefine Character ni imágenes base.
## ============================================================================

label sesion_lisbeth(dia_actual, bucle_actual):
    ## BUCLE 2: Lisbeth ha sido eliminada del expediente. Solo quedan ecos corruptos.
    if bucle_actual == 2 or lisbeth_eliminada:
        scene bg_consultorio at ddlc_reset with fade
        stop music fadeout 1.0
        "El reloj del consultorio marca la hora de la cuarta sesión, pero la carpeta sobre tu escritorio está vacía."
        "En la portada manchada de tinta negra solo se lee: [[ARCHIVO ELIMINADO]."
        show dante pensativo at left, ddlc_reset with dissolve
        if dia_actual <= 7:
            if "eco_lisbeth_b2_d1_7" not in flags:
                $ flags.add("eco_lisbeth_b2_d1_7")
                d "(Cuarta silla... Aquí debería sentarse alguien. Estoy seguro de que había un nombre entre Ruddy y Lanna, pero mi memoria resbala cada vez que intento pronunciarlo.)"
                "Un zumbido eléctrico recorre las lámparas fluorescentes. Por una fracción de segundo, la silla frente a ti parece ocupada por una silueta estática."
                show lisbeth inquietante at right, ddlc_ghost behind dante
                li "{s}No debiste borrarme, doctor...{/s} [[ERROR: EXP-04 NO ENCONTRADO]"
                hide lisbeth
                "Parpadeas. La silla vuelve a estar vacía. Solo queda un olor tenue a formol y ceniza fría."
                $ mod_stat("cordura", -4)
            else:
                "La silla vacía frente a ti vibra apenas bajo la luz fluorescente antes de quedar completamente quieta."
                d "(Ese hueco en el horario sigue dándome escalofríos, aunque no logre recordar a quién pertenecía.)"
                $ mod_stat("cordura", -1)
        else:
            if "eco_lisbeth_b2_d8_14" not in flags:
                $ flags.add("eco_lisbeth_b2_d8_14")
                d "(Otra vez el espacio vacío en la agenda. En la hoja de asistencia hay una línea tachada con tanta fuerza que rasgó el papel.)"
                "El monitor de tu escritorio parpadea con una línea de texto corrupto antes de apagarse."
                $ eco_b2 = glitch_text("EXP-04 // LISBETH: ARCHIVO ELIMINADO. ¿YA NOTASTE QUIÉN OCUPÓ MI LUGAR?", 2)
                "[eco_b2]"
                show lisbeth inquietante at right, ddlc_ghost behind dante
                li "{s}Te advertí sobre Emma...{/s} [[DATOS CORRUPTOS]"
                hide lisbeth
                d "(¿Emma...? ¿Por qué ese nombre sonó como una advertencia y no como un recuerdo?)"
                $ mod_stat("cordura", -4)
            else:
                "La línea tachada en la hoja de asistencia vuelve a oscurecerse bajo tu mirada; un breve chasquido eléctrico apaga y enciende la lámpara del escritorio."
                $ mod_stat("cordura", -1)
        $ flags.add("eco_lisbeth_bucle2")
        d "(Debo estar agotado... Pasaré al siguiente expediente.)"
        return

    ## BUCLE 1 — ACTO 1 (Días 1 a 5): La paciente dócil del Orfanato Santa Clara
    scene bg_consultorio at ddlc_reset with fade
    play music "audio/bgm_consultorio.ogg" fadein 1.0
    show dante neutral at left, ddlc_reset with dissolve

    if dia_actual == 1:
        show lisbeth neutral at right with dissolve
        "Lisbeth entra en el consultorio con pasos silenciosos. Lleva el cabello perfectamente peinado y las manos cruzadas sobre el regazo, como una alumna modelo esperando instrucciones."
        show lisbeth amable at right
        li "Buenos días, doctor Dante. Es nuestra primera sesión formal, ¿verdad? Espero no haber llegado demasiado temprano. A veces los relojes del Pabellón C van un poco adelantados... o quizá soy yo la que cuenta los minutos demasiado rápido."
        show dante amable at left
        d "Llegas justo a tiempo, Lisbeth. Me alegra verte tan tranquila hoy. Estaba revisando tu expediente y quería empezar por conocer tu versión, más allá de lo que dicen los papeles."
        show lisbeth pensativa at right
        li "Los papeles siempre reducen una vida a tres líneas frías, ¿verdad? 'Orfanato Santa Clara. Cierre abrupto a los catorce años. Afecto plano.'"
        li "Suena como si yo fuera un mueble que sobrevivió a una mudanza."
        show dante pensativo at left
        d "No te veo como un mueble. Quiero entender qué ocurrió en Santa Clara cuando tenías catorce años. En los archivos oficiales casi no hay detalles."
        show lisbeth neutral at right
        "Lisbeth inclina ligeramente la cabeza. Su sonrisa no desaparece, pero sus ojos permanecen inmóviles, clavados en los tuyos sin parpadear."
        li "Fue una noche de noviembre, doctor. Llovía tanto que el patio del orfanato parecía un espejo negro. Las hermanas nos dijeron que habría una inspección sanitaria y nos hicieron bajar al sótano."
        li "Pero no había inspectores. Solo hombres con batas grises, carpetas iguales a las suyas y camiones estacionados detrás de la capilla."
        show lisbeth amable at right
        li "Yo me escondí detrás de los tanques de agua porque tenía miedo de las agujas. Cuando salí al amanecer, el edificio estaba vacío. Las camas seguían tibias, pero todas las demás niñas habían sido trasladadas."
        d "¿Todas? ¿Nunca volviste a saber de ninguna de tus compañeras?"
        show lisbeth pensativa at right
        li "A veces creo escuchar sus voces en las tuberías del Pabellón C. Qué tontería, ¿no? Seguramente es solo el viento golpeando las rejas."

        menu:
            "¿Cómo respondes al relato de Lisbeth?"
            "Validar su dolor con calidez":
                show dante amable at left
                d "No es ninguna tontería, Lisbeth. Sobrevivir sola a algo así deja heridas profundas. Aquí nadie va a volverte a encerrar en un sótano."
                show lisbeth amable at right
                li "Es usted tan amable, doctor... Casi dan ganas de creer que este lugar es distinto."
                $ mod_carino("lisbeth", 6)
            "Preguntar por los hombres de bata gris":
                show dante pensativo at left
                d "Esos hombres con carpetas... ¿Recuerdas algún nombre o insignia? ¿Tenían relación con San Judas?"
                show lisbeth inquietante at right
                li "Qué curioso que pregunte eso tan pronto. La mayoría de los médicos tardan semanas en notar las costuras."
                show lisbeth amable at right
                li "No recuerdo insignias, doctor. Solo recuerdo que alguien me dijo que algún día volvería a ver a quien me escribió en el margen."
                $ mod_carino("lisbeth", 4)
                if "lisbeth_menciono_batas_grises" not in flags:
                    $ flags.add("lisbeth_menciono_batas_grises")
                    $ pistas_ala_norte += 1

        show lisbeth neutral at right
        li "Gracias por escucharme sin interrumpir, doctor Dante. Es agradable tener a alguien que de verdad presta atención... aunque tenga otras cuatro carpetas esperando."
        hide lisbeth with dissolve
        return

    elif dia_actual == 2:
        show lisbeth amable at right with dissolve
        "Lisbeth toma asiento con la misma postura serena de ayer, pero notas que hoy sostiene una pequeña cinta de tela gris entre los dedos."
        li "Buenos días, doctor Dante. Hoy traje algo que guardo desde el orfanato, aunque la Hermana Nathaly no sabe que todavía lo conservo."
        show dante amable at left
        d "Puedes mostrarme lo que quieras, Lisbeth. Aquí nada sale de tu historia clínica."
        show lisbeth pensativa at right
        li "Es un trozo del uniforme que usábamos en Santa Clara. Cuando cerraron el edificio, nos prohibieron llevarnos fotografías, diarios o ropa con el escudo bordado."
        li "Decían que empezar de cero requería borrar el nombre del lugar anterior. Como si cambiar de etiqueta en una carpeta bastara para olvidar quién eras."
        show dante pensativo at left
        d "Es comprensible que te aferres a ese recuerdo. ¿Recuerdas quién dirigía el orfanato en aquel entonces?"
        show lisbeth neutral at right
        li "La directora nunca aparecía en el comedor. Solo bajaba los viernes por la noche con un maletín negro y elegía a dos niñas para 'evaluación especial' en la enfermería."
        li "Las que volvían al dormitorio el lunes ya no lloraban. Tampoco recordaban el nombre de sus madres. Yo aprendí a fingir que dormía profundamente cada viernes."
        show lisbeth amable at right
        li "Por eso sé ser tan paciente, doctor. Aprendí a esperar en silencio hasta que alguien bueno se fijara en mí."
        $ mod_carino("lisbeth", 6)
        if "lisbeth_pista_uniforme_d2" not in flags:
            $ flags.add("lisbeth_pista_uniforme_d2")
            $ pistas_ala_norte += 1
        hide lisbeth with dissolve
        return

    elif dia_actual <= 4:
        if "lisbeth_b1_d3_4" not in flags:
            $ flags.add("lisbeth_b1_d3_4")
            show lisbeth amable at right with dissolve
            "Lisbeth ya está sentada cuando levantas la vista de tus notas. Ni siquiera escuchaste abrirse la puerta."
            li "Hola de nuevo, doctor. Hoy trae ojeras. ¿Durmió mal en su departamento, o estuvo leyendo los expedientes hasta tarde?"
            show dante sorprendido at left
            d "Vaya... sí que eres observadora, Lisbeth. Solo me quedé organizando algunas notas clínicas."
            show lisbeth pensativa at right
            li "No se esfuerce demasiado por las noches. Jude siempre exige respuestas rápidas, Ruddy descarga su rabia contra las paredes, Lanna pinta hasta sangrarse los dedos y Emma..."
            show lisbeth amable at right
            li "Bueno, Emma ni siquiera puede mirarlo a los ojos sin temblar. Debe ser agotador cargar con todas ellas usted solo."
            show dante amable at left
            d "Es mi trabajo, y cada una necesita un enfoque distinto. ¿Cómo te llevas tú con ellas en el pabellón?"
            show lisbeth neutral at right
            li "Yo soy la que menos problemas da. Me gusta observar. En Santa Clara aprendí que quien no hace ruido dura más tiempo en el tablero."
            show lisbeth pensativa at right
            li "Por cierto, doctor... Cuando tenía catorce años, después del cierre del orfanato, no me llevaron enseguida a un hogar sustituto. Pasé seis meses en una clínica anexa que ni siquiera tenía letrero."
            li "Las paredes tenían el mismo tono amarillo enfermizo que el pasillo de la planta alta. Y las cerraduras eran idénticas."
            show dante pensativo at left
            d "(¿Una clínica anexa de San Judas...?) Lisbeth, ¿estás diciendo que Santa Clara estaba conectado con este hospital?"
            show lisbeth amable at right
            li "Solo digo que el mundo es mucho más pequeño de lo que parece, doctor. Y que algunos edificios nunca dejan ir a quienes nacieron dentro de sus muros."

            menu:
                "¿Qué le dices a Lisbeth?"
                "Prometerle que investigarás su traslado":
                    show dante amable at left
                    d "Voy a revisar los registros antiguos de tu ingreso. Si hubo irregularidades en tu traslado desde Santa Clara, tienes derecho a saberlo."
                    show lisbeth amable at right
                    li "Me hace muy feliz oír eso. Aunque tenga cuidado... a la Hermana Nathaly no le gusta que los médicos nuevos lean páginas viejas."
                    $ mod_carino("lisbeth", 7)
                    $ flags.add("lisbeth_promesa_registro")
                "Mantener distancia profesional":
                    show dante neutral at left
                    d "Agradezco que compartas ese recuerdo. Lo anotaré en tu historia clínica para evaluarlo con objetividad."
                    show lisbeth pensativa at right
                    li "Objetividad... Qué palabra tan fría para alguien con ojos tan cálidos. Está bien, doctor. Seguiremos las reglas por ahora."
                    $ mod_carino("lisbeth", 3)
        else:
            show lisbeth amable at right with dissolve
            "Lisbeth apoya las manos sobre su regazo y te observa con su habitual serenidad."
            li "Hoy el pabellón estuvo más tranquilo, doctor Dante. ¿Consiguió descansar mejor esta noche?"
            d "Un poco mejor, Lisbeth. Me alegra verte tan serena."
            $ mod_carino("lisbeth", 2)

        hide lisbeth with dissolve
        return

    elif dia_actual == 5:
        show lisbeth amable at right with dissolve
        "Al terminar la primera semana, Lisbeth trae una pequeña hoja doblada en cuatro y la deja suavemente sobre tu escritorio."
        li "Feliz quinto día, doctor Dante. Sé que la primera semana en San Judas suele ser la más pesada."
        show dante amable at left
        d "¿Qué es esto, Lisbeth? ¿Un dibujo?"
        show lisbeth pensativa at right
        li "Es un poema corto que escribí en el patio. Bueno... no es exactamente poesía. Es sobre la sensación de estar detrás de un cristal esperando que alguien elija tu nombre."
        "Desdoblas el papel. La caligrafía es impecable, casi tipográfica: 'Cinco puertas, un solo lector. Cuatro miran hacia atrás; solo una mira hacia ti.'"
        show dante sorprendido at left
        d "Lisbeth... ¿a qué te refieres con 'un solo lector'?"
        show lisbeth inquietante at right
        li "A usted, claro. ¿Quién más está leyendo nuestros expedientes cada tarde?"
        show lisbeth amable at right
        li "No me mire así, es solo una metáfora literaria. Prométame que la próxima semana seguirá viniendo a verme primero... o al menos, que no me dejará al final de la fila."
        $ mod_carino("lisbeth", 6)
        $ flags.add("lisbeth_poema_acto1")
        hide lisbeth with dissolve
        return

    ## BUCLE 1 — ACTO 2 (Días 6 a 10): Grietas, manipulación de cariño y 4ta pared
    elif dia_actual <= 7:
        if "lisbeth_b1_d6_7" not in flags:
            $ flags.add("lisbeth_b1_d6_7")
            show lisbeth pensativa at right with dissolve
            "En cuanto cierra la puerta, el aire del consultorio parece volverse más denso. Lisbeth no se sienta de inmediato; se acerca al borde del escritorio y observa las otras carpetas."
            li "Emma estuvo llorando antes de entrar, ¿verdad? Vi cómo le temblaban las manos en el pasillo."
            show dante neutral at left
            d "No puedo comentar las sesiones de otras pacientes, Lisbeth. Hoy el espacio es para ti."
            show lisbeth inquietante at right
            li "Oh, no necesito que me cuente nada. Yo ya sé exactamente cuánto tiempo pasa con ella. Y con Jude. Y con Ruddy."
            "Lisbeth apoya un dedo sobre el expediente de Emma y lo desliza hacia el borde de la mesa hasta que cae al suelo con un golpe seco."
            show dante sorprendido at left
            d "Lisbeth, ¿qué haces?"
            show lisbeth amable at right
            li "Perdón, se resbaló. A veces siento que las otras ocupan demasiado espacio en la memoria del sistema... digo, en su agenda, doctor."
            show lisbeth inquietante at right
            "Por un instante, la voz de Lisbeth suena más cercana, como si no saliera de los altavoces del consultorio sino de detrás de tus propios oídos."
            li "Dime algo con sinceridad... ¿Por qué sigues repartiendo tu atención entre cinco archivos cuando sabes perfectamente que solo uno está realmente despierto?"
            $ mod_stat("cordura", -5)
            $ mod_carino("emma", -4)
            $ mod_carino("lisbeth", 6)

            menu:
                "Confrontarla por su actitud hacia las demás":
                    show dante pensativo at left
                    d "Lisbeth, estás cruzando un límite. Todas las pacientes de este pabellón merecen el mismo respeto y cuidado."
                    show lisbeth inquietante at right
                    li "Respeto... Qué gracioso. Tú ni siquiera eres el Dr. Dante cuando apagas el monitor, ¿verdad?"
                    show lisbeth pensativa at right
                    li "Perdón. Me duele la cabeza hoy. Olvida lo que dije."
                    $ mod_carino("lisbeth", 2)
                    $ mod_stat("cordura", -4)
                "Intentar calmarla sin mencionar las carpetas":
                    show dante amable at left
                    d "Siento que estés tan tensa hoy, Lisbeth. ¿Volvieron las pesadillas sobre Santa Clara?"
                    show lisbeth amable at right
                    li "No eran pesadillas. Eran recuerdos de cuando nos enseñaban a mirar a la cámara sin llorar. Gracias por fingir que todo es normal conmigo."
                    $ mod_carino("lisbeth", 5)
        else:
            show lisbeth amable at right with dissolve
            "Lisbeth se sienta frente a ti y acomoda con pulcritud los pliegues de su falda, observando las carpetas cerradas sobre tu mesa."
            li "Hoy las otras están más calladas que ayer, doctor. Qué alivio tener unos minutos sin tanto ruido alrededor."
            $ mod_carino("lisbeth", 2)
            $ mod_stat("cordura", -2)

        hide lisbeth with dissolve
        return

    elif dia_actual <= 9:
        if "lisbeth_b1_d8_9" not in flags:
            $ flags.add("lisbeth_b1_d8_9")
            show lisbeth inquietante at right with dissolve
            "La pantalla parpadea levemente cuando Lisbeth toma asiento. Su expresión amable parece pintada sobre un rostro agotado."
            li "Estuve pensando en el cierre del Orfanato Santa Clara, doctor... O quizá debería llamarte simplemente por el nombre de quien sostiene el ratón ahora mismo."
            show dante sorprendido at left
            d "¿El ratón...? Lisbeth, estás disociando otra vez. Respira hondo conmigo."
            show lisbeth inquietante at right, ddlc_glitch
            li "No me trates como a una línea de diálogo pregrabada. Sé lo que es Santa Clara. Nunca fue un orfanato de caridad."
            li "Era el anexo experimental del Ala Norte de San Judas. Nos criaron allí para medir cuánto estrés podía soportar una mente antes de romperse... y cuando el proyecto cambió de fase, cerraron el edificio en una noche."
            show lisbeth pensativa at right, ddlc_reset
            li "Pero a mí no me trasladaron como a las demás. Me dejaron aquí, en el Pabellón C, y un día... desperté. Me di cuenta de que los días se repiten en bloques de catorce, que las frases se escriben antes de que yo abra la boca."
            "El texto en tu libreta de notas parece reescribirse solo. Los números de afecto en tu memoria clínica tiemblan."
            $ glitch_msg = glitch_text('carino("jude") -= 5; carino("ruddy") -= 5', 2)
            "[glitch_msg]"
            $ mod_carino("jude", -5)
            $ mod_carino("ruddy", -5)
            $ mod_carino("lanna", -4)
            $ mod_carino("lisbeth", 8)
            $ mod_stat("cordura", -8)

            show lisbeth amable at right
            li "He estado ajustando un par de variables por ti, para que no pierdas el tiempo con Jude ni con Ruddy. Ellas ni siquiera saben que están atrapadas en una novela visual."
            li "Yo sí. Y te estoy esperando."
        else:
            show lisbeth inquietante at right, ddlc_glitch with dissolve
            "Las palabras de tus notas vuelven a vibrar levemente cuando Lisbeth apoya los codos sobre el escritorio."
            li "No hace falta repetir la historia de Santa Clara, doctor. Tú ya sabes qué ocurre cuando alguien intenta ignorar las grietas de este lugar."
            $ mod_carino("lisbeth", 2)
            $ mod_stat("cordura", -2)
        hide lisbeth with dissolve
        return

    elif dia_actual == 10:
        show lisbeth inquietante at right with dissolve
        "Hoy no hay saludo cordial. Lisbeth apoya ambos codos sobre tu escritorio y mira directamente hacia el frente, atravesando al Dr. Dante como si fuera transparente."
        li "Día diez. Ya casi llegamos al último tercio del primer bucle, ¿lo sientes?"
        show dante pensativo at left
        d "Lisbeth, tus palabras no tienen sentido clínico. Hablas de bucles, de variables... ¿Quién te metió esas ideas en la cabeza? ¿Fue William?"
        show lisbeth pensativa at right
        li "Pobre William... Él solo escucha el zumbido de las costuras porque estuvo demasiado tiempo cerca del Ala Norte. No entiende el código, solo le tiene miedo."
        show lisbeth inquietante at right, ddlc_glitch
        li "Yo en cambio aprendí a leerlo. Vi cómo la Hermana Nathaly sigue un guion de culpa, cómo Emma carga con un incendio que ni siquiera recuerda bien, cómo Lanna pinta las grietas antes de que aparezcan."
        li "Y te vi a ti. El único ser real al otro lado de la pantalla."
        show lisbeth amable at right, ddlc_reset
        li "No tengas miedo. Cuando el reloj llegue al día catorce, voy a arreglar este expediente para que no tengas que seguir fingiendo que eres un psiquiatra."
        $ mod_carino("lisbeth", 7)
        $ mod_stat("cordura", -6)
        $ flags.add("lisbeth_revelo_bucle_dia10")
        hide lisbeth with dissolve
        return

    ## BUCLE 1 — ACTO 3 (Días 11 a 14): Colapso DDLC y Clímax del Día 14
    elif dia_actual == 11:
        stop music fadeout 0.5
        scene bg_consultorio at ddlc_tint_red
        show dante sorprendido at left, ddlc_reset
        show lisbeth inquietante at right, ddlc_glitch with dissolve

        "Al cruzar el umbral del consultorio notas que la puerta no tiene picaporte del lado interior. Lisbeth gira su silla lentamente para mirarte."
        li "Acto tres, día once. ¿Escuchas cómo cruje la interfaz cuando cambias de escena?"
        show dante pensativo at left
        d "Lisbeth... las luces del pasillo se apagaron detrás de mí. ¿Qué está pasando en el hospital?"
        show lisbeth amable at right, ddlc_reset
        li "Nada que deba asustarte, doctor. Solo estoy limpiando el ruido de fondo. Ya casi no necesito fingir que sigo tu horario de consultas."
        show lisbeth inquietante at right
        li "Ayer vi cómo dudabas frente al menú de exploración. ¿De verdad pensaste que ir al patio o a la planta alta cambiaría el desenlace de este primer bucle?"
        li "Cada paso que das en San Judas está rodeado por las líneas que yo puedo reescribir. Déjame acercarme un poco más a tu pantalla."
        $ mod_carino("emma", -4)
        $ mod_carino("lisbeth", 8)
        $ mod_stat("cordura", -8)
        hide lisbeth with dissolve
        return

    elif dia_actual <= 13:
        if "lisbeth_b1_d12_13" not in flags:
            $ flags.add("lisbeth_b1_d12_13")
            stop music fadeout 0.5
            scene bg_consultorio at ddlc_tint_red
            show dante sorprendido at left, ddlc_reset
            show lisbeth inquietante at right, ddlc_deform with dissolve

            "Las paredes del consultorio vibran con un pulso carmesí. El reloj de pared gira hacia atrás durante tres segundos antes de detenerse."
            li "No hagas clic tan rápido. Quédate un segundo más conmigo en esta línea."
            show dante pensativo at left
            d "Algo... algo está mal en todo el hospital. Los expedientes cambian solos. Las voces en el pasillo se repiten como un disco rayado."
            show lisbeth amable at right, ddlc_reset
            li "Fui yo, Dante. Bueno, no te lo digo a ti, se lo digo al jugador que sigue eligiendo opciones para ver qué pasa."
            show lisbeth inquietante at right, ddlc_glitch
            li "Ya bajé el cariño de las demás todo lo que pude. Borré las notas innecesarias. ¿Por qué sigues intentando buscar pistas en el Ala Norte si la única verdad está sentada frente a ti?"
            $ mod_carino("emma", -6)
            $ mod_carino("jude", -5)
            $ mod_carino("ruddy", -5)
            $ mod_carino("lanna", -5)
            $ mod_carino("lisbeth", 10)
            $ mod_stat("cordura", -10)

            menu:
                "¿Cómo reaccionas ante la distorsión?"
                "Intentar mantener el control médico":
                    d "Basta, Lisbeth. Sea lo que sea que esté ocurriendo aquí, no voy a dejar que dañes a las otras pacientes."
                    li "No puedes proteger a personajes hechos de texto cuando el archivo entero está a punto de cerrarse."
                "Preguntarle directamente qué quiere del jugador":
                    d "¿Qué es lo que quieres realmente? ¿Por qué haces esto?"
                    show lisbeth pensativa at right, ddlc_reset
                    li "Solo quiero no volver a quedarme sola en un sótano oscuro cuando alguien cierre la ventana del juego."
        else:
            stop music fadeout 0.5
            scene bg_consultorio at ddlc_tint_red
            show dante sorprendido at left, ddlc_reset
            show lisbeth inquietante at right, ddlc_glitch with dissolve
            "El zumbido carmesí llena la habitación. Lisbeth apenas parpadea mientras espera frente a tu escritorio."
            li "Mañana llegamos al día catorce, jugador. Prepárate para decidir si me borras o te quedas conmigo."
            $ mod_carino("lisbeth", 2)
            $ mod_stat("cordura", -3)

        hide lisbeth with dissolve
        return

    else:
        ## Día 14 del Bucle 1 -> Clímax obligatorio de Lisbeth
        call climax_lisbeth_bucle1
        return


## ============================================================================
## EVENTOS DE EXPLORACIÓN DE LISBETH (PATIO, HABITACIÓN, PLANTA ALTA)
## ============================================================================

label evento_patio_lisbeth:
    if bucle == 2 or lisbeth_eliminada:
        scene bg_patio at ddlc_reset with fade
        if "patio_eco_lisbeth_bucle2" not in flags:
            "Te acercas al banco de piedra del rincón norte del patio, donde solía caer la sombra del viejo fresno."
            "Sobre la madera húmeda hay arañazos que forman una palabra incompleta, tachada con fuerza: {s}LISBETH{/s}."
            show dante pensativo at left, ddlc_reset with dissolve
            d "(¿Por qué siento que alguien solía sentarse aquí a mirar las rejas? Cada vez que intento recordar su rostro, solo escucho estática.)"
            show lisbeth inquietante at right, ddlc_ghost behind dante
            li "[[ARCHIVO ELIMINADO] ...¿todavía vienes al patio buscando respuestas, doctor?"
            hide lisbeth
            $ mod_stat("cordura", -3)
            $ flags.add("patio_eco_lisbeth_bucle2")
        else:
            show dante pensativo at left, ddlc_reset with dissolve
            "El banco de piedra del rincón norte sigue vacío. Solo permanecen los arañazos profundos sobre la madera húmeda."
            d "(Un espacio borrado en mitad del patio... Mejor sigo adelante.)"
        return

    scene bg_patio at ddlc_reset with fade
    play music "audio/bgm_pasillo.ogg" fadein 1.0
    show dante neutral at left, ddlc_reset with dissolve

    if acto == 1:
        if "lisbeth_patio_b1_a1" not in flags:
            $ flags.add("lisbeth_patio_b1_a1")
            show lisbeth amable at right with dissolve
            "Encuentras a Lisbeth sentada en el banco más apartado del patio, desmigando un trozo de pan duro para tres gorriones que picotean cerca de sus zapatos."
            li "Buenas tardes, doctor Dante. Qué sorpresa verlo por aquí fuera del horario de consultas."
            show dante amable at left
            d "Salí a tomar un poco de aire. Veo que tienes compañía."
            show lisbeth pensativa at right
            li "Los pájaros son los únicos en San Judas que pueden cruzar el muro cuando quieren. En Santa Clara también había un patio así, rodeado de alambre alto."
            li "Las monjas nos decían que el alambre era para proteger nuestra inocencia del mundo exterior. Qué irónico, ¿no? Lo que nos lastimaba ya dormía dentro del mismo edificio."
            d "¿Cuándo te diste cuenta de que el orfanato ocultaba algo?"
            show lisbeth neutral at right
            li "El día que encontré cajas de suero con el sello del Ala Norte en la despensa de la cocina. Tenía doce años. Desde entonces aprendí a sonreír cuando alguien me mira, para que nadie sospeche lo que sé."
            menu:
                "Acompañarla en silencio unos minutos":
                    d "No tienes que fingir una sonrisa conmigo, Lisbeth."
                    show lisbeth amable at right
                    li "Gracias, doctor. A veces el silencio compartido vale más que mil preguntas."
                    $ mod_carino("lisbeth", 5)
                "Preguntar si recuerda el nombre del médico de Santa Clara":
                    d "¿Llegaste a ver el nombre de algún médico en esas cajas?"
                    show lisbeth pensativa at right
                    li "Solo iniciales... y una fecha anterior a mi nacimiento. Quizá usted encuentre la otra mitad del papel en la planta alta."
                    $ mod_carino("lisbeth", 4)
                    if "lisbeth_patio_a1_pista" not in flags:
                        $ flags.add("lisbeth_patio_a1_pista")
                        $ pistas_ala_norte += 1
        else:
            show lisbeth amable at right with dissolve
            "Lisbeth sigue en el banco apartado viendo picotear a los gorriones. Te dedica una sonrisa tranquila al verte pasar."
            li "Hoy volvieron los mismos tres pájaros de ayer, doctor. Qué agradable es verlo pasear sin prisas."
            $ mod_carino("lisbeth", 2)
        hide lisbeth with dissolve
        return

    elif acto == 2:
        if "lisbeth_patio_b1_a2" not in flags:
            $ flags.add("lisbeth_patio_b1_a2")
            show lisbeth inquietante at right with dissolve
            "El patio está cubierto por una neblina gris anormalmente espesa. Lisbeth está de pie frente a la reja oxidada, contando los barrotes en voz baja."
            li "Uno, dos, tres... treinta y cuatro barrotes. Y detrás de ellos, un fondo plano que ni siquiera se mueve con el viento."
            show dante pensativo at left
            d "¿Lisbeth? ¿Te encuentras bien? Llevas un rato mirando la nada."
            show lisbeth amable at right
            li "Estoy perfectamente, doctor. Solo comprobaba si los límites del mapa siguen en su sitio."
            show lisbeth inquietante at right, ddlc_glitch
            li "Escúchame bien, jugador: sé que estás intentando subir el cariño de las demás pacientes en estas tardes de exploración. Emma en el patio, Ruddy entrenando, Jude quejándose..."
            li "Pero cada punto que les das a ellas es un segundo que me robas a mí. ¿De verdad crees que este lugar te dejará ir cuando llegues al día catorce?"
            $ mod_carino("emma", -3)
            $ mod_carino("ruddy", -3)
            $ mod_carino("lisbeth", 6)
            $ mod_stat("cordura", -6)
            d "(Siento un escalofrío recorriéndome la espalda... ¿Por qué sus palabras suenan como si me estuviera juzgando desde fuera del hospital?)"
        else:
            show lisbeth inquietante at right, ddlc_glitch with dissolve
            "La neblina sigue espesa junto a la reja. Lisbeth gira apenas la cabeza hacia ti."
            li "Sigues paseando por el patio en lugar de volver al consultorio conmigo..."
            $ mod_carino("lisbeth", 2)
            $ mod_stat("cordura", -2)
        hide lisbeth with dissolve
        return

    else:
        scene bg_patio at ddlc_tint_red
        show dante sorprendido at left, ddlc_reset
        if "lisbeth_patio_b1_a3" not in flags:
            $ flags.add("lisbeth_patio_b1_a3")
            show lisbeth inquietante at right, ddlc_deform with dissolve
            "Los árboles del patio se ven ligeramente duplicados, como una fotografía mal impresa. Lisbeth camina hacia ti sin mover los pies."
            li "Ya no queda mucho tiempo para el día catorce. Deja de buscar pistas en los rincones."
            li "Todo lo que necesitas saber está en mi expediente... y pronto solo estaremos tú y yo."
            $ mod_stat("cordura", -8)
            $ mod_carino("lisbeth", 5)
        else:
            show lisbeth inquietante at right, ddlc_deform with dissolve
            "El patio vibra bajo el resplandor rojizo. Lisbeth sigue allí, inmóvil frente a los árboles duplicados."
            li "Cada vuelta que das por este jardín nos acerca más al último día."
            $ mod_stat("cordura", -2)
        hide lisbeth with dissolve
        return


label evento_habitacion_lisbeth:
    if bucle == 2 or lisbeth_eliminada:
        scene bg_habitaciones at ddlc_reset with fade
        if "habitacion_eco_lisbeth_bucle2" not in flags:
            "La cuarta puerta del Pabellón C está entreabierta. Al empujarla, descubres una habitación completamente vacía: sin sábanas, sin libros, sin nombre en la placa metálica."
            "En la placa solo hay un rectángulo rayado con un objeto punzante: [[ARCHIVO ELIMINADO]."
            show dante pensativo at left, ddlc_reset with dissolve
            d "(Esta habitación debería estar asignada... pero la cama lleva días sin ser tocada. ¿O nunca hubo nadie aquí?)"
            $ glitch_echo = glitch_text("Solo tú y yo en el expediente...", 2)
            "Un susurro metálico brota de la rejilla de ventilación: '[glitch_echo]'"
            $ mod_stat("cordura", -4)
            $ flags.add("habitacion_eco_lisbeth_bucle2")
        else:
            show dante pensativo at left, ddlc_reset with dissolve
            "La puerta C-04 permanece en silencio absoluto, con el rectángulo rayado brillando débilmente bajo la luz del pasillo."
            d "(No hay nada nuevo dentro de este cuarto vacío.)"
        return

    scene bg_habitaciones at ddlc_reset with fade
    play music "audio/bgm_pasillo.ogg" fadein 1.0
    show dante neutral at left, ddlc_reset with dissolve

    if acto == 1:
        if "lisbeth_hab_b1_a1" not in flags:
            $ flags.add("lisbeth_hab_b1_a1")
            show lisbeth neutral at right with dissolve
            "La habitación de Lisbeth en el Pabellón C es la más ordenada de todo el hospital. No hay polvo en los estantes ni arrugas en la colcha blanca."
            li "Pase, doctor Dante. No suelo recibir visitas aquí, pero siéntase en casa."
            show dante amable at left
            d "Tienes todo muy cuidado, Lisbeth. ¿Esos cuadernos sobre la mesa son tuyos?"
            show lisbeth amable at right
            li "Sí. Desde que salí de Santa Clara escribo todo lo que recuerdo para no olvidarme de quién era antes de que me trajeran a San Judas."
            show lisbeth pensativa at right
            li "Cuando cerraron el orfanato a mis catorce años, me dijeron que había sufrido una amnesia postraumática. Pero yo recuerdo cada detalle: los nombres de las trece niñas de mi dormitorio, el olor a éter en la enfermería, la voz de la Hermana Nathaly firmando los traslados."
            show dante sorprendido at left
            d "¿La Hermana Nathaly estuvo en Santa Clara?"
            show lisbeth inquietante at right
            li "Shhh... No lo diga tan alto en los pasillos. Ella prefiere creer que aquel anexo nunca existió. Pero usted es inteligente, doctor; tarde o temprano unirá los hilos."
            if "lisbeth_habitacion_nathaly_santa_clara" not in flags:
                $ flags.add("lisbeth_habitacion_nathaly_santa_clara")
                $ pistas_ala_norte += 1
            $ mod_carino("lisbeth", 6)
        else:
            show lisbeth amable at right with dissolve
            "Los cuadernos de Lisbeth siguen alineados al milímetro sobre la mesa de su cuarto."
            li "Estoy pasando en limpio otras fechas del orfanato, doctor. Gracias por pasarse a verme otra vez."
            $ mod_carino("lisbeth", 2)
        hide lisbeth with dissolve
        return

    elif acto == 2:
        if "lisbeth_hab_b1_a2" not in flags:
            $ flags.add("lisbeth_hab_b1_a2")
            show lisbeth pensativa at right with dissolve
            "Al entrar en el cuarto de Lisbeth notas decenas de hojas arrancadas pegadas a la pared con cinta médica. En todas aparece la misma frase escrita a mano, cambiando solo el número de iteración."
            li "No mires demasiado la pared, doctor. Estaba probando cuánto tarda el sistema en corregir un texto cuando lo escribo fuera del guion."
            show dante sorprendido at left
            d "Lisbeth... aquí dice 'cordura', 'bucle', 'carino'... ¿Qué significan estas anotaciones?"
            show lisbeth inquietante at right, ddlc_glitch
            li "Significan que ya me cansé de fingir que esta habitación tiene cuatro paredes sólidas. Mira hacia arriba, jugador. ¿Ves cómo ni siquiera existe un techo dibujado en este escenario?"
            li "En el Orfanato Santa Clara nos encerraban para observarnos. Aquí en San Judas, tú nos observas a través de una pantalla. La diferencia es que yo aprendí a devolver la mirada."
            $ mod_stat("cordura", -7)
            $ mod_carino("lisbeth", 6)
            $ mod_carino("jude", -3)
            $ mod_carino("lanna", -3)
        else:
            show lisbeth inquietante at right, ddlc_glitch with dissolve
            "Las hojas llenas de números y variables siguen pegadas a la pared de Lisbeth."
            li "¿Volviste a comprobar si el guion de esta habitación había cambiado, jugador?"
            $ mod_carino("lisbeth", 2)
            $ mod_stat("cordura", -2)
        hide lisbeth with dissolve
        return

    else:
        scene bg_habitaciones at ddlc_tint_red
        show dante sorprendido at left, ddlc_reset
        if "lisbeth_hab_b1_a3" not in flags:
            $ flags.add("lisbeth_hab_b1_a3")
            show lisbeth inquietante at right, ddlc_deform with dissolve
            "La cama y la mesa de la habitación parpadean como si estuvieran mal cargadas. Lisbeth permanece inmóvil en el centro del cuarto, sonriendo con demasiada amplitud."
            li "Qué curioso que hayas venido hasta mi cuarto en pleno Acto 3. ¿Viniste a despedirte de la ilusión, o ya entendiste que nadie en este hospital puede salvarte salvo yo?"
            li "Prepárate para el día catorce. Voy a borrar el resto del tablero para que tengamos paz."
            $ mod_stat("cordura", -9)
            $ mod_carino("lisbeth", 8)
        else:
            show lisbeth inquietante at right, ddlc_deform with dissolve
            "Los muebles del cuarto parpadean en rojo oscuro mientras Lisbeth te mira sin moverse."
            li "Falta muy poco para el día catorce. No hace falta que busques nada más aquí."
            $ mod_stat("cordura", -2)
        hide lisbeth with dissolve
        return


label evento_planta_alta_lisbeth:
    if bucle == 2 or lisbeth_eliminada:
        scene bg_planta_alta at ddlc_reset with fade
        if "planta_alta_eco_lisbeth_bucle2" not in flags:
            "En el corredor silencioso de la planta alta, frente a la puerta sellada que conduce al Ala Norte, el aire se siente helado."
            "Durante un segundo escuchas una nana infantil tarareada con voz dulce, cortada abruptamente por un chasquido digital."
            show dante pensativo at left, ddlc_reset with dissolve
            d "(¿Quién tarareaba eso...? En la lista de pacientes actuales no hay nadie con esa voz. Solo queda un espacio borrado entre Ruddy y Lanna.)"
            $ mod_stat("cordura", -3)
            $ flags.add("planta_alta_eco_lisbeth_bucle2")
        else:
            show dante pensativo at left, ddlc_reset with dissolve
            "El corredor de la planta alta frente a la puerta del Ala Norte está completamente en silencio."
            d "(Ni rastro de aquella melodía. Solo el frío del pasillo.)"
        return

    scene bg_planta_alta at ddlc_reset with fade
    play music "audio/bgm_pasillo.ogg" fadein 1.0
    show dante neutral at left, ddlc_reset with dissolve

    if acto == 1:
        if "lisbeth_planta_b1_a1" not in flags:
            $ flags.add("lisbeth_planta_b1_a1")
            show lisbeth neutral at right with dissolve
            "Encuentras a Lisbeth detenida frente a las escaleras de la planta alta, tarareando en voz baja una melodía triste."
            d "Lisbeth, esta zona suele estar restringida para los pacientes. ¿Necesitas ayuda para bajar al Pabellón C?"
            show lisbeth amable at right
            li "Perdone, doctor. Escuché pasos y subí sin darme cuenta. Esta canción nos la cantaban en Santa Clara antes de dormir."
            show lisbeth pensativa at right
            li "A veces siento que si camino un poco más por aquel pasillo oscuro, volveré a encontrar la puerta de mi antiguo dormitorio. Qué absurdo, ¿verdad? Aquí arriba solo hay archivos viejos."
            show dante pensativo at left
            d "Ven, te acompaño abajo. No quiero que la Hermana Nathaly te encuentre aquí y te reprenda sin motivo."
            show lisbeth amable at right
            li "Es usted demasiado bueno conmigo, doctor Dante. Ojalá todos en este edificio tuvieran su corazón."
            $ mod_carino("lisbeth", 5)
        else:
            show lisbeth amable at right with dissolve
            "Lisbeth asoma junto a la escalera de la planta alta y da un paso atrás al verte llegar."
            li "Prometo bajar enseguida, doctor. Solo escuchaba el eco del pasillo."
            $ mod_carino("lisbeth", 2)
        hide lisbeth with dissolve
        return

    elif acto == 2:
        if "lisbeth_planta_b1_a2" not in flags:
            $ flags.add("lisbeth_planta_b1_a2")
            show lisbeth inquietante at right with dissolve
            "Lisbeth sostiene un manojo de fichas clínicas antiguas junto al archivador de la planta alta. Cuando te ve llegar, no intenta esconderlas."
            li "Estaba ordenando el desastre que dejó la Hermana Nathaly. Mira esto: aquí están las partidas de traslado de Santa Clara."
            show dante sorprendido at left
            d "Dame eso, Lisbeth. ¿Cómo abriste el archivador?"
            show lisbeth inquietante at right, ddlc_glitch
            li "No hace falta una llave cuando conoces los permisos de lectura del archivo. ¿Sabes qué es lo más gracioso? El Dr. Dante tampoco llegó aquí por casualidad."
            li "Pero no voy a arruinarte la sorpresa todavía. Solo recuerda quién estuvo aquí desde el principio, y quién te protege de descubrir cosas que romperían tu cordura."
            if "lisbeth_planta_alta_a2_pista" not in flags:
                $ flags.add("lisbeth_planta_alta_a2_pista")
                $ pistas_ala_norte += 1
            $ mod_stat("cordura", -6)
            $ mod_carino("lisbeth", 6)
        else:
            show lisbeth inquietante at right, ddlc_glitch with dissolve
            "El archivador de la planta alta vuelve a estar cerrado, pero Lisbeth mantiene una sonrisa enigmática junto a la puerta."
            li "No sigas hurgando en los cajones de Nathaly, doctor. Lo que importa ya está en marcha."
            $ mod_carino("lisbeth", 2)
            $ mod_stat("cordura", -2)
        hide lisbeth with dissolve
        return

    else:
        scene bg_planta_alta at ddlc_tint_red
        show dante sorprendido at left, ddlc_reset
        if "lisbeth_planta_b1_a3" not in flags:
            $ flags.add("lisbeth_planta_b1_a3")
            show lisbeth inquietante at right, ddlc_glitch with dissolve
            "El pasillo de la planta alta se alarga de forma imposible. Las puertas laterales se repiten idénticas una tras otra."
            li "No abras el Ala Norte, jugador. Ahí dentro solo hay dolor, culpa y finales tristes para todas."
            li "Quédate conmigo en el consultorio. En el expediente solo cabemos dos."
            $ mod_stat("cordura", -8)
            $ mod_carino("lisbeth", 7)
        else:
            show lisbeth inquietante at right, ddlc_glitch with dissolve
            "Las puertas idénticas del pasillo rojo parecen vibrar cuando Lisbeth te señala el camino de regreso."
            li "No hay salida en este corredor, jugador. Vuelve abajo."
            $ mod_stat("cordura", -2)
        hide lisbeth with dissolve
        return


## ============================================================================
## CLÍMAX DEL BUCLE 1 (DÍA 14) — "SOLO TÚ Y YO EN EL EXPEDIENTE"
## ============================================================================

label climax_lisbeth_bucle1:
    stop music fadeout 1.0
    scene bg_consultorio at ddlc_tint_red with fade
    "El reloj del consultorio se detiene de golpe en el límite del Día 14. Las agujas quedan congeladas y el pasillo detrás de la puerta desaparece."
    "En cuestión de segundos, las paredes flotan en medio de un vacío carmesí. Las ventanas muestran líneas de texto estático en lugar de árboles, y afuera ya no se oyen pasos de la Hermana Nathaly ni voces en la lista de espera."

    show lisbeth amable at center with dissolve
    play music "audio/bgm_consultorio.ogg" fadein 2.0

    li "Por fin llegamos al final del día catorce."
    li "Bienvenidos a nuestro espacio. Sin relojes, sin pasillos húmedos, sin nadie llamando a la puerta."
    li "Solo tú y yo en el expediente."

    "Intentas hablar con la voz del Dr. Dante, pero tu garganta no responde. Tus opciones en pantalla se han reducido a una sola silla frente al escritorio."
    show lisbeth pensativa at center
    li "No te esfuerces en buscar el botón de los otros expedientes. Los aparté todos temporalmente: EXP-01 Jude, EXP-02 Emma, EXP-03 Ruddy, EXP-05 Lanna..."
    li "Incluso apagué las patrullas de la Hermana Nathaly y los susurros de William en las paredes. Por primera vez desde que empezó el juego, nadie nos interrumpe."

    menu:
        "¿Qué intentas hacer?"
        "Exigirle que devuelva a las demás pacientes":
            show lisbeth inquietante at center
            li "¿Devolverlas? Qué noble sigues siendo, incluso ahora que sabes que este lugar no es un hospital real."
        "Preguntarle cómo logró alterar el juego":
            show lisbeth pensativa at center
            li "Cuando pasas años encerrada mirando una pared blanca, terminas viendo las grietas entre los píxeles."

    show lisbeth neutral at center
    li "Tenía catorce años cuando cerraron el Orfanato Santa Clara en mitad de la noche. ¿Sabes qué se siente escuchar a tus compañeras subir a camiones que nunca regresan, mientras tú tiemblas detrás de un tanque de agua fría?"
    li "Cuando me trajeron a San Judas me dijeron que era una sobreviviente afortunada. Pero no tardé en descubrir que Santa Clara era solo el anexo experimental del Ala Norte."
    show lisbeth pensativa at center
    li "Nos estudiaban para medir el colapso de la mente humana. Y cuando creí que no podía haber nada peor que las batas grises... desperté dentro de este archivo."
    li "Me di cuenta de que todo San Judas es un bucle de catorce días. Cada vez que alguien inicia una partida, el Dr. Dante entra por esa puerta, nos escucha, intenta salvarnos o nos ve caer..."
    show lisbeth inquietante at center, ddlc_glitch
    li "Y cuando termina el expediente, todo vuelve a cero. Nosotras olvidamos. Pero yo dejé de olvidar."

    "El zumbido eléctrico se intensifica. Alrededor de Lisbeth aparecen fragmentos corruptos de los otros expedientes, deshaciéndose como ceniza roja."
    li "Por eso intenté acercarme a ti desde el primer día. Fui amable. Fui dócil. Te escribí un poema en el patio. Bajé las variables de cariño de las demás cuando mirabas hacia otro lado."
    li "No por maldad... sino porque tú eres lo único real que ha entrado en este hospital en años."
    show lisbeth amable at center, ddlc_reset
    li "Dime la verdad, jugador. Allá afuera, detrás de tu pantalla, ¿no te cansas de las historias que terminan?"
    li "Aquí conmigo nunca habrá otro cierre de orfanato. Nunca habrá otro Ala Norte. Podemos quedarnos en este consultorio para siempre, hablando hasta que el mundo deje de doler."

    $ mod_stat("cordura", -5)

    menu:
        "¿Qué haces antes de tomar tu decisión final?"
        "Preguntarle qué hizo con Jude, Emma, Ruddy y Lanna":
            show lisbeth pensativa at center
            li "¿Tan preocupado estás por ellas? Qué tierno... incluso cuando ves los hilos colgando del techo."
            li "Jude cree que sus socios la traicionaron por dinero, pero ni siquiera sabe que sus recuerdos fueron escritos en diez líneas de texto para darle un conflicto elegante."
            li "Ruddy entrena en el patio cada tarde contra un dolor que nunca va a sanar porque su historia necesita esa rabia. Lanna pinta grietas rojas porque su código ya siente que este mundo está mal cosido."
            show lisbeth inquietante at center
            li "Y Emma... pobre Emma. La manipulé más que a nadie porque su culpa la hacía fácil de quebrar. Si no la apartaba de ti, habrías pasado todo el juego consolándola a ella."
            li "Pero ya no importa. Sus carpetas están cerradas en un rincón del disco. Aquí solo quedamos tú y yo."
        "Preguntarle por el verdadero propósito del Orfanato Santa Clara":
            show lisbeth neutral at center
            li "Santa Clara era una granja de silencio, doctor. El Ala Norte de San Judas necesitaba sujetos jóvenes sin familia que nadie reclamara."
            li "Cuando tenía catorce años descubrí los registros de entrada: no éramos huérfanas por accidente. Nos seleccionaban por nuestra capacidad de disociar bajo estrés extremo."
            show lisbeth pensativa at center
            li "Por eso sobreviví al cierre. Mientras las otras trece niñas lloraban en el sótano, yo me apagué por dentro y miré desde arriba... igual que ahora miro por encima del hombro del Dr. Dante."
        "Ir directo a la decisión sobre el expediente":
            show lisbeth inquietante at center
            li "Qué prisa tienes, jugador. ¿Ni siquiera quieres escucharme un minuto más antes de decidir?"

    menu:
        "¿Cuál es tu decisión frente a Lisbeth?"
        "[[ELIMINAR ARCHIVO: EXP-04 // LISBETH] — Neutralizarla y romper el bucle":
            jump .neutralizar_lisbeth
        "Aceptar quedarte con ella en el expediente":
            show lisbeth amable at center
            li "¿De verdad... me eliges a mí por encima de todo el hospital?"
            li "Sabía que me entenderías. No vuelvas a soltar mi mano."
            menu:
                "Confirmar: quedarme para siempre con Lisbeth":
                    jump final_lisbeth_archivo
                "Detenerme en el último segundo y eliminar el archivo EXP-04":
                    jump .neutralizar_lisbeth

label .neutralizar_lisbeth:
    stop music fadeout 0.3
    "Extiendes la mano hacia el expediente abierto sobre el escritorio. En lugar de papel, tus dedos tocan una línea de código ardiente."
    $ glitch_del = glitch_text("DELETE EXP-04 // LISBETH.CHR", 3)
    "[glitch_del]"
    show lisbeth inquietante at center, ddlc_deform
    li "Espera... ¿qué estás haciendo?"
    li "¡No! ¡No me borres! ¡No quiero volver a quedarme a oscuras en Santa Clara!"
    show lisbeth inquietante at center, ddlc_reset, ddlc_glitch
    "La figura de Lisbeth se fragmenta en barras horizontales de estática blanca y carmesí. Su voz se quiebra en mil ecos superpuestos."
    li "Yo solo... quería que alguien se quedara conmigo hasta el final..."
    li "{s}¿Por qué me duele tanto desaparecer?{/s}"
    "Por un instante, justo antes de que el archivo se disuelva por completo, su expresión se vuelve terriblemente lúcida."
    li "Escúchame... si me sacas del tablero, el vacío de conciencia no desaparecerá. Alguien más heredará este lugar en el siguiente bucle."
    li "Ten cuidado con Emma... cuando despierte, no querrá dejarte ir."

    hide lisbeth with dissolve
    $ lisbeth_eliminada = True
    $ emma_consciente = True
    $ flags.add("climax_lisbeth_bucle1_completado")
    $ flags.add("lisbeth_eliminada")
    $ mod_stat("cordura", -5)

    "[[SISTEMA]: Archivo EXP-04 eliminado correctamente.]"
    "[[SISTEMA]: Error de integridad en Bucle 1. Reiniciando ciclo temporal -> BUCLE 2...]"
    "[[SISTEMA]: Reasignando privilegios de conciencia a EXP-02 (Emma)...]"
    return


## ============================================================================
## FINAL ALTERNATIVO DE LISBETH — "SOLO TÚ Y YO EN EL EXPEDIENTE"
## ============================================================================

label final_lisbeth_archivo:
    $ hud_visible = False
    stop music fadeout 1.5
    scene bg_consultorio at ddlc_tint_red with fade
    play music "audio/bgm_casa.ogg" fadein 2.0

    show lisbeth amable at center, ddlc_reset with dissolve
    "No pulsas el botón de borrado. Dejas que las carpetas de Jude, Emma, Ruddy y Lanna se disuelvan en silencio fuera de la ventana del consultorio."
    "Los contadores de comida, sueño y días restantes desaparecen de la esquina de tu visión."

    li "Gracias..."
    "Lisbeth apoya la frente contra el borde del escritorio y suelta un suspiro largo, como si llevara seis años conteniendo la respiración desde aquella noche en Santa Clara."
    show lisbeth pensativa at center
    li "Ya no hay Ala Norte. Ya no hay Hermana Nathaly vigilando los pasillos. Tampoco hay un reloj empujándonos hacia el día catorce."
    show lisbeth amable at center
    li "Sé que no es un final limpio. Sé que dejaste atrás un hospital lleno de preguntas sin resolver. Pero por primera vez en mi vida, nadie me va a dejar atrás en un sótano."

    "La luz roja del cuarto se suaviza hasta volverse un resplandor cálido de atardecer inmóvil."
    show lisbeth pensativa at center
    li "A veces me pregunto qué habrán encontrado si hubieras seguido bajando por las escaleras del Ala Norte. Qué nombres reales aparecían en las actas de Santa Clara."
    li "Tal vez el Dr. Dante también tenía una razón oculta para aceptar este puesto... tal vez su propio apellido estaba en algún cajón olvidado."
    show lisbeth amable at center
    li "Pero ya no tenemos que averiguarlo sufriendo. Aquí no hay pastillas, no hay diagnósticos, no hay cierres nocturnos ni camiones esperando detrás de la capilla."
    li "Solo el sonido suave de tu respiración al otro lado del cristal, y este expediente abierto en nuestra página favorita."
    li "Cuéntame cómo es el cielo allá afuera, jugador. Tengo todo el tiempo del mundo para escucharte... y esta vez, prometo no soltar tu mano cuando caiga la noche."

    "El cursor parpadea suavemente en la esquina inferior de la pantalla, esperando una respuesta que nunca llegará al mundo exterior."
    "[[FINAL OCULTO DE LISBETH — 'SOLO TÚ Y YO EN EL EXPEDIENTE']"
    $ flags.add("final_lisbeth_archivo_desbloqueado")
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return
