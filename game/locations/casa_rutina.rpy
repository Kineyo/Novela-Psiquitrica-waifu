## ============================================================================
## RUTINAS EN LA CASA DEL DR. DANTE (Mañana y Noche)
## Labels requeridos por day_loop.rpy:
##   - rutina_manana_casa
##   - rutina_noche_casa
## ============================================================================

label rutina_manana_casa:
    scene bg_casa with fade
    play music "audio/bgm_casa.ogg" fadein 1.2

    if bucle == 2:
        show dante pensativo at left, ddlc_reset with dissolve
        if dia == 1:
            "6:45 AM. Despiertas con un zumbido agudo detrás de los ojos. El reloj de la mesita marca la hora exacta de tu primer día... pero las sábanas huelen a humo frío y antiséptico."
            d "¿Otra vez el día uno...? No. Ya estuve aquí. Recuerdo las carpetas, recuerdo el Pabellón C... pero falta un nombre en mi cabeza."
            $ mod_stat("cordura", -5)
        elif acto == 1:
            if dia % 2 == 0:
                "6:45 AM. La luz que entra por la persiana parece congelada en un ángulo imposible, como si alguien hubiera pintado la mañana sobre un lienzo."
                show dante pensativo at left, ddlc_shake
                d "Día [dia] de este segundo ciclo. Recuerdo el primer bucle con demasiada claridad, pero en cuanto intento fijar el cuarto expediente, la tinta se vuelve borrosa."
            else:
                "6:45 AM. Te despiertas antes de que suene la alarma. En el silencio del departamento todavía resuena el eco del reinicio."
                d "Día [dia]. Todo repite su compás inicial, aunque Emma me observa sabiendo exactamente lo que ocurrió antes."
        elif acto == 2:
            if dia % 2 == 0:
                "6:45 AM. El espejo del baño tarda una fracción de segundo en devolver tu reflejo. Cada mañana de este segundo bucle se siente ligeramente fuera de fase."
                show dante pensativo at left, ddlc_shake
                d "Día [dia] del segundo ciclo. La memoria del primer bucle pesa cada vez más, y el espacio vacío en el Pabellón C empieza a notarse en todos."
            else:
                "6:45 AM. El cielo tras la ventana no cambia de tono entre la madrugada y el amanecer, como una fotografía fija."
                d "Día [dia]. Siento una mirada dulce y quebrada observándome desde el otro lado de la pantalla, intentando mantener este lugar intacto."
        else:
            if dia % 2 == 1:
                "6:45 AM. Las paredes del departamento vibran con un zumbido eléctrico suave. El segundo ciclo se acerca a su límite."
                show dante sorprendido at left, ddlc_shake
                d "Día [dia]. Recuerdo cómo colapsó todo la primera vez... y sé que esta vez depende de mí no repetir el mismo final."
            else:
                "6:45 AM. El aire de la cocina huele a ozono y papel viejo. Cada objeto parece estar colocado por alguien que teme perderte."
                show dante pensativo at left, ddlc_shake
                d "Día [dia] del segundo ciclo. Falta poco para el cierre, y el expediente de Emma sostiene todo el hospital como un muro frágil."
        if emma_consciente:
            if dia == 4 and "b2_nota_emma_d4" not in flags:
                $ flags.add("b2_nota_emma_d4")
                "Sobre la mesa del desayuno hay una taza de té todavía tibia. Nadie más tiene llave de tu departamento."
                $ _msg_emma = glitch_text("No hace falta que salgas hoy, Dante. Aquí estás a salvo.", 1)
                "En una servilleta doblada lees con caligrafía temblorosa: \"[_msg_emma]\""
            elif dia == 8 and "b2_nota_emma_d8" not in flags:
                $ flags.add("b2_nota_emma_d8")
                "Junto a tu maletín encuentras un pequeño separador de libro azul que no estaba anoche."
                $ _msg_emma = glitch_text("Por favor, no mires demasiado tiempo detrás de la puerta C-04.", 1)
                "En el reverso alguien escribió con pulso suave: \"[_msg_emma]\""
            elif dia == 12 and "b2_nota_emma_d12" not in flags:
                $ flags.add("b2_nota_emma_d12")
                "El reloj de la sala marca las 6:45 AM aunque las manecillas no se mueven. Sobre la encimera descansa una taza intacta."
                $ _msg_emma = glitch_text("Solo quedan unos días, Dante. Quédate conmigo si el mundo vuelve a romperse.", 2)
                "En el vapor del cristal aparece escrito al revés: \"[_msg_emma]\""
    elif acto == 1:
        show dante neutral at left, ddlc_reset with dissolve
        if dia == 1:
            "6:45 AM. El sol matinal se filtra por las persianas de tu departamento. Es tu primera mañana real de consultas tras la inducción de ayer."
            d "Día [dia] en el Hospital Psiquiátrico San Judas. Hora de empezar con los expedientes."
        elif dia == 2:
            "6:45 AM. El café recién hecho llena la cocina de un aroma reconfortante mientras repasas mentalmente las primeras impresiones de ayer."
            d "Día [dia]. Todavía estoy midiendo los silencios de cada paciente."
        elif dia == 3:
            "6:45 AM. Una brisa fresca entra por la ventana entreabierta. La ciudad despierta lejos de los muros grises del hospital."
            d "Día [dia] en San Judas. Toca prepararse antes de volver al consultorio."
        elif dia == 4:
            "6:45 AM. Te abotonas la camisa frente al espejo. A estas alturas de la semana ya conoces el ritmo estricto de los pasillos."
            d "Día [dia]. Cada sesión deja entrever algo más bajo la superficie."
        else:
            "6:45 AM. Terminas la semana laboral con la sensación de que el hospital guarda más preguntas que respuestas."
            d "Día [dia] en San Judas. Veamos qué ocurre hoy en consulta."
    elif acto == 2:
        show dante pensativo at left, ddlc_reset with dissolve
        if dia == 6:
            "6:45 AM. Te cuesta distinguir si dormiste tres horas o tres minutos. El espejo del baño te devuelve la imagen de unas ojeras más marcadas."
            d "Día [dia]. Algo no encaja en San Judas... y cada noche siento que los expedientes pesan más sobre mi escritorio."
        elif dia == 7:
            "6:45 AM. La alarma suena como un zumbido metálico. Desayunas de pie mientras las sombras de las persianas cruzan la mesa."
            d "Día [dia]. Las historias de Santa Clara empiezan a repetirse demasiado entre las pacientes como para ser una coincidencia."
        elif dia == 8:
            "6:45 AM. La cafetera gotea despacio en la cocina en penumbra. Sientes la garganta seca desde que abriste los ojos."
            d "Día [dia]. La Hermana Nathaly oculta algo, y el Ala Norte sigue siendo la pieza que nadie quiere nombrar."
        elif dia == 9:
            "6:45 AM. El cielo amanece cubierto de nubes bajas. Te frotas las sienes antes de buscar tu maletín."
            d "Día [dia]. Cada carpeta abierta parece acercarme a un límite que no debería cruzar... pero tampoco puedo detenerme."
        else:
            "6:45 AM. La luz gris del amanecer apenas aclara la sala. Tu pulso va más rápido de lo habitual antes siquiera de salir."
            d "Día [dia]. Hoy debo prestar atención a cada detalle en el hospital."
    else:
        show dante sorprendido at left, ddlc_shake with dissolve
        if dia == 11:
            "6:45 AM. Las persianas están cerradas, pero una claridad rojiza se cuela por las rendijas. El zumbido eléctrico del hospital parece haberte seguido hasta casa."
            $ _msg_act3 = glitch_text("El expediente te espera, doctor.", 2)
            "Tu teléfono vibra una sola vez sin remitente: \"[_msg_act3]\""
        elif dia == 12:
            "6:45 AM. El techo de tu dormitorio parece más alto de lo normal. Durante un segundo jurarías haber oído pasos en el pasillo exterior."
            $ _msg_act3 = glitch_text("No llegues tarde a mi consulta.", 2)
            "La pantalla del televisor apagado refleja un instante la frase: \"[_msg_act3]\""
        elif dia == 13:
            "6:45 AM. El café se enfría apenas lo sirves. Cada ruido de la calle suena distante, como detrás de un cristal grueso."
            $ _msg_act3 = glitch_text("Ya casi no queda espacio para las demás.", 2)
            "Al recoger las llaves, ves esa línea escrita en el polvo de la consola: \"[_msg_act3]\""
        else:
            "6:45 AM. Tu habitación parece suspendida en un silencio absoluto. Sientes que hoy el reloj del hospital marcará un punto de no retorno."
            $ _msg_act3 = glitch_text("Hoy cerraremos el archivo definitivo, Dante.", 3)
            "Tu teléfono se enciende solo con un único mensaje en pantalla: \"[_msg_act3]\""

    menu:
        "¿Cómo empiezas la mañana en casa?"

        "Preparar un desayuno completo y café (+Comida)":
            if bucle == 2 or acto == 3:
                show dante pensativo at left, ddlc_reset
                "Calientas pan y sirves café negro. Al primer sorbo percibes un regusto metálico, casi como tinta vieja, aunque logras terminar el plato."
                $ mod_stat("comida", 18)
            else:
                show dante amable at left, ddlc_reset
                "Preparas huevos, pan tostado y café cargado. Recuperas energía para afrontar la jornada clínica."
                $ mod_stat("comida", 22)

        "Repasar las notas del Ala Norte y los expedientes":
            show dante pensativo at left, ddlc_reset
            if bucle == 2:
                "Abres tu libreta de apuntes. Varias páginas del primer bucle están tachadas con fuerza; en el margen izquierdo alguien escribió: 'EMMA TE CUIDA'."
                $ mod_stat("cordura", -4)
            elif pistas_ala_norte > 0:
                "Reordenas las [pistas_ala_norte] pistas que has reunido hasta ahora sobre el Ala Norte. Cada dato apunta a un encubrimiento mucho mayor de lo que admite la Hermana Nathaly."
                $ mod_stat("cordura", -2)
            else:
                "Revisas tus apuntes preliminares sobre las cinco pacientes. Todavía te faltan piezas para entender qué ocurrió realmente en el Ala Norte."
            $ flags.add("repaso_manana_hecho")

        "Dormitar quince minutos más antes de salir (+Sueño)":
            show dante neutral at left, ddlc_reset
            if bucle == 2 or acto == 3:
                "Cierras los ojos un instante, pero entre el sueño y la vigilia escuchas el sonido de una puerta metálica cerrándose."
                $ mod_stat("sueno", 12)
                $ mod_stat("cordura", -1)
            elif acto == 2:
                "Cierras los ojos unos minutos; aunque el descanso es ligero, logras despejar algo la pesadez de la mañana."
                $ mod_stat("sueno", 12)
            else:
                "Te permites unos minutos extra de descanso en el sofá antes de abotonarte la bata."
                $ mod_stat("sueno", 15)

    "Tomas tu maletín y el abrigo carmesí. Es hora de dirigirte al Hospital Psiquiátrico San Judas."
    return


