## =============================================================================
## RUTA DE LANNA (Paciente 5 — 29 años, Mirador, Pabellón C)
## Archivo exclusivo: game/routes/lanna.rpy
## =============================================================================
## NOTA: No se redefinen Character('Lanna') ni imágenes.
## Personajes disponibles: la (Lanna), d (Dr. Dante), li (Lisbeth), e (Emma),
## n (Hermana Nathaly), g (Sr. Gonzales), w (William).
## Expresiones Lanna: impredecible, frustrada, euforica, decaida.
## Expresiones Dante: neutral, pensativo, sorprendido, amable.
## Transforms DDLC: ddlc_glitch, ddlc_deform, ddlc_shake, ddlc_tint_red.
## =============================================================================

# -----------------------------------------------------------------------------
# SESIONES EN EL CONSULTORIO (Bucle 1 y Bucle 2, Días 1 a 14)
# -----------------------------------------------------------------------------
label sesion_lanna(dia_actual, bucle_actual):

    scene bg_consultorio with fade
    play music "audio/bgm_consultorio.ogg" if_changed fadein 1.0
    show dante neutral at left with dissolve

    if bucle_actual == 2 or lisbeth_eliminada:
        call _lanna_sesion_bucle2(dia_actual)
        return

    # === BUCLE 1 ===
    if dia_actual == 1:
        show lanna frustrada at right with dissolve
        "Lanna entra al consultorio golpeando suavemente la suela de sus zapatos contra el suelo, como si midiera el pulso de una canción que solo ella escucha. Sus dedos siguen manchados de azul cobalto seco."
        la "Si vas a empezar preguntándome qué siento cuando veo una mancha de tinta en una tarjeta doblada, ahórrate el aliento, Dante. Ya me sé las respuestas correctas de memoria."
        show dante amable at left
        d "No tengo tarjetas de Rorschach sobre el escritorio, Lanna. Solo quiero saber cómo pasaste tu primera noche desde nuestra charla de ayer."
        show lanna impredecible at right
        la "Sin mis pinceles, las horas se estiran como chicle barato. Miré el techo hasta que la pintura blanca empezó a formar un mapa de grietas."
        la "¿Sabes qué es lo peor de este lugar? Que confunden el hambre de crear con un síntoma. Creen que si me quitan el óleo, dejaré de ver lo que hay debajo del yeso."
        show dante pensativo at left
        d "Tu expediente menciona que llegaste aquí tras un colapso en tu taller de Mirador. Que pasabas días sin dormir y que empezaste a mezclar estimulantes para seguir pintando."
        show lanna decaida at right
        la "No era para drogarme por diversión... Era para no cerrar los ojos. Cada vez que dormía, los trazos cambiaban solos."
        la "Empecé pintando las fachadas bohemias de Mirador, las farolas de hierro, la lluvia sobre el adoquín. Tenía veintitrés años y los críticos decían que yo tenía 'luz propia'."
        show lanna frustrada at right
        la "Pero una madrugada desperté frente al caballete y no había calles de Mirador. Había pasillos largos, demasiado largos, con puertas numeradas de metal oxidado y luces fluorescentes zumbando."
        show dante sorprendido at left
        d "¿Pasillos con puertas de metal?"
        show lanna decaida at right
        la "Como los del Ala Norte de este hospital. Yo jamás había pisado San Judas en mi vida, Dante. Ni siquiera sabía que existía."
        menu:
            "¿Cómo respondes a su relato?"
            "Validar su angustia sin juzgarla":
                show dante amable at left
                d "Tiene que ser aterrador sentir que tu propia mano dibuja lugares que no reconoces. No voy a reducir tu arte a una etiqueta clínica."
                $ mod_carino("lanna", 4)
                $ mod_stat("cordura", 2)
                show lanna impredecible at right
                la "Vaya... un médico que no me mira como si fuera un frasco de pastillas mal cerrado. Cuidado, Dante, podrías hacer que me caigas bien."
            "Mantener distancia clínica y anotar":
                show dante pensativo at left
                d "El cerebro bajo privación de sueño y sustancias puede generar imágenes arquitectónicas muy vívidas y luego atribuirles familiaridad."
                $ mod_carino("lanna", -2)
                $ mod_stat("cordura", 1)
                show lanna frustrada at right
                la "Claro. 'Privación de sueño'. Qué palabra tan cómoda para tapar lo que no cabe en tus libros."
        show lanna decaida at right
        la "Solo devuélveme algo con qué dibujar, aunque sea un lápiz gastado. Si no saco lo que tengo en la cabeza, se me va a pudrir por dentro."
        $ flags.add("lanna_b1_d1")

    elif dia_actual <= 3:
        if "lanna_b1_d2_3" not in flags:
            $ flags.add("lanna_b1_d2_3")
            show lanna impredecible at right with dissolve
            "Hoy Lanna no camina en círculos; se sienta al borde de la silla, inclinada hacia adelante, observando un rayo de sol que cruza tu escritorio."
            d "Hablé con el Sr. Gonzales para que revisaran el inventario de terapia ocupacional. No pude recuperar tus óleos todavía—la Hermana Nathaly es inflexible con los solventes—, pero conseguí esto."
            "Colocas sobre la mesa un cuaderno de papel grueso y una caja pequeña de carboncillos y tizas pastel."
            show lanna euforica at right
            la "¿En serio? ¿Tú hiciste eso por mí?"
            "Toma una barra de carbón con la reverencia de quien sostiene una reliquia. Se la pasa suavemente por la yema del pulgar, manchándose al instante."
            la "¡Por fin algo que respira! La tinta de bolígrafo que nos dan en el pabellón es muerta, plana, sin textura. Esto... esto sí tiene alma."
            show dante amable at left
            d "Con una condición: úsalo también para descansar cuando termines. Quiero saber qué pintabas en Mirador antes de que empezaran las pesadillas."
            show lanna impredecible at right
            la "Pintaba el mar desde las terrazas altas, y a la gente que bajaba por las escalinatas al atardecer. Me obsesionaba capturar el instante exacto en que la luz se vuelve naranja antes de morir."
            show lanna decaida at right
            la "Luego apareció la chica del pelo oscuro en mis lienzos. Una desconocida que me miraba desde detrás de un cristal empañado. Y en las esquinas del cuadro... letras."
            d "¿Letras?"
            la "Símbolos raros. Números que no eran fechas. Mis galeristas pensaron que era una broma vanguardista, pero yo sabía que no los había planeado."
            menu:
                "¿Qué le preguntas ahora?"
                "Pedirle que dibuje lo primero que sienta hoy":
                    show dante amable at left
                    d "Olvida la galería por hoy. Si tuvieras que hacer un primer trazo en ese cuaderno ahora mismo, ¿qué sería?"
                    $ mod_carino("lanna", 5)
                    show lanna euforica at right
                    la "A ti, obviamente. Tienes la postura tensa de alguien que carga secretos ajenos, pero los ojos tranquilos. Es un contraste divertido de sombrear."
                "Preguntarle por el olor o color de esos recuerdos":
                    show dante pensativo at left
                    d "¿Qué sensación te dejaban esos símbolos en las esquinas?"
                    $ mod_carino("lanna", 2)
                    $ mod_stat("cordura", -2)
                    show lanna frustrada at right
                    la "Frío. Como tocar una pantalla encendida en mitad de la noche. Zumbido eléctrico en los dientes."
            la "Gracias por el cuaderno, Dante. En el patio la luz es mucho mejor que aquí adentro. Búscame allí cuando termines tus rondas."
        else:
            show lanna euforica at right with dissolve
            la "Estuve practicando sombreados con el carboncillo toda la mañana, doctor. Mis manos vuelven a parecer mías."
            show dante amable at left
            d "Se te nota en el pulso, Lanna. Estás más serena hoy."
            la "Es increíble lo que hace tener un trozo de papel en blanco que nadie intenta corregir."
            $ mod_carino("lanna", 2)

    elif dia_actual <= 5:
        if "lanna_b1_d4_5" not in flags:
            $ flags.add("lanna_b1_d4_5")
            show lanna euforica at right with dissolve
            "Al abrir la puerta, Lanna ya está esperando de pie junto a la ventana, sosteniendo el cuaderno abierto contra su pecho."
            la "¡Dante! Quédate quieto un segundo. No muevas el mentón, la luz de la persiana te corta justo por la clavícula."
            show dante sorprendido at left
            d "¿Me estás usando de modelo sin pedirme permiso?"
            show lanna impredecible at right
            la "Los mejores retratos se roban, doctor. Si posas, te pones rígido como la Hermana Nathaly."
            "Se acerca unos pasos, inclinando la cabeza para estudiarte. Hay una calidez genuina en su sonrisa, libre por un momento de la niebla de los sedantes."
            la "Sabes... en Mirador llegué a creer que nunca volvería a sentir entusiasmo por nada. Que mi cabeza estaba rota para siempre."
            show lanna decaida at right
            la "Cuando me trajeron aquí, las otras chicas del Pabellón C apenas hablaban. Lisbeth siempre sonríe igual, como una muñeca de porcelana bien educada. Pero contigo... siento que el aire vuelve a circular."
            show dante amable at left
            d "El mérito es tuyo, Lanna. Yo solo te devolví el carbón; tú eres la que está reconstruyendo su mundo."
            menu:
                "Lanna te tiende el cuaderno para que veas el boceto."
                "Elogiar la calidez de su trazo":
                    show dante amable at left
                    d "Me hiciste parecer mucho más tranquilo de lo que me siento por dentro. Tienes un don extraordinario."
                    $ mod_carino("lanna", 5)
                    $ mod_stat("cordura", 3)
                    show lanna euforica at right
                    la "Eso es porque pinto lo que veo cuando bajas la guardia. Algún día te haré uno al óleo, lejos de estas batas blancas."
                "Preguntar por qué dejó un espacio vacío a tu lado":
                    show dante pensativo at left
                    d "Es un gran dibujo, pero... ¿por qué dejaste la mitad derecha de la hoja en blanco, con una línea vertical tan marcada?"
                    $ mod_carino("lanna", 2)
                    show lanna impredecible at right
                    la "¿Eh? No sé... sentí que la hoja no me dejaba cruzar hacia ese lado. Como si alguien hubiera puesto cinta de carrocero invisible."
            la "Nos vemos luego, Dante. Hoy quiero aprovechar el sol antes de que caiga la tarde."
        else:
            show lanna impredecible at right with dissolve
            la "Estoy guardando los mejores bocetos debajo de mi colchón para que las enfermeras no los toquen. Eres mi cómplice oficial, doctor."
            d "Mientras sigas comiendo bien y durmiendo tus horas, guardaré el secreto."
            $ mod_carino("lanna", 2)

    elif dia_actual <= 7:
        if "lanna_b1_d6_7" not in flags:
            $ flags.add("lanna_b1_d6_7")
            "El ambiente en el consultorio se siente más pesado hoy. Las lámparas fluorescentes parpadean dos veces antes de estabilizarse."
            show lanna decaida at right with dissolve
            "Lanna entra sin tararear. Trae el cuaderno cerrado con fuerza, y bajo sus ojos han reaparecido unas ojeras violáceas profundas."
            show dante pensativo at left
            d "Lanna, ¿volviste a pasar la noche en vela?"
            show lanna frustrada at right
            la "No quería dormir. Cada vez que cierro los ojos, el sonido de los fluorescentes se convierte en palabras. Y mis manos... mis manos volvieron a hacerlo, Dante."
            "Abre el cuaderno sobre tu escritorio con un golpe seco."
            "Lo que ves te hiela la espalda. El paisaje del patio que había empezado días atrás está atravesado por rayas rojas furiosas, hechas quizá con lápiz graso o... algo más oscuro. Y en los bordes del papel, en letra minúscula y geométrica, se repiten secuencias."
            show lanna frustrada at right
            la "Dime que tú también lo ves. No estoy inventando esto."
            $ texto_code = glitch_text("EXP-05 // cordura_sync // ala_norte_locked", 1)
            d "\"[texto_code]\"... Lanna, ¿dónde escuchaste estos términos?"
            show lanna decaida at right
            la "En ninguna parte. Salieron de mi muñeca a las tres de la madrugada. Y mira la esquina inferior."
            "En la esquina del dibujo, entre los arbustos del patio, hay un boceto exacto de la puerta sellada del Ala Norte, con un candado cuyo número de serie coincide con los registros del conserje."
            $ mod_stat("cordura", -4)
            if "lanna_pista_codigos" not in flags:
                $ flags.add("lanna_pista_codigos")
                $ pistas_ala_norte += 1
            menu:
                "¿Cómo reaccionas ante el cuaderno?"
                "Tomar en serio el dibujo y guardarlo como evidencia":
                    show dante pensativo at left
                    d "Esto no es un delirio común, Lanna. Voy a guardar una copia de esta página. Quiero que me digas exactamente qué sentiste al trazarla."
                    $ mod_carino("lanna", 4)
                    show lanna impredecible at right
                    la "Sentí que alguien estaba borrando los bordes del mundo y yo era la única intentando repasar las líneas antes de que desaparecieran."
                "Pedirle que descanse y deje el cuaderno por hoy":
                    show dante amable at left
                    d "Estás exhausta. Deja el cuaderno conmigo esta noche para que puedas dormir sin esa presión."
                    $ mod_carino("lanna", -2)
                    show lanna frustrada at right
                    la "¡No! Si me quitas el papel, las líneas se me quedan adentro de la cabeza. ¡No me hagas lo mismo que Nathaly!"
            la "Algo anda muy mal con este hospital, Dante. Las paredes no tienen el grosor que deberían."
        else:
            show lanna decaida at right with dissolve
            la "Las tizas pastel ya no me obedecen como el martes. Ahora todo lo que toco tiende al rojo oscuro."
            show dante pensativo at left
            d "Respira despacio, Lanna. No estás sola en esto."
            $ mod_stat("cordura", -2)

    elif dia_actual <= 9:
        if "lanna_b1_d8_9" not in flags:
            $ flags.add("lanna_b1_d8_9")
            show lanna frustrada at right, ddlc_shake with dissolve
            "Lanna irrumpe en el consultorio mirando por encima del hombro antes de cerrar la puerta."
            la "Ella lo sabe."
            show dante sorprendido at left
            d "¿Quién sabe qué, Lanna? Cálmate y siéntate."
            show lanna decaida at right, ddlc_reset
            la "Lisbeth. Esa chica de ojos tranquilos que parece incapaz de matar una mosca."
            la "Anoche, cuando fui al baño del Pabellón C, mi cuaderno estaba abierto sobre la mesada. Yo lo había dejado bajo llave en mi taquilla."
            show lanna frustrada at right
            la "Y alguien había arrancado la página donde dibujé a las cinco pacientes juntas. Bueno... no la arrancaron toda. Recortaron solo tu nombre de la nota al pie y dibujaron una sonrisa sobre mi rostro."
            show dante pensativo at left
            d "¿Estás segura de que fue Lisbeth?"
            show lanna impredecible at right, ddlc_glitch
            $ txt_li = glitch_text("Lisbeth siempre está mirando los valores", 1)
            la "Cuando salí al pasillo, ella estaba allí en camisón, sin parpadear. Me dijo: 'Qué bonito dibujas, Lanna. Pero no pintes lo que no está en tu expediente. Al doctor no le gustan las pacientes ruidosas'."
            la "[txt_li]... Dante, ¿qué significa 'valores'? ¿Por qué habló como si nosotros fuéramos números en una hoja de cálculo?"
            $ mod_stat("cordura", -5)
            menu:
                "¿Qué le dices sobre Lisbeth?"
                "Confiar en Lanna y prometer vigilar a Lisbeth":
                    show dante pensativo at left
                    d "Te creo. Últimamente he notado cosas muy extrañas en la forma en que Lisbeth habla. No dejes que te intimide."
                    $ mod_carino("lanna", 5)
                    show lanna decaida at right, ddlc_reset
                    la "Gracias... Pensé que ibas a decirme que era paranoia mía. Eres lo único real que queda en este piso."
                "Sugerir que pudo ser una broma pesada del pabellón":
                    show dante neutral at left
                    d "En un pabellón cerrado las tensiones escalan rápido. Pudo ser cualquiera buscando provocarte."
                    $ mod_carino("lanna", -3)
                    show lanna frustrada at right, ddlc_reset
                    la "Nadie más camina sin hacer ruido sobre baldosas mojadas. Nadie más te mira como si pudiera borrar tu voz."
            la "Ten cuidado en tus sesiones con ella, Dante. Sus ojos no reflejan la luz de la ventana."
        else:
            show lanna decaida at right with dissolve
            la "Hoy no traje el cuaderno. Si lo dejo aquí, siento que alguien va a leer lo que pienso."
            d "Está bien. Hoy solo conversemos sin papel de por medio."
            $ mod_stat("cordura", -2)

    elif dia_actual == 10:
        show lanna decaida at right with dissolve
        "Lanna se sienta frente a ti, temblando ligeramente. Sus manos están manchadas de rojo carmesí y gris grafito."
        d "Lanna, estás temblando. ¿Tuviste otra crisis anoche?"
        show lanna frustrada at right
        la "Me ofrecieron más sedantes en enfermería. La Hermana Nathaly dijo que si no dejaba de rayar las paredes de mi cuarto, me subirían la dosis."
        show lanna euforica at right, ddlc_shake
        la "¡Pero no eran rayones! ¡Eran las coordenadas exactas del sótano del Ala Norte! ¡Las vi cuando la pintura de mi taza de té se agrietó!"
        show dante sorprendido at left
        d "Baja la voz, por favor. Si nos oyen afuera van a restringir tus salidas al patio."
        show lanna decaida at right, ddlc_reset
        la "No quiero volver a esa niebla química, Dante. En Mirador me perdí por las pastillas... Si me duermen ahora, no voy a poder terminar el mapa."
        $ mod_stat("cordura", -4)
        $ mod_carino("lanna", 3)
        d "No voy a permitir que te sobremediquen mientras yo firme tus evaluaciones. Pero necesito que comas algo y resistas."

    elif dia_actual <= 12:
        if "lanna_b1_d11_12" not in flags:
            $ flags.add("lanna_b1_d11_12")
            "El consultorio parece ligeramente más estrecho hoy, como si las paredes se hubieran acercado unos centímetros."
            show lanna frustrada at right, ddlc_glitch
            la "Dante... algo está sangrando detrás de la tela del mundo."
            show dante sorprendido at left
            d "¿Lanna? Tu voz sonó... duplicada por un segundo."
            show lanna decaida at right, ddlc_tint_red
            "Lanna levanta las palmas. No tiene heridas, pero la pintura seca en sus dedos gotea como si acabara de sumergirlos en óleo fresco."
            $ txt_act3 = glitch_text('carino("lanna") = 0 // override', 2)
            la "Intenté dibujar tu rostro esta mañana. Cada vez que trazaba tus ojos, el papel se llenaba de texto negro. Mira: '[txt_act3]'."
            la "¿Por qué alguien querría poner mi nombre al lado de un cero, Dante? ¿Acaso estoy desapareciendo?"
            show dante pensativo at left
            d "Nadie va a borrarte, Lanna. Mírame a mí, escucha mi voz. Estamos aquí."
            $ mod_stat("cordura", -6)
            menu:
                "Sujetar sus manos para anclarla al presente":
                    show dante amable at left
                    "Tomas sus muñecas con suavidad, sintiendo su pulso acelerado contra la palma de tu mano."
                    d "Tu pulso es real. Tu miedo es real. No eres una línea de texto, Lanna."
                    $ mod_carino("lanna", 6)
                    show lanna decaida at right, ddlc_reset
                    la "...Tus manos están tibias. Gracias. Por un segundo sentí que mi cuerpo se volvía plano, como un recorte de cartón."
                "Intentar analizar el mensaje que describió":
                    show dante pensativo at left
                    d "Dime exactamente qué más decía ese texto. Necesitamos entender quién controla este lugar."
                    $ mod_carino("lanna", 2)
                    $ mod_stat("cordura", -3)
                    show lanna frustrada at right, ddlc_shake
                    la "¡Decía que solo debe quedar una carpeta abierta! ¡Que las demás somos ruido de fondo!"
            la "No confíes en los expedientes de la carpeta, Dante. Alguien los está reescribiendo desde adentro."
        else:
            show lanna decaida at right, ddlc_glitch
            la "Los colores del consultorio están saturados... ese rojo de tu abrigo brilla demasiado, como si quisiera salirse de la pantalla."
            d "Aguanta un poco más, Lanna. Estamos cerca de la verdad."
            $ mod_stat("cordura", -3)

    else:
        # Días 13-14 Bucle 1
        if "lanna_b1_d13_14" not in flags:
            $ flags.add("lanna_b1_d13_14")
            show lanna frustrada at right, ddlc_glitch
            "La estática vibra en el aire del consultorio. Lanna se aferra al borde del escritorio con los nudillos blancos."
            $ txt_end1 = glitch_text("EL ARCHIVO SE REINICIARÁ PRONTO", 2)
            la "¡Dante, escúchame! No queda tiempo. Anoche pinté la puerta del Ala Norte abierta de par en par, y detrás no había ladrillos... ¡había un vacío blanco lleno de código!"
            show dante sorprendido at left
            d "¿Un vacío blanco? Lanna, estás teniendo una descompensación severa—"
            show lanna euforica at right, ddlc_shake
            la "¡NO! ¡Es el límite del lienzo! Lisbeth está deshaciendo los nudos del bastidor. [txt_end1]."
            show lanna decaida at right, ddlc_reset
            la "Si todo vuelve a empezar mañana, si me ves entrar por esa puerta otra vez sin recordar tu nombre... busca mis cuadros. Yo siempre dejo pistas en las esquinas."
            $ mod_stat("cordura", -5)
            $ mod_carino("lanna", 4)
            d "No voy a olvidarte, Lanna. Pase lo que pase, te prometo que recordaré."
        else:
            show lanna decaida at right, ddlc_glitch
            la "El aire cruje como lienzo tensado a punto de rasgarse, Dante. No olvides lo que te pedí sobre mis cuadros."
            d "No lo olvidaré, Lanna."
            $ mod_carino("lanna", 2)
            $ mod_stat("cordura", -2)

    hide lanna with dissolve
    return


# -----------------------------------------------------------------------------
# SUB-RUTINA DE SESIONES EN EL BUCLE 2 (Lisbeth eliminada, Emma consciente)
# -----------------------------------------------------------------------------
label _lanna_sesion_bucle2(dia_actual):

    if dia_actual <= 3:
        if "lanna_b2_d1_3" not in flags:
            $ flags.add("lanna_b2_d1_3")
            show lanna impredecible at right, ddlc_deform
            "Lanna entra al consultorio, pero se detiene a mitad del paso y mira fijamente la silla vacía junto a la puerta."
            la "Qué extraño... Juraría que alguien acababa de salir antes que yo. Una chica de pelo claro, muy callada."
            show dante pensativo at left
            if "ruddy" in pacientes_atendidas_hoy:
                d "Acabo de terminar con Ruddy, Lanna. No ha entrado nadie más."
            elif "jude" in pacientes_atendidas_hoy:
                d "Acabo de terminar con Jude, Lanna. No ha entrado nadie más."
            elif "emma" in pacientes_atendidas_hoy:
                d "Acabo de terminar con Emma, Lanna. No ha entrado nadie más."
            else:
                d "Acabo de abrir el consultorio, Lanna. Aún no ha entrado ninguna otra paciente hoy."
            show lanna decaida at right, ddlc_glitch
            la "No, en el Pabellón C también pasa. Hay cinco camas, pero solo cuatro tienen sábanas. La cuarta carpeta del archivo tiene un manchón negro encima."
            "Saca su cuaderno de bocetos. En la página central ha dibujado a las pacientes sentadas en el comedor, pero en el centro de la mesa hay una silueta recortada con tijeras, dejando ver el papel de la hoja siguiente."
            show lanna frustrada at right, ddlc_reset
            la "Anoche soñé que alguien arrancaba una página entera del hospital y la quemaba. Y ahora... Emma no deja de mirarme cuando pinto."
            show dante sorprendido at left
            d "¿Emma? ¿Qué hizo exactamente?"
            show lanna decaida at right
            la "Antes bajaba la mirada y temblaba. Hoy pasó junto a mi caballete y sonrió como si supiera exactamente qué color voy a elegir antes de que toque el pincel. Me dio escalofríos, Dante."
            $ mod_stat("cordura", -4)
            $ mod_carino("lanna", 3)
            if "lanna_b2_pista_vacio" not in flags:
                $ flags.add("lanna_b2_pista_vacio")
                $ pistas_ala_norte += 1
        else:
            show lanna decaida at right with dissolve
            la "Sigo viendo ese hueco en todas mis composiciones, Dante. Como si faltara un peso que equilibraba el cuadro."
            $ mod_carino("lanna", 2)

    elif dia_actual <= 7:
        if "lanna_b2_d4_7" not in flags:
            $ flags.add("lanna_b2_d4_7")
            show lanna frustrada at right, ddlc_deform
            "El rostro de Lanna parece parpadear brevemente bajo la luz del consultorio, como una imagen mal impresa."
            la "Mira este retrato que hice de Ruddy en el patio."
            "Te muestra el cuaderno. El trazo es maestro, pero los contornos del rostro de Ruddy se estiran hacia la izquierda en ángulos imposibles, como si la geometría misma del dibujo se estuviera derritiendo."
            show dante sorprendido at left
            d "Lanna... ¿por qué la dibujaste deformada así?"
            show lanna decaida at right, ddlc_glitch
            la "¡Yo no la deformé! ¡Así es como se ve cuando parpadeas muy rápido! Cuando los sprites... quiero decir, cuando las personas se mueven demasiado deprisa en este pasillo, sus bordes se rompen."
            show lanna impredecible at right, ddlc_reset
            la "Y tú, Dante... ¿por qué siento que ya te pinté antes? Conozco la sombra exacta de tu mentón cuando estás preocupado. La pinté hace semanas, pero hoy apenas es nuestra primera semana juntos."
            menu:
                "¿Qué le respondes sobre el déjà vu?"
                "Confesarle que tú también recuerdas el primer ciclo":
                    show dante pensativo at left
                    d "No estás loca, Lanna. Ya estuvimos aquí. Hubo otra paciente, y todo se reinició cuando ella desapareció."
                    $ mod_carino("lanna", 6)
                    $ mod_stat("cordura", -3)
                    show lanna euforica at right
                    la "¡Lo sabía! ¡Sabía que mis manos no mentían! No soy un caso perdido, Dante... ¡somos prisioneros en un lienzo repetido!"
                "Decirle suavemente que debe proteger su mente del colapso":
                    show dante amable at left
                    d "El hospital distorsiona la percepción del tiempo. Agárrate a lo que es real entre tú y yo ahora mismo."
                    $ mod_carino("lanna", 3)
                    $ mod_stat("cordura", 1)
                    show lanna decaida at right
                    la "Lo intento... pero cada vez que Emma me habla, siento que el suelo se vuelve de papel."
        else:
            show lanna impredecible at right, ddlc_deform
            la "Estoy intentando pintar líneas rectas sin que se doblen solas. Es más difícil de lo que parece."
            $ mod_carino("lanna", 2)

    elif dia_actual <= 11:
        if "lanna_b2_d8_11" not in flags:
            $ flags.add("lanna_b2_d8_11")
            show lanna decaida at right, ddlc_tint_red
            "Lanna entra apretándose el brazo. Sus ojos brillan con una mezcla de terror y lucidez extrema."
            la "Emma estuvo en mi habitación anoche."
            show dante sorprendido at left
            d "¿Emma? ¿Qué te dijo exactamente?"
            show lanna frustrada at right, ddlc_glitch
            la "Ya no es la chica tímida que conocías, Dante. Tenía los ojos... rotos, como tinta corrida. Me dijo que no pintara más el Ala Norte."
            la "Dijo: 'Nadie tiene que sufrir otra vez si nos quedamos aquí para siempre con el doctor'. Y cuando tocó mi lienzo, toda la pintura azul se volvió negra."
            $ txt_b2 = glitch_text("emma_consciente == True // nadie_se_va", 2)
            la "Debajo de la mancha negra apareció esto escrito con la caligrafía de un teclado: '[txt_b2]'."
            show dante pensativo at left
            d "Ella heredó el control que tenía Lisbeth. Cree que encerrándonos aquí nos protege."
            show lanna euforica at right, ddlc_reset
            la "Pues se equivoca. Un cuadro terminado no puede respirar si le pones un marco de hierro encima. Yo te voy a ayudar a abrir el Ala Norte, Dante. Mis bocetos guardan la ruta."
            $ mod_carino("lanna", 5)
            $ mod_stat("cordura", -4)
            if "lanna_b2_ruta_ala_norte" not in flags:
                $ flags.add("lanna_b2_ruta_ala_norte")
                $ pistas_ala_norte += 1
        else:
            show lanna frustrada at right, ddlc_deform
            la "Tengo el mapa del Ala Norte memorizado en los nudillos. No voy a dejar que Emma lo borre."
            $ mod_carino("lanna", 2)

    else:
        # Días 12-14 Bucle 2
        if "lanna_b2_d12_14" not in flags:
            $ flags.add("lanna_b2_d12_14")
            show lanna impredecible at right, ddlc_glitch
            "El consultorio tiembla suavemente, como si estuviera suspendido sobre un abismo."
            la "Ya casi llegamos al final del bastidor, Dante. Mis pinceles imaginarios ya no tiemblan."
            show dante amable at left
            d "Pase lo que pase cuando crucemos esa puerta, Lanna, tu arte y tu historia no pertenecen a este archivo."
            show lanna euforica at right, ddlc_reset
            la "Si logramos salir de aquí... prometo pintar un cielo donde no haya códigos escondidos en las nubes. Solo azul verdadero."
            $ mod_carino("lanna", 4)
            $ mod_stat("cordura", 2)
        else:
            show lanna euforica at right with dissolve
            la "Ya falta muy poco para cruzar el marco, Dante. Mantén firme el pulso."
            d "Lo haremos juntos, Lanna."
            $ mod_carino("lanna", 2)

    hide lanna with dissolve
    return