label rutina_noche_casa:
    scene bg_casa with fade
    play music "audio/bgm_casa.ogg" fadein 1.5

    if bucle == 2:
        show dante pensativo at left, ddlc_reset with dissolve
        if acto == 1:
            "10:30 PM. Regresas a casa bajo una lluvia silenciosa que no moja las ventanas. El pasillo de tu edificio parece repetirse un segundo más de lo debido."
        elif acto == 2:
            "10:45 PM. Subes las escaleras de tu edificio contando los peldaños por pura inercia. En cada descanso jurarías haber pasado ya por la misma puerta."
        else:
            "11:00 PM. La ciudad fuera de tu ventana parece apagada, como un fondo sin terminar. Sientes el zumbido del hospital vibrando en tus muñecas."
        if emma_consciente and dia % 2 == 1:
            "Al encender la luz de la sala, la sombra de tu propia silueta tarda medio segundo en acomodarse en la pared."
    elif acto == 1:
        show dante neutral at left, ddlc_reset with dissolve
        if dia % 2 == 1:
            "10:15 PM. Cierras la puerta tras un día intenso en el hospital. El silencio del departamento ayuda a ordenar los pensamientos."
        else:
            "10:20 PM. Dejas el maletín junto a la entrada y te aflojas el abrigo. Todavía repasas mentalmente las frases que escuchaste hoy en consulta."
    elif acto == 2:
        show dante pensativo at left, ddlc_reset with dissolve
        if dia % 2 == 0:
            "10:40 PM. El cansancio te pesa en los hombros, pero la mente sigue dando vueltas a las contradicciones de tus pacientes y al hermetismo de la directora."
        else:
            "10:50 PM. Regresas tarde al departamento con olor a papel antiguo y desinfectante impregnado en la bata."
    else:
        show dante sorprendido at left, ddlc_shake with dissolve
        if dia == 11:
            "11:11 PM. Todos los relojes del departamento marcan exactamente la misma hora congelada. Sientes el pulso en las sienes."
        elif dia == 12:
            "11:24 PM. Al cruzar el umbral, la luz del pasillo parpadea tres veces antes de apagarse sola."
        elif dia == 13:
            "11:42 PM. Las manecillas del reloj de pared avanzan y retroceden un segundo en bucle, como si el día se negara a terminar."
        else:
            "11:58 PM. El departamento entero está sumido en una quietud irreal. Sabes que mañana será el desenlace."

    menu:
        "Antes de acostarte, ¿qué decides hacer?"

        "Cocinar una cena caliente (+Comida)":
            if bucle == 2 or acto == 3:
                "Cocinas algo sencillo casi en piloto automático. La comida te devuelve fuerzas, aunque la cocina se siente extrañamente fría."
                $ mod_stat("comida", 20)
                $ mod_stat("cordura", 2)
            else:
                "Preparas una cena ligera y tomas un vaso de agua tibia. Te sienta bien tras tantas horas de consulta."
                $ mod_stat("comida", 25)
                $ mod_stat("cordura", 2)

        "Despejar la mente y ordenar tus pensamientos (+Cordura)":
            show dante amable at left, ddlc_reset
            "Respiras hondo frente a la ventana abierta, separando tu criterio clínico de la presión del hospital hasta estabilizar el pulso."
            $ mod_stat("cordura", 12)

        "Analizar en silencio las pistas del hospital (Investigación)":
            if pistas_ala_norte >= 3 and "analisis_nocturno_ala_norte" not in flags:
                show dante pensativo at left, ddlc_reset
                "Conectas fechas de ingreso, partidas presupuestarias y testimonios. El patrón es innegable: el Ala Norte no fue clausurada por una epidemia, sino para ocultar experimentos."
                $ flags.add("analisis_nocturno_ala_norte")
                $ mod_stat("cordura", -3)
            else:
                show dante amable at left, ddlc_reset
                "Anotas tus impresiones clínicas del día con calma, separando tus emociones de los hechos."
                $ mod_stat("cordura", 5)

        "Ir directo a la cama (+Sueño)":
            "Dejas la bata sobre la silla y te acuestas sin encender más luces."
            $ mod_stat("sueno", 15)

    # -------------------------------------------------------------------------
    # FASE DE SUEÑO Y PESADILLAS NOCTURNAS
    # -------------------------------------------------------------------------
    if bucle == 2:
        scene bg_casa at ddlc_tint_red with fade
        $ mod_stat("sueno", 20)
        if dia <= 5:
            $ mod_stat("cordura", -2)
        elif dia <= 10:
            $ mod_stat("cordura", -3)
        else:
            $ mod_stat("cordura", -4)
        if dia == 1 or dia == 6 or dia == 11:
            "Cierras los ojos... pero no sueñas con tu vida anterior. Sueñas con el archivo abierto."
            if emma_consciente:
                show emma triste at center, ddlc_deform with dissolve
                if dia == 1:
                    e "Dante... ¿por qué sigues buscando respuestas fuera de nosotras?"
                    show emma nerviosa at center, ddlc_glitch with dissolve
                    $ _emma_night = glitch_text("La otra chica ya no está. Ahora yo sostengo las paredes para que nadie vuelva a herirnos.", 2)
                    e "[_emma_night]"
                elif dia == 6:
                    e "Cada vez que regresas al hospital miras esa puerta vacía en el Pabellón C."
                    show emma nerviosa at center, ddlc_glitch with dissolve
                    $ _emma_night = glitch_text("No intentes recuperar lo que se borró, por favor... aquí todavía podemos seguir a salvo.", 2)
                    e "[_emma_night]"
                else:
                    e "El segundo ciclo también se está agrietando, Dante. Lo noto en tu voz cuando hablas de las demás."
                    show emma nerviosa at center, ddlc_glitch with dissolve
                    $ _emma_night = glitch_text("No me obligues a reiniciar otra vez cuando llegue el día catorce.", 2)
                    e "[_emma_night]"
                hide emma with dissolve
            "Despiertas sobresaltado, con el pecho agitado y la sensación de que el día siguiente ya fue escrito."
        elif dia % 3 == 0:
            "Entre el sueño y la vigilia recorres un pasillo donde todas las puertas del Pabellón C tienen tu propio nombre grabado, excepto una cubierta de blanco."
            "Al despertar, tus manos aún tiemblan como si hubieras estado forcejeando con una cerradura."
        elif dia % 3 == 1:
            "Sueñas con un reloj de arena que vuelve a llenarse hacia arriba cada vez que está por caer el último grano. Alguien respira al otro lado del cristal."
            "Abres los ojos de madrugada con el sabor del café frío en los labios."
        else:
            "En sueños escuchas hojas pasándose solas sobre tu escritorio del consultorio, una y otra vez, saltándose siempre la cuarta carpeta."
            "Despiertas con la certeza de que el tiempo en San Judas está doblado sobre sí mismo."
    elif acto == 1:
        if dia % 3 == 1:
            "Duermes de un tirón durante siete horas. Por primera vez en la semana, los pasillos de San Judas no invaden tus sueños."
        elif dia % 3 == 2:
            "Descansas profundamente hasta el amanecer, aunque al abrir los ojos aún recuerdas fragmentos de las entrevistas del día."
        else:
            "Logras conciliar un sueño tranquilo y reparador. La calma de tu departamento te devuelve fuerzas para el día siguiente."
        $ mod_stat("sueno", 30)
    elif acto == 2:
        scene bg_casa at ddlc_shake with fade
        $ mod_stat("sueno", 22)
        $ mod_stat("cordura", -3)
        if dia == 6:
            "A mitad de la noche sueñas con un pasillo interminable iluminado por lámparas parpadeantes. Tras una puerta sellada, alguien golpea el vidrio con los nudillos."
            "Una voz infantil susurra entre estática: 'Santa Clara nunca cerró... solo nos trajeron aquí'."
            "Despiertas empapado en sudor frío."
        elif dia == 7:
            "Sueñas con camillas alineadas en la oscuridad de un sótano húmedo. Alguien tacha fechas en una libreta roja con trazo apresurado."
            "Te incorporas en la cama sintiendo el eco de pasos subiendo una escalera metálica."
        elif dia == 8:
            "Entre sueños ves un archivo ardiente en medio del patio. Las cenizas suben en lugar de caer y forman nombres incompletos."
            "Despiertas con el corazón golpeándote las costillas."
        elif dia == 9:
            "Sueñas que caminas hacia la puerta del Ala Norte, pero cada paso te devuelve al umbral de tu propio consultorio mientras una cerradura gira dos veces."
            "Abres los ojos con la respiración entrecortada."
        else:
            "Una pesadilla breve y densa te muestra las siluetas de tus cinco pacientes detrás de una mampara de cristal esmerilado."
            "Despiertas antes del amanecer, incapaz de volver a dormir."
    else:
        scene bg_casa at ddlc_tint_red with fade
        $ mod_stat("sueno", 15)
        $ mod_stat("cordura", -4)
        show lisbeth inquietante at center, ddlc_glitch with dissolve
        if dia == 11:
            $ _lis_night = glitch_text("Qué lindo duermes cuando crees que estás en tu propia casa, doctor.", 2)
            li "[_lis_night]"
            li "No te preocupes por las otras carpetas. Pronto solo quedará una línea en el expediente: tú y yo."
        elif dia == 12:
            $ _lis_night = glitch_text("¿Todavía buscas respuestas en papeles viejos, Dante?", 2)
            li "[_lis_night]"
            li "Cada puerta que abres en San Judas solo te acerca un poco más al centro de mi historia."
        elif dia == 13:
            $ _lis_night = glitch_text("Mañana el hospital ya no necesitará paredes ni horarios.", 2)
            li "[_lis_night]"
            li "Cuando caiga el último día, verás quién estuvo escribiendo tus pasos desde el principio."
        else:
            $ _lis_night = glitch_text("El límite del expediente está aquí, doctor.", 3)
            li "[_lis_night]"
            li "Duerme un poco más... mañana por la mañana decidirás si nos quedamos para siempre."
        hide lisbeth with dissolve
        "Abres los ojos de golpe. La habitación está vacía, pero tu respiración tarda minutos en estabilizarse."

    return