# -----------------------------------------------------------------------------
# EVENTO DEL PATIO (Estética Simulador de Citas en Acto 1 -> Grietas/Bucle 2)
# -----------------------------------------------------------------------------
label evento_patio_lanna:

    scene bg_patio with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.0
    show dante amable at left with dissolve

    if bucle == 2 or lisbeth_eliminada:
        if "lanna_patio_b2" not in flags:
            $ flags.add("lanna_patio_b2")
            show lanna decaida at right, ddlc_deform with dissolve
            "Encuentras a Lanna sentada en el banco de piedra del patio. El cielo sobre San Judas parece tener una costura gris que lo divide en dos tonos distintos de azul."
            la "Hola, Dante... Estaba intentando dibujar la fuente, pero el agua se queda congelada en el aire cada tres segundos."
            show dante pensativo at left
            d "¿También lo notaste? Todo el patio repite el mismo murmullo de viento."
            show lanna frustrada at right, ddlc_glitch
            la "Y mira el banco de enfrente. Hay cuatro sombras en el suelo, pero cinco huecos donde la pintura del banco está gastada. Alguien solía sentarse ahí a leer."
            "Te acercas y observas su cuaderno. Ha dibujado a las pacientes en el patio, pero los rostros tienen líneas desfasadas y el espacio de Lisbeth es un rectángulo tachado con furia."
            la "A veces siento que el mundo entero es un cuadro que alguien está repintando encima del anterior. Pero cuando te sientas a mi lado, los bordes dejan de moverse un poco."
            menu:
                "¿Qué haces en el patio con Lanna?"
                "Sentarte muy cerca y sostener el cuaderno con ella":
                    show dante amable at left
                    d "Entonces no me moveré de aquí hasta que recuperes el pulso, Lanna."
                    $ mod_carino("lanna", 5)
                    $ mod_stat("cordura", 3)
                    show lanna impredecible at right, ddlc_reset
                    la "Gracias, Dante. Eres el único punto de fuga estable en todo este desastre."
                "Examinar las marcas extrañas en el muro del patio":
                    show dante pensativo at left
                    d "Esos trazos que dibujaste en la esquina del muro... coinciden con las tuberías del Ala Norte."
                    $ mod_carino("lanna", 2)
                    $ mod_stat("cordura", -3)
                    if "lanna_patio_b2_pista" not in flags:
                        $ flags.add("lanna_patio_b2_pista")
                        $ pistas_ala_norte += 1
                    show lanna decaida at right, ddlc_reset
                    la "Mis manos siempre terminan señalando hacia allá, aunque yo no quiera mirar."
        else:
            show lanna decaida at right, ddlc_deform with dissolve
            la "La fuente sigue congelándose cada tres segundos. Gracias por quedarte un momento conmigo, Dante."
            d "Aquí estoy, Lanna."
        hide lanna with dissolve
        return

    # === BUCLE 1 ===
    if acto == 1:
        if "lanna_patio_a1" not in flags:
            $ flags.add("lanna_patio_a1")
            show lanna euforica at right with dissolve
            "La luz de la tarde baña el patio de San Judas con un dorado cálido. Lanna está sentada sobre el césped, con las rodillas dobladas y el cuaderno apoyado sobre ellas, completamente absorta."
            "Tiene una mancha de ocre en la mejilla y un par de hojas secas enredadas en el cabello. Al verte acercarte, levanta la vista con una sonrisa brillante."
            la "¡Dante! ¡Llegas justo a tiempo! La luz sobre los arcos de piedra está increíble."
            show dante amable at left
            d "Verte sonreír así vale más que diez informes clínicos, Lanna. ¿Qué estás dibujando?"
            show lanna impredecible at right
            la "Un paisaje sin rejas. Si ajustas un poco la perspectiva desde aquí abajo, los muros del hospital desaparecen detrás de los árboles y parece un jardín de Mirador."
            "Te hace una seña para que te sientes a su lado sobre el césped tibio. El olor a tierra húmeda y grafito te hace olvidar por un instante que estás dentro de un psiquiátrico."
            la "Cuando era pequeña y vivía en Mirador, mi padre me decía que los pintores tienen suerte porque pueden corregir el mundo borrando lo que no les gusta."
            show lanna decaida at right
            la "Lástima que en la vida real la goma de borrar no funcione con los errores... ni con las adicciones."
            menu:
                "¿Cómo le respondes bajo la luz de la tarde?"
                "Limpiarle suavemente la mancha de ocre de la mejilla":
                    show dante amable at left
                    "Extiendes la mano y rozas su mejilla con el pulgar para quitarle el polvo ocre. Lanna se queda inmóvil, sorprendida, y sus mejillas se tiñen de un rubor cálido."
                    d "No necesitas borrar nada de tu pasado para empezar un buen dibujo hoy, Lanna."
                    $ mod_carino("lanna", 6)
                    $ mod_stat("cordura", 4)
                    show lanna euforica at right
                    la "...Eres peligroso, doctor Dante. Si me hablas así, voy a querer quedarme en este patio toda la tarde."
                "Preguntarle por sus días felices en Mirador":
                    show dante amable at left
                    d "Cuéntame cómo era tu taller en Mirador antes de todo esto. Quiero imaginarlo contigo."
                    $ mod_carino("lanna", 4)
                    $ mod_stat("cordura", 2)
                    show lanna euforica at right
                    la "Tenía un ventanal enorme que daba al puerto. Olor a trementina, música de vinilo vieja y tazas de café frío por todas partes. Algún día te invitaré uno."
                "Mantener la charla en su progreso terapéutico":
                    show dante neutral at left
                    d "Es un gran avance que puedas transformar este entorno en algo sereno mediante el dibujo."
                    $ mod_carino("lanna", 1)
                    show lanna impredecible at right
                    la "Siempre tan correcto. A veces me gustaría ver qué hay debajo de esa bata blanca tan impecable."
            "Pasan el resto de la tarde compartiendo silencio cómodo mientras Lanna termina el sombreado de los árboles."
        else:
            show lanna euforica at right with dissolve
            la "Estoy repasando las sombras de los arcos antes de que caiga el sol. Quédate un minuto si tienes tiempo, doctor."
            d "Disfruta de la luz de la tarde, Lanna."

    elif acto == 2:
        if "lanna_patio_a2" not in flags:
            $ flags.add("lanna_patio_a2")
            show lanna frustrada at right with dissolve
            "Encuentras a Lanna de pie frente a un árbol del patio, mirando su cuaderno con el ceño fruncido."
            d "Lanna, ¿todo bien? Pareces tensa."
            show lanna decaida at right, ddlc_shake
            la "Estaba dibujando la corteza del árbol, Dante... pero la savia que dibujé empezó a verse roja, y el papel se humedeció solo."
            "Al mirar la hoja, notas que los surcos del tronco forman un patrón casi idéntico a un código de barras y una palabra repetida en minúsculas."
            $ txt_patio = glitch_text("mirador_no_existe // san_judas_root", 1)
            la "'[txt_patio]'. ¿Por qué dice que Mirador no existe, Dante? Yo estuve allí. Recuerdo el olor del mar."
            $ mod_stat("cordura", -4)
            menu:
                "¿Cómo la tranquilizas?"
                "Recordarle detalles concretos de Mirador que ella te contó":
                    show dante amable at left
                    d "Claro que existe, Lanna. Tu taller con el ventanal al puerto, las escalinatas al atardecer. Nadie puede borrar tus recuerdos."
                    $ mod_carino("lanna", 5)
                    $ mod_stat("cordura", 2)
                    show lanna decaida at right, ddlc_reset
                    la "Gracias por recordármelo... A veces siento que si no lo digo en voz alta, se desvanece."
                "Observar el texto del cuaderno más de cerca":
                    show dante pensativo at left
                    d "Espera... esta secuencia apunta a una clave interna del hospital."
                    $ mod_carino("lanna", 2)
                    $ mod_stat("cordura", -3)
                    if "lanna_patio_a2_pista" not in flags:
                        $ flags.add("lanna_patio_a2_pista")
                        $ pistas_ala_norte += 1
        else:
            show lanna decaida at right with dissolve
            la "Mirador existe, Dante. El puerto, las farolas, el olor a trementina... No voy a dejar que se borre."
            d "Así es, Lanna. Aférrate a lo que es tuyo."

    else:
        # Acto 3 Bucle 1
        if "lanna_patio_a3" not in flags:
            $ flags.add("lanna_patio_a3")
            show lanna frustrada at right, ddlc_glitch
            "El patio está teñido de un silencio antinatural. No cantan los pájaros."
            la "¡Dante, no mires al cielo! Las nubes no se están moviendo, son pinceladas fijas que alguien pegó ahí."
            show lanna decaida at right, ddlc_tint_red
            la "Mis cuadros en la habitación están sangrando por los bordes. Lisbeth pasó por aquí hace un minuto y ni siquiera dejó huellas en el barro."
            $ mod_stat("cordura", -5)
            $ mod_carino("lanna", 3)
            d "Quédate cerca de mí, Lanna. No dejes que el miedo te aísle."
        else:
            show lanna decaida at right, ddlc_tint_red with dissolve
            la "Este silencio pesa demasiado, Dante. Volvamos adentro."

    hide lanna with dissolve
    return


# -----------------------------------------------------------------------------
# EVENTO DE HABITACIÓN (Pabellón C — Cuadros que sangran y códigos)
# -----------------------------------------------------------------------------
label evento_habitacion_lanna:

    scene bg_habitaciones with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.0
    show dante pensativo at left with dissolve

    "Llegas al ala del Pabellón C. La puerta de la habitación de Lanna está entreabierta, y un fuerte olor a pigmento mineral y humedad se escapa hacia el corredor."

    if bucle == 2 or lisbeth_eliminada:
        if "lanna_hab_b2" not in flags:
            $ flags.add("lanna_hab_b2")
            show lanna decaida at right, ddlc_deform with dissolve
            "Al entrar, te quedas helado. Las paredes blancas de la habitación están cubiertas de bocetos pegados con cinta adhesiva. Todos muestran a las pacientes del hospital, pero cada dibujo tiene el rostro ligeramente desplazado o partido por líneas horizontales."
            la "Sabía que vendrías a ver esto, Dante."
            show dante sorprendido at left
            d "Lanna... ¿cuánto tiempo llevas sin dormir para hacer todo esto?"
            show lanna frustrada at right, ddlc_glitch
            la "No los hice todos hoy. Algunos aparecieron cuando desperté. Mira el del centro."
            "En el centro de la pared hay un lienzo improvisado con una sábana vieja. Muestra el comedor de San Judas con cuatro sillas ocupadas... y una quinta silla volcada en medio de un borrón negro furioso."
            la "No recuerdo su nombre, Dante. Pero mi mano recuerda exactamente la curva de su sonrisa falsa. Y ahora Emma... Emma se sienta en el pasillo mirando hacia mi puerta."
            $ mod_stat("cordura", -4)
            menu:
                "¿Qué decides hacer en su habitación?"
                "Ayudarla a descolgar los bocetos más perturbadores antes de la ronda":
                    show dante amable at left
                    d "Si la Hermana Nathaly ve esto, te encerrará en aislamiento. Déjame guardar los más importantes en mi maletín."
                    $ mod_carino("lanna", 5)
                    $ mod_stat("cordura", 2)
                    if "lanna_hab_b2_pista" not in flags:
                        $ flags.add("lanna_hab_b2_pista")
                        $ pistas_ala_norte += 1
                    show lanna impredecible at right, ddlc_reset
                    la "Guarda el del Ala Norte. El que tiene la cerradura roja. Lo vas a necesitar."
                "Estudiar las deformaciones de los dibujos":
                    show dante pensativo at left
                    d "Es como si estuvieras retratando fallos de memoria del propio edificio."
                    $ mod_carino("lanna", 3)
                    $ mod_stat("cordura", -3)
        else:
            show lanna decaida at right, ddlc_deform with dissolve
            la "Guarda bien esos bocetos, Dante. No dejes que Emma ni Nathaly los encuentren."
            d "Están seguros conmigo, Lanna."
        hide lanna with dissolve
        return

    # === BUCLE 1 ===
    if acto == 1:
        if "lanna_hab_a1" not in flags:
            $ flags.add("lanna_hab_a1")
            show lanna impredecible at right with dissolve
            "La habitación de Lanna es pequeña pero sorprendentemente ordenada, salvo por el escritorio junto a la ventana, donde decenas de bocetos al carboncillo se apilan por colores y sombras."
            la "¡Pasa, Dante! No le digas a la jefa de enfermeras que me metiste aquí o me confiscarán hasta los zapatos."
            show dante amable at left
            d "Solo vine a comprobar que estuvieras cómoda en el Pabellón C. Tienes mucho talento acumulado en esta mesa."
            "Tomas uno de los bocetos: es una vista nocturna de Mirador, con luces cálidas reflejadas en el asfalto mojado."
            show lanna decaida at right
            la "Ese lo hice intentando recordar quién era yo antes de las pastillas. Antes de que todo se volviera ruido blanco."
            show lanna euforica at right
            la "Pero hoy, por primera vez en años, siento que puedo volver a empezar. Gracias a ti."
            $ mod_carino("lanna", 4)
            $ mod_stat("cordura", 2)
            d "El mérito es todo tuyo, Lanna. Cuida ese sueño y no trasnoches."
        else:
            show lanna impredecible at right with dissolve
            la "Sigo ordenando los bocetos de Mirador por si alguien viene a revisar la habitación."
            d "Descansa un poco cuando termines, Lanna."

    elif acto == 2:
        if "lanna_hab_a2" not in flags:
            $ flags.add("lanna_hab_a2")
            show lanna frustrada at right, ddlc_shake with dissolve
            "Apenas cruzas el umbral, ves que Lanna está de rodillas junto a la cama, mirando con horror una serie de hojas esparcidas por el suelo."
            d "Lanna, ¿qué pasó?"
            show lanna decaida at right, ddlc_tint_red
            la "Mira las pinturas... ¡están sangrando, Dante! Yo solo usé tiza pastel azul y carbón, ¡te lo juro!"
            "Te agachas a recoger una hoja. Una sustancia espesa, tibia y de color carmesí oscuro resbala por el centro del papel, borrando el rostro de un retrato. Donde el líquido rojo se seca, deja trazos que forman palabras."
            $ txt_hab = glitch_text("PABELLON_C // SUJETO_05 // NO_MIRAR_ATRAS", 2)
            d "'[txt_hab]'... Esto no es tiza."
            show lanna frustrada at right, ddlc_reset
            la "Alguien está usando mis manos cuando duermo, o alguien está cambiando mis dibujos por estos mensajes. En el pasillo del Ala Norte vi estas mismas manchas detrás de la reja."
            $ mod_stat("cordura", -5)
            if "lanna_hab_a2_pista" not in flags:
                $ flags.add("lanna_hab_a2_pista")
                $ pistas_ala_norte += 1
            menu:
                "¿Cómo reaccionas?"
                "Abrazarla para detener su temblor":
                    show dante amable at left
                    "La rodeas con los brazos hasta que su respiración agitada empieza a ceder."
                    d "No estás loca, Lanna. Alguien en este hospital está jugando con nuestras mentes, y vamos a averiguar quién es."
                    $ mod_carino("lanna", 6)
                    show lanna decaida at right
                    la "No me sueltes todavía... Si cierro los ojos siento que me caigo del borde."
                "Recoger las hojas manchadas como prueba":
                    show dante pensativo at left
                    d "Voy a analizar esto en mi consultorio. Quédate en tu habitación con la puerta cerrada."
                    $ mod_carino("lanna", 2)
                    $ mod_stat("cordura", -2)
        else:
            show lanna decaida at right with dissolve
            la "Ya guardé todas las tizas bajo llave. No quiero volver a ver ese rojo en el papel."
            d "Haces bien, Lanna. Cierra con pestillo por la noche."

    else:
        # Acto 3 Bucle 1
        if "lanna_hab_a3" not in flags:
            $ flags.add("lanna_hab_a3")
            show lanna frustrada at right, ddlc_glitch with dissolve
            "La habitación está casi a oscuras. Los bocetos en las paredes vibran como si hubiera una corriente eléctrica detrás del yeso."
            la "¡Dante, no deberías haber entrado! ¡El cuarto ya no tiene fondo!"
            show lanna decaida at right, ddlc_deform
            la "Mira la ventana. Ya no da al patio... ¡solo hay números bajando por el cristal! Lisbeth me dijo que pronto mi expediente se cerrará para siempre."
            $ mod_stat("cordura", -6)
            $ mod_carino("lanna", 3)
            d "¡Lanna, mírame! ¡Salgamos de aquí ahora mismo!"
        else:
            show lanna decaida at right, ddlc_deform with dissolve
            la "No nos quedemos dentro de esta habitación, Dante. Las paredes siguen vibrando."

    hide lanna with dissolve
    return


# -----------------------------------------------------------------------------
# EVENTO DE PLANTA ALTA (Grietas del Ala Norte y Costuras de la Simulación)
# -----------------------------------------------------------------------------
label evento_planta_alta_lanna:

    scene bg_planta_alta with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.0
    show dante pensativo at left with dissolve

    "En el silencio polvoriento de la planta alta, lejos de las rondas habituales de la Hermana Nathaly, escuchas el rasgueo rápido de un carboncillo sobre madera."

    if bucle == 2 or lisbeth_eliminada:
        if "lanna_planta_b2" not in flags:
            $ flags.add("lanna_planta_b2")
            show lanna impredecible at right, ddlc_deform with dissolve
            "Lanna está frente a una pared desconchada donde la pintura vieja se ha levantado, revelando ladrillos grises... y algo más: detrás del ladrillo roto no hay mortero, sino una superficie plana y fría."
            la "Ven a ver esto, Dante. Aquí es donde el artista se quedó sin presupuesto."
            show dante sorprendido at left
            d "¿De qué hablas?"
            show lanna frustrada at right, ddlc_glitch
            la "Pinté este mismo rincón hace dos semanas en mi cabeza. El Ala Norte empieza justo detrás de este muro falso. Y mira..."
            "Lanna pasa la mano por la grieta. El aire alrededor de sus dedos parece pixelarse brevemente."
            la "Aquí es donde guardan los expedientes originales. Los que dicen qué le pasó realmente a Emma en el incendio, por qué internaron a Jude... y por qué yo pinté este hospital antes de pisarlo."
            $ mod_stat("cordura", -4)
            $ mod_carino("lanna", 4)
            if "lanna_planta_b2_pista" not in flags:
                $ flags.add("lanna_planta_b2_pista")
                $ pistas_ala_norte += 1
            d "Si Emma está protegiendo este lugar para que nadie salga, la respuesta para detener el bucle está ahí adentro."
            show lanna euforica at right, ddlc_reset
            la "Entonces no nos detengamos. Pinta el camino conmigo, Dante."
        else:
            show lanna impredecible at right, ddlc_deform with dissolve
            la "La grieta sigue detrás de la pintura desconchada. Cuando tengas cómo abrir el Ala Norte, ya sabes dónde empieza."
            d "No lo olvidaré, Lanna. Volvamos abajo antes de la ronda."
        hide lanna with dissolve
        return

    # === BUCLE 1 ===
    if acto <= 2:
        if "lanna_planta_a12" not in flags:
            $ flags.add("lanna_planta_a12")
            show lanna impredecible at right with dissolve
            "Encuentras a Lanna sentada en el alféizar de la ventana de la planta alta, observando el tejado del Ala Norte al otro lado del patio interior."
            d "Está prohibido subir hasta aquí, Lanna. Si el Sr. Gonzales o Nathaly te encuentran, tendré que dar explicaciones."
            show lanna decaida at right
            la "El Sr. Gonzales me dejó pasar sin decir nada. Creo que él también sabe que desde aquí arriba se ve la verdad."
            "Señala hacia el ala clausurada, cuyas ventanas están tapiadas con tablones de madera oscura."
            la "Cuando vivía en Mirador y sufría esos ataques de manía, pintaba exactamente esa torre de ladrillo rojo. Pintaba la tercera ventana contando desde la izquierda... porque detrás de ella hay un cuarto lleno de camillas y cables."
            show dante sorprendido at left
            d "¿Cables? Esto es un hospital psiquiátrico antiguo, Lanna."
            show lanna frustrada at right
            la "No son cables médicos, Dante. Son hilos que bajan desde el techo y se conectan a la cabeza de los que duermen ahí. Por eso vine a dar aquí... porque mis cuadros estaban revelando algo que nadie debía ver."
            $ mod_stat("cordura", -3)
            $ mod_carino("lanna", 4)
            if "lanna_planta_a12_pista" not in flags:
                $ flags.add("lanna_planta_a12_pista")
                $ pistas_ala_norte += 1
            menu:
                "¿Qué le respondes mirando hacia el Ala Norte?"
                "Prometerle que investigarás el Ala Norte por ambos":
                    show dante amable at left
                    d "No voy a dejarte cargar con esa visión tú sola. Voy a descubrir qué hay detrás de esa tercera ventana."
                    $ mod_carino("lanna", 5)
                    show lanna euforica at right
                    la "Gracias, Dante... Saber que no estoy gritándole a una pared vacía me devuelve el aire."
                "Aconsejarle bajar antes de que empeore su ansiedad":
                    show dante pensativo at left
                    d "Mirar esa torre solo alimenta tu angustia. Bajemos al patio."
                    $ mod_carino("lanna", 1)
        else:
            show lanna decaida at right with dissolve
            la "La tercera ventana sigue tapiada desde aquí arriba. Ten cuidado si logras entrar al Ala Norte, Dante."
            d "Bajemos antes de que suba alguien, Lanna."

    else:
        # Acto 3 Bucle 1
        if "lanna_planta_a3" not in flags:
            $ flags.add("lanna_planta_a3")
            show lanna frustrada at right, ddlc_tint_red with dissolve
            "La planta alta parece un pasillo infinito que se repite en espejo. Lanna está de pie frente a una puerta cerrada con cadenas."
            $ txt_planta = glitch_text("ACCESO DENEGADO // SOLO TÚ Y LISBETH", 2)
            la "¡Mira las cadenas, Dante! ¡Tienen letras grabadas en el hierro: '[txt_planta]'!"
            show lanna decaida at right, ddlc_glitch
            la "Ella quiere quedarse contigo a solas en el expediente. Si nos borra a todas, nadie más volverá a pintar los pasillos."
            $ mod_stat("cordura", -6)
            $ mod_carino("lanna", 4)
            d "Nadie va a borrar a nadie mientras yo siga teniendo el control de mis decisiones, Lanna."
        else:
            show lanna decaida at right, ddlc_glitch with dissolve
            la "Las cadenas siguen brillando con ese texto en rojo. Alejémonos de esta puerta por ahora."

    hide lanna with dissolve
    return


# -----------------------------------------------------------------------------
# FINALES DE LANNA (Bueno y Trágico)
# -----------------------------------------------------------------------------
label final_lanna_bueno:

    $ hud_visible = False
    scene bg_casa with fade
    play music "audio/bgm_casa.ogg" if_changed fadein 1.5
    "Meses después de que las puertas del Ala Norte se abrieran y el expediente de San Judas saliera a la luz..."
    "La luz de la tarde entra por un ventanal amplio en la Colonia Bohemia de Mirador, trayendo consigo el olor salino del puerto y el aroma limpio de la trementina y el lino."

    show dante amable at left with dissolve
    show lanna euforica at right with dissolve

    "Lanna está frente a un caballete grande, con el cabello recogido de cualquier manera y una sonrisa serena que hace mucho no necesitaba pastillas para sostenerse."
    la "No te muevas todavía, Dante. Solo me falta un toque de azul cobalto en la solapa."
    d "Llevas diciendo 'solo un toque' desde hace cuarenta minutos, Lanna. Se va a enfriar el café."
    show lanna impredecible at right
    la "Un buen artista nunca apresura el último trazo. Además, después de todo lo que sobrevivimos en ese maldito pabellón, tengo derecho a admirar mi modelo favorito todo el tiempo que quiera."
    "Gira el caballete hacia ti."
    "Sobre el lienzo no hay pasillos oscuros, ni códigos imposibles, ni sangre en los márgenes. Hay un jardín bañado de sol, cinco siluetas caminando libres hacia la salida, y tu retrato en primer plano bajo un cielo despejado."
    show lanna decaida at right
    la "A veces, cuando llueve muy fuerte, todavía me pregunto si alguna de aquellas líneas de código volverá a aparecer en la esquina de una tela."
    show dante amable at left
    "Te acercas y tomas su mano manchada de pintura, entrelazando tus dedos con los suyos."
    d "Y si alguna vez pasa, la pintaremos encima juntos hasta que solo quede color real."
    show lanna euforica at right
    la "Trato hecho, doctor. Aunque aquí afuera prefiero llamarte simplemente Dante."
    "FINAL BUENO DE LANNA — El Lienzo Sin Cadenas."
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return


label final_lanna_tragico:

    $ hud_visible = False
    scene bg_habitaciones with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.5
    "El Pabellón C permanece en silencio absoluto, salvo por un rasgueo rápido y desesperado contra la pared de concreto."

    show dante sorprendido at left with dissolve
    show lanna frustrada at right, ddlc_deform with dissolve

    "Cuando abres la puerta de su habitación, el olor a metal y humedad te golpea el rostro. Lanna está de rodillas frente al muro, usando sus propias uñas rotas para trazar líneas sobre el yeso."
    d "¡Lanna! ¡Detente, te estás lastimando las manos!"
    show lanna euforica at right, ddlc_glitch
    $ txt_trag = glitch_text("0x05 // NO_PUEDO_SALIR // MIRADOR_404", 2)
    la "¡Shhh! ¡Casi termino! ¡Si no completo el contorno de la puerta antes de que cambie el día, volverán a apagar la luz!"
    la "Mira, Dante... '[txt_trag]'. Lo pinté exactamente igual que el primer día. ¡¿Por qué no se abre?!"
    show dante pensativo at left
    d "Lanna, mírame. Soy yo. Ya no hay nada detrás de esa pared."
    show lanna decaida at right, ddlc_tint_red
    "Lanna gira lentamente la cabeza. Sus ojos están vacíos, reflejando únicamente la estática blanca de un lienzo que se ha quedado sin pigmento."
    la "¿Dante...? Qué raro. Tu rostro se está borrando de mi memoria otra vez... ¿De qué color eran tus ojos?"
    "Vuelve a girarse hacia la pared, murmurando números y trazando el hueco de una quinta silla que nadie más recuerda."
    "FINAL TRÁGICO DE LANNA — Prisionera del Boceto."
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return
