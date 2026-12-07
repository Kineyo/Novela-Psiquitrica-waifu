## =============================================================================
## EXPEDIENTE CARMESÍ — STAFF, SECUNDARIOS, LORE DEL HOSPITAL Y FINALES GLOBALES
## Archivo exclusivo: game/routes/staff_lore.rpy
## Personajes usados (definidos en script.rpy): d, n, g, w, j, e, r, li, la
## =============================================================================


## -----------------------------------------------------------------------------
## 1. LORE DEL PROTAGONISTA: DR. DANTE (VÍNCULO CON SAN JUDAS Y SANTA CLARA)
## -----------------------------------------------------------------------------
label lore_dante_intro_dia(dia_actual, bucle_actual):

    if bucle_actual == 1:

        if dia_actual <= 5:
            # ACTO 1: El misterio de su vocación y los primeros ecos de infancia
            if dia_actual == 1:
                scene bg_pasillo with fade
                show dante pensativo at center with dissolve
                d "(Al cruzar las puertas de San Judas para mi primer día real de consultas, mi mano vuelve a rozar el bolsillo interior del abrigo carmesí.)"
                d "(Ahí dentro, doblada en cuatro, está la fotografía que encontré hace tres meses en el desván de mi madre adoptiva, poco después de su funeral.)"
                d "(Los bordes están ennegrecidos por fuego viejo. En ella aparece un niño de unos cinco años frente a una verja de hierro forjado, y detrás, medio borrado por la ceniza, un letrero: 'Anexo Santa Clara — San Judas'.)"
                show dante neutral at center
                d "(Nadie en mi familia mencionó jamás ese lugar. Cuando preguntaba por mis primeros años antes de los seis, solo recibía sonrisas tensas y cambios de tema.)"
                d "(Por eso acepté esta vacante en veinticuatro horas. No vine solo a curar expedientes... vine a averiguar por qué el nombre de este hospital me acelera el pulso.)"
                $ flags.add("dante_foto_santa_clara")

            elif dia_actual == 2:
                scene bg_pasillo with fade
                show dante pensativo at center with dissolve
                d "(Al caminar por el ala administrativa, el olor a cera de pino mezclado con antiséptico me golpea con una familiaridad absurda.)"
                d "(Sé exactamente qué baldosa del corredor cruje antes de pisarla. La tercera desde la esquina del archivo. ¿Cómo demonios sé eso si ayer fue mi primer día de consultas?)"
                show dante sorprendido at center
                d "(Me detengo frente a un espejo empañado del baño de médicos y me aparto el cabello detrás de la oreja izquierda. Ahí está la pequeña cicatriz pálida en forma de media luna que siempre creí producto de una caída infantil.)"
                d "(Anoche soñé con una camilla blanca, una lámpara circular y una voz de mujer diciendo: 'El sujeto infantil responde al estímulo carmesí. Reduzcan la memoria episódica'.)"
                $ mod_stat("cordura", -3)
                $ flags.add("dante_cicatriz_oreja")

            elif dia_actual == 3:
                scene bg_pasillo with fade
                show dante pensativo at center with dissolve
                d "(Vuelvo a detenerme antes de pisar la tercera baldosa desde la esquina del archivo. ¿Cómo demonios me sé de memoria este corredor si apenas llevo un par de días de consultas?)"
                if "dante_cicatriz_oreja" not in flags:
                    show dante sorprendido at center
                    d "(Al apartarme el cabello detrás de la oreja izquierda en el baño de médicos, noto esa pequeña cicatriz pálida en forma de media luna. Anoche soñé con una camilla blanca y una voz hablando del 'estímulo carmesí'.)"
                    $ mod_stat("cordura", -3)
                    $ flags.add("dante_cicatriz_oreja")
                else:
                    d "(Me rozo la cicatriz detrás de la oreja izquierda. La frase de aquel sueño —'reduzcan la memoria episódica'— sigue clavada en mi cabeza mientras entro al consultorio.)"

            else:
                scene bg_consultorio with fade
                show dante pensativo at center with dissolve
                if "dante_b1_acto1_libros" not in flags:
                    d "(Día [dia_actual]. He empezado a revisar los libros de ingresos antiguos en los ratos muertos entre consultas, aunque la Hermana Nathaly cerró con llave los tomos más antiguos, de hace más de quince años.)"
                    d "(Lo poco que alcancé a leer hablaba de un convenio entre el Orfanato Santa Clara y el Ala Norte de San Judas para 'terapias de estabilización neuroafectiva'.)"
                    show dante amable at center
                    d "(Cada vez que hablo con mis cinco pacientes, siento que no son simples desconocidas en una carpeta. Sus miedos resuenan con un eco que ya estaba en mí antes de graduarme.)"
                    d "(Además, hay otro detalle que nunca cuadró en mi propio historial: mi beca completa en la Facultad Central de Medicina fue pagada por una fundación anónima radicada en Valmont.)"
                    d "(En su momento pensé que era simple filantropía hacia un huérfano adoptado con buenas notas. Ahora, viendo el nombre de Valmont repetido en los archivos de Jude y del hospital, la coincidencia se vuelve asfixiante.)"
                    d "(Si quiero llegar al fondo de esto, tendré que ganarme la confianza de las pacientes y encontrar qué ocurrió realmente cuando Santa Clara cerró sus puertas.)"
                    $ flags.add("dante_b1_acto1_libros")
                else:
                    d "(Día [dia_actual]. Los libros antiguos siguen bajo la llave de la Hermana Nathaly, y el nombre de Valmont no deja de darme vueltas en la cabeza antes de abrir la primera carpeta.)"
                    show dante amable at center
                    d "(Hoy tengo que mantener la calma y escuchar a mis pacientes con atención; cada detalle que recuerdan puede acercarme a la verdad sobre Santa Clara.)"

        elif dia_actual <= 10:
            # ACTO 2: Grietas en la memoria, registros falsificados y déjà vu
            if dia_actual == 6 or dia_actual == 7:
                scene bg_consultorio with fade
                show dante pensativo at center with dissolve
                if "dante_registro_infantil" not in flags:
                    d "(Los pasillos de San Judas ya no parecen un hospital común. A veces juraría que las puertas cambian de distancia cuando nadie las mira.)"
                    d "(Esta mañana, al abrir el cajón inferior de mi escritorio, encontré una hoja suelta de registro pediátrico con membrete de hace veinte años. La fecha coincide con mi infancia.)"
                    show dante sorprendido at center
                    d "(El nombre del paciente estaba raspado con bisturí, pero en la esquina inferior derecha quedaba una nota manuscrita: 'Traslado aprobado por familia adoptiva. No retornar al Ala Norte'.)"
                    d "(Y lo peor no es la nota... lo peor es que la caligrafía del médico que firmó el alta se parece inquietantemente a la mía, aunque aquel hombre debió escribirla cuando yo apenas aprendía a caminar.)"
                    d "(¿Quién era ese médico? ¿Mi padre biológico? ¿O alguien que diseñó mi regreso hasta el último detalle?)"
                    $ mod_stat("cordura", -5)
                    $ flags.add("dante_registro_infantil")
                else:
                    d "(Vuelvo a mirar el cajón inferior del escritorio donde apareció aquella hoja de registro pediátrico de hace veinte años.)"
                    d "(La caligrafía idéntica a la mía sigue inquietándome. Sea quien sea quien firmó ese traslado, me dejó el camino trazado hasta este consultorio.)"

            else:
                scene bg_consultorio with fade
                show dante pensativo at center with dissolve
                if "dante_sueno_cinta_roja" not in flags:
                    d "(Últimamente me cuesta distinguir si acabo de llegar de mi apartamento o si llevo días sentado aquí en el consultorio bajo esta luz fluorescente.)"
                    d "(He vuelto a soñar con el incendio de Oakhaven y con el patio del Orfanato Santa Clara, como si los recuerdos de mis pacientes se estuvieran filtrando en los míos.)"
                    show dante sorprendido at center
                    d "(En el sueño de esta noche había una niña de pelo claro sentada en el borde de una fuente seca. Me tendía una cinta roja y me decía: 'Tú fuiste el primero en salir, Dante. ¿Por qué tardaste tanto en volver por nosotras?')"
                    d "(No... no son sus recuerdos. Es que todos los hilos de este lugar nacen del mismo telar. Valmont financiando experimentos, Santa Clara proveyendo niños, San Judas ocultando los restos.)"
                    d "(¿Fui un sobreviviente de ese programa? ¿O fui entrenado para volver aquí como médico y mantener la tapa cerrada sin saberlo?)"
                    $ mod_stat("cordura", -5)
                    $ flags.add("dante_sueno_cinta_roja")
                else:
                    d "(Día [dia_actual]. La imagen de la fuente seca y la cinta roja vuelve a cruzarse frente a mis ojos apenas parpadeo bajo las lámparas del consultorio.)"
                    d "(Valmont, Santa Clara y San Judas forman un mismo engranaje. Cada sesión de hoy cuenta si quiero descubrir mi verdadero lugar en todo esto.)"

        else:
            # ACTO 3: Caos DDLC, sensación de simulación y colapso del guion
            scene bg_pasillo with fade
            if "dante_b1_acto3_foto" not in flags:
                show dante sorprendido at center, ddlc_glitch
                $ texto_corrupto_d = glitch_text("Expediente de Dante: sujeto de control", 2)
                d "(Algo está mal con este día. El café de la mañana sabía a estática, y cuando miré el reloj de pared, las manecillas saltaron del siete al siete otra vez.)"
                d "(En mi cabeza resuenan frases que todavía no he dicho, como si alguien hubiera escrito mi turno antes de que yo entrara al hospital.)"
                show dante pensativo at center, ddlc_deform
                d "(Escucho el nombre '[texto_corrupto_d]' detrás de mis propios pensamientos. Lisbeth me mira como si supiera exactamente qué botón voy a pulsar hoy.)"
                d "(Incluso la fotografía quemada de mi abrigo ha cambiado: el rostro del niño ya no está borroso... tiene mis mismos ojos mirando directamente hacia fuera de la escena.)"
                d "(Si este lugar es una jaula —ya sea de piedra o de algo mucho más antinatural— no pienso quedarme leyendo el guion en silencio.)"
                $ mod_stat("cordura", -7)
                $ flags.add("dante_b1_acto3_foto")
            else:
                show dante pensativo at center, ddlc_deform
                $ texto_corrupto_d = glitch_text("Sujeto de control", 2)
                d "(Día [dia_actual]. El corredor vuelve a vibrar cuando camino hacia el consultorio y la palabra '[texto_corrupto_d]' resuena detrás de cada pensamiento.)"
                d "(Falta muy poco para que este ciclo llegue a su límite. No puedo bajar la guardia ni un segundo.)"

    else:
        # BUCLE 2: Lisbeth eliminada, Emma consciente, Dante hereda ecos del Bucle 1
        if dia_actual == 1:
            scene bg_consultorio with fade
            show dante sorprendido at center, ddlc_shake
            d "(Cruzo la puerta del consultorio todavía con el vértigo del reinicio golpeándome las sienes, como si acabara de caer de golpe desde el último día del ciclo anterior.)"
            show dante pensativo at center, ddlc_reset
            d "(Sobre mi escritorio hay cuatro expedientes alineados... no, deberían ser cinco. Recuerdo el primer bucle, recuerdo que eran cinco pacientes. ¿Por qué hay un espacio vacío cubierto de polvo donde descansaba la cuarta carpeta?)"
            $ _nombre_borrado = glitch_text("Lisbeth", 3)
            d "(Cada vez que intento fijar su rostro o pronunciar su nombre —[_nombre_borrado]— mi mente tropieza con una línea negra tachada a la fuerza. Solo me queda una palabra suelta en la garganta: 'Santa Clara'.)"
            d "(Mi madre adoptiva me sacó de aquel anexo cuando todo empezó a pudrirse, pero algo en este segundo ciclo me dice que nunca llegué a irme del todo.)"
            show dante neutral at center, ddlc_deform
            d "(Y sin embargo, recuerdo con absoluta claridad el instante antes del reinicio: Emma despertó sabiéndolo todo. Siento que ella ya está al otro lado de la puerta, esperándome como si nunca nos hubiéramos despedido.)"
            $ flags.add("dante_recuerda_vacio")

        elif dia_actual <= 5:
            scene bg_consultorio with fade
            show dante pensativo at center, ddlc_deform
            d "(Día [dia_actual] del segundo ciclo. Ese hueco vacío sobre el escritorio sigue intacto, como una cicatriz en la madera que nadie más parece notar del todo.)"
            show dante neutral at center, ddlc_reset
            d "(Recuerdo el primer bucle, pero el rostro de la cuarta paciente continúa deshaciéndose entre estática cada vez que intento reconstruirlo. Mientras tanto, Emma me observa como quien vigila una casa cerrada desde adentro.)"

        elif dia_actual <= 10:
            scene bg_pasillo with fade
            if "dante_b2_acto2_foto" not in flags:
                show dante pensativo at center, ddlc_deform
                d "(Los muros de San Judas vibran cuando nadie habla. Ayer vi la fotografía de mi infancia cambiar por un segundo: detrás de la verja de Santa Clara no había árboles, sino líneas de texto blanco sobre fondo negro.)"
                d "(Ya no dudo de por qué acepté este puesto. Alguien —o algo dentro de mí— quería romper el ciclo desde adentro.)"
                d "(Recuerdo fragmentos de una habitación que no existe en los planos oficiales, una voz dulce pidiéndome que no la olvidara y el sonido de un archivo rompiéndose en mil pedazos.)"
                show dante sorprendido at center, ddlc_reset
                d "(El vínculo entre mi niñez borrada, las pacientes de los pabellones y el Ala Norte es la llave maestra de todo este bucle. Si consigo reunir las pruebas y llegar abajo sin perder la razón, quizás podamos despertar de verdad.)"
                $ mod_stat("cordura", -4)
                $ flags.add("dante_b2_acto2_foto")
            else:
                show dante pensativo at center, ddlc_deform
                d "(Día [dia_actual]. El eco de la cuarta paciente y los secretos del Ala Norte siguen latiendo detrás de las paredes. Tengo que seguir reuniendo pruebas antes de que Emma cierre todas las salidas.)"
                show dante pensativo at center, ddlc_reset

        else:
            scene bg_consultorio with fade
            if "dante_b2_acto3_intro" not in flags:
                show dante pensativo at center, ddlc_glitch
                d "(Últimos días de este segundo ciclo. El aire del consultorio pesa como plomo y las sombras de las ventanas ya no coinciden con la hora del día.)"
                d "(Emma me observa con una ternura que hiela la sangre, como quien protege una casa en llamas cerrando todas las salidas. Pero la verdad del Ala Norte está a pocos pasos.)"
                d "(Sé que fui el caso cero que logró escapar hace veinte años. Volví porque una parte de mí jamás dejó de escuchar los gritos debajo de estas baldosas.)"
                show dante amable at center, ddlc_reset
                d "(No voy a abandonar a ninguna de ellas, ni siquiera a la sombra que falta en el archivo. Hoy o nunca: voy a cerrar el Expediente Carmesí.)"
                $ flags.add("dante_b2_acto3_intro")
            else:
                show dante pensativo at center, ddlc_glitch
                d "(Día [dia_actual]. Queda muy poco tiempo antes de que el segundo ciclo alcance su límite. Las pruebas del Ala Norte y el futuro de las pacientes se deciden ahora.)"
                show dante amable at center, ddlc_reset

    return


## -----------------------------------------------------------------------------
## 2. HERMANA NATHALY (FANATISMO NACIDO DE LA CULPA POR EL ALA NORTE)
## -----------------------------------------------------------------------------
label evento_nathaly(dia_actual, bucle_actual):

    if bucle_actual == 1:

        if dia_actual <= 5:
            # ACTO 1: Rigidez religiosa, sospecha y una grieta de remordimiento
            scene bg_pasillo with fade
            play music "audio/bgm_pasillo.ogg" fadein 1.0
            show dante neutral at left with dissolve
            show nathaly estricta at right with dissolve

            if "ev_nathaly_b1_a1" not in flags:
                "Encuentras a la Hermana Nathaly frente a la puerta sellada de las escaleras del Ala Norte. Sostiene un rosario con tanta fuerza que sus nudillos están blancos."
                n "Doctor Dante. Le advertí que este corredor no forma parte de su recorrido clínico."
                d "Solo revisaba la ventilación del pabellón, Hermana. Algunas pacientes se quejan de dolores de cabeza constantes."
                show nathaly seria at right
                n "El dolor es una prueba de temple, no una excusa para husmear. En este hospital hemos contenido cosas que la medicina moderna no sabría ni nombrar."

                menu:
                    "¿Cómo respondes a su advertencia?"
                    "Preguntar por qué reza frente a una puerta clausurada":
                        show dante pensativo at left
                        d "Si allí dentro solo hubiera archivos muertos, no necesitaría rezar con tanta devoción frente al cerrojo, Hermana."
                        show nathaly desaprobatoria at right
                        n "...No confunda la vigilia con la culpa, joven médico. Rezo para que lo que quedó sepultado en el pasado no vuelva a exigir un precio."
                        $ mod_stat("cordura", -2)
                        $ flags.add("nathaly_vigilia")
                    "Mostrar respeto y retirarte con cautela":
                        show dante amable at left
                        d "Comprendo su celo por el orden de la institución, Hermana. Volveré a mis evaluaciones."
                        show nathaly seria at right
                        n "Haga bien su trabajo y no abra heridas que tardaron años en cicatrizar."

                $ flags.add("ev_nathaly_b1_a1")
            else:
                "La Hermana Nathaly cruza el corredor con el rosario aferrado a la cintura y se detiene apenas un segundo al verte."
                n "Espero que sus evaluaciones avancen según el protocolo, doctor Dante. Esta ala sigue cerrada y no habrá excepciones."
                d "Por supuesto, Hermana. Cumpliré con mis sesiones."

            hide nathaly with dissolve

        elif dia_actual <= 10:
            # ACTO 2: La verdad parcial de Santa Clara y la firma de Nathaly
            scene bg_pasillo with fade
            show dante pensativo at left with dissolve
            show nathaly seria at right with dissolve

            if "ev_nathaly_b1_a2" not in flags:
                "La encuentras en el archivo menor quemando sobres antiguos en un cenicero metálico. Al verte entrar, cierra la carpeta de golpe, pero no a tiempo para ocultar el sello del Orfanato Santa Clara."
                d "Hermana Nathaly... ese sello es del antiguo anexo infantil. ¿Qué relación tuvo usted con los traslados hacia el Ala Norte?"
                show nathaly desaprobatoria at right
                n "¡Le prohibí acercarse a esa documentación!"
                d "Los expedientes de Lisbeth, los rumores de Valmont, los traslados clandestinos desde hace veinte años hasta el cierre definitivo hace seis... No es solo disciplina religiosa lo que defiende. Usted está protegiendo su propia firma."
                show nathaly seria at right
                "Por primera vez, la postura inflexible de la directora se quiebra un milímetro. Sus hombros caen bajo el peso del hábito negro."
                n "Usted no entiende lo que era dirigir un hospital sin recursos mientras los benefactores de Valmont ofrecían salvarnos de la ruina..."
                n "Las calderas se apagaban en invierno, no teníamos ni gasas ni alimentos para el pabellón infantil, y las deudas amenazaban con arrojar a cuarenta internos a la calle."
                n "Dijeron que los niños de Santa Clara tenían traumas incurables. Dijeron que el Ala Norte sería un santuario de neurociencia para devolverles la paz y borrar sus terrores nocturnos."
                show nathaly desaprobatoria at right
                n "Cuando bajé por primera vez y vi las cámaras de aislamiento... cuando escuché los llantos detrás del vidrio y comprendí que no estaban curando recuerdos sino arrancándolos a la fuerza... ya había estampado mi nombre en cien autorizaciones."
                d "Por eso se aferró al dogma. Si convertía el silencio en virtud y la obediencia en penitencia, creía que Dios perdonaría lo que avaló."
                n "¡Cállese! Mi fe es el único dique que mantiene a salvo a las que siguen arriba. Si usted abre el Ala Norte, la vergüenza y el horror nos devorarán a todos."
                n "Cada noche rezo para que las pacientes duerman en paz bajo sus sedantes, porque cuando despiertan del todo... empiezan a recordar lo que nadie debería recordar."
                if "pista_nathaly_acta" not in flags:
                    $ flags.add("pista_nathaly_acta")
                    $ pistas_ala_norte += 1
                $ mod_stat("cordura", -4)
                $ flags.add("ev_nathaly_b1_a2")
            else:
                "Encuentras a la Hermana Nathaly junto al archivo menor, ya con el cenicero limpio y la puerta cerrada con llave."
                show nathaly desaprobatoria at right
                n "Ya escuchó más de lo debido, doctor Dante. Guarde silencio sobre Santa Clara y asegúrese de que sus pacientes no remuevan el pasado."
                d "El silencio no va a borrar lo que firmó, Hermana."

            hide nathaly with dissolve

        else:
            # ACTO 3: El fanatismo colapsa ante las anomalías
            scene bg_pasillo with fade
            show dante sorprendido at left with dissolve
            show nathaly desaprobatoria at right, ddlc_shake

            if "ev_nathaly_b1_a3" not in flags:
                "Las luces del pasillo parpadean en un ritmo imposible. La Hermana Nathaly está de rodillas junto a la pared, murmurando salmos entrecortados."
                n "Señor, aparta este cáliz... Las paredes sangran letras, los expedientes cambian solos de nombre... ¡Es el castigo por el Ala Norte!"
                d "Hermana, escúcheme. No es un castigo divino; algo está manipulando este lugar desde adentro, y tiene relación con Lisbeth y con lo que hicieron en Santa Clara."
                show nathaly estricta at right, ddlc_glitch
                n "¡No pronuncie el nombre de esa niña! Ella siempre nos miraba desde el otro lado del cristal sin parpadear... como si supiera que nosotros éramos los verdaderos prisioneros."
                n "Tome la llave del archivo parroquial si tanto la desea, Dante. Pero cuando vea lo que hicieron en su propio nombre, no me pida absolución."
                $ mod_stat("cordura", -6)
                $ flags.add("ev_nathaly_b1_a3")
            else:
                "La Hermana Nathaly sigue rezando en voz baja bajo el zumbido irregular de las lámparas, apretando el rosario contra su pecho."
                n "No insista, doctor... Ya le entregué lo que buscaba. Que Dios nos ampare cuando este edificio termine de quebrarse."

            hide nathaly with dissolve

    else:
        # BUCLE 2: Terror ante el vacío dejado por Lisbeth y confesión completa
        scene bg_pasillo with fade
        show dante pensativo at left with dissolve

        if "ev_nathaly_b2" not in flags:
            show nathaly desaprobatoria at right, ddlc_deform
            "En este segundo ciclo, la Hermana Nathaly ya no impone miedo; parece una sombra consumida por el insomnio."
            n "Doctor Dante... dígame que usted también lo siente. Esta mañana pasé lista en el Pabellón C y mi boca se negó a pronunciar el cuarto nombre."
            n "Había cinco camas. Siempre hubo cinco camas. ¿Por qué los registros dicen cuatro y la tinta se deshace cuando intento corregirlos?"
            d "Porque el ciclo se reinició, Hermana. Y esta vez no voy a detenerme en la superficie. Necesito saber todo lo que ocurrió en el Ala Norte."
            show nathaly seria at right, ddlc_reset
            n "Hace veinte años, antes de Lisbeth, hubo otro niño... un pequeño con ojos demasiado despiertos al que llamaban el caso cero del Registro Carmesí."
            n "Lo sacaron antes de que el proyecto se pudriera del todo, gracias a un conserje terco y a una enfermera que falsificó un traslado de adopción."
            show nathaly desaprobatoria at right
            n "Cuando vi su rostro el primer día que entró por esa puerta, doctor... supe que Dios me había enviado al único testigo capaz de juzgarme."
            d "(Entonces es verdad. Yo salí de ese sótano... y volví sin saberlo.)"
            n "Si va a bajar al Ala Norte, hágalo antes de que la otra chica —Emma— cierre todas las puertas para siempre. En su desesperación por protegerlas, nos va a enterrar vivos a todos."
            if "pista_nathaly_bucle2" not in flags:
                $ flags.add("pista_nathaly_bucle2")
                $ pistas_ala_norte += 1
            $ mod_stat("cordura", -4)
            $ flags.add("ev_nathaly_b2")
        else:
            show nathaly desaprobatoria at right with dissolve
            "La Hermana Nathaly se apoya contra el marco de Dirección, con las ojeras cada vez más hundidas."
            n "No pierda el tiempo conmigo, doctor Dante. Emma observa cada pasillo; baje al Ala Norte en cuanto tenga todo lo necesario, antes de que selle este hospital para siempre."

        hide nathaly with dissolve

    return


## -----------------------------------------------------------------------------
## 3. SR. GONZALES (CONSERJE DE 20 AÑOS, LLAVES MAESTRAS Y PROTECTOR SILENCIOSO)
## -----------------------------------------------------------------------------
label evento_gonzales(dia_actual, bucle_actual):

    if bucle_actual == 1:

        if dia_actual <= 5:
            # ACTO 1: Calidez cotidiana, observación y el manojo de llaves
            scene bg_pasillo with fade
            show dante neutral at left with dissolve
            show gonzales amigable at right with dissolve

            if "ev_gonzales_b1_a1" not in flags:
                "El Sr. Gonzales empuja su carrito de limpieza despacio, deteniéndose para aceitar las bisagras de una puerta que chirría."
                g "Buenas tardes, doctor. La gente piensa que un conserje solo barre polvo, pero el verdadero trabajo es escuchar dónde gime la madera."
                d "Lleva veinte años aquí, Sr. Gonzales. Debe conocer este edificio mejor que los propios arquitectos."
                show gonzales sonriendo at right
                g "Conozco cada tubería y cada cerradura, sí señor. Y también conozco a las muchachas. Jude finge que nada la toca, Ruddy entrena para no romperse, Emma se esconde en sus mangas, Lanna pinta para no gritar... y Lisbeth..."
                show gonzales resignado at right
                g "Lisbeth siempre observa demasiado tranquilo. Como si esperara el momento exacto para apagar las luces."

                menu:
                    "¿Qué le preguntas al Sr. Gonzales?"
                    "Preguntar cómo ayuda él a las pacientes":
                        show dante amable at left
                        d "He notado que todas confían más en usted que en el personal médico."
                        show gonzales amigable at right
                        g "A veces dejo la puerta del patio sin pestillo diez minutos más para que Ruddy corra, o le consigo carboncillo limpio a Lanna cuando la Hermana le quita los pinceles."
                        g "No puedo sacarlas por la puerta grande, doctor, pero puedo evitar que se olviden de que son humanas."
                        $ mod_carino("ruddy", 3)
                        $ mod_carino("lanna", 3)
                    "Preguntar por las llaves maestras del Ala Norte":
                        show dante pensativo at left
                        d "El primer día dijo que si necesitaba una llave, lo buscara. ¿Tiene acceso al Ala Norte?"
                        show gonzales resignado at right
                        g "Tengo llaves de casi todo San Judas. Pero esa puerta de abajo tiene doble cerradura... y créame, muchacho, primero gánese la confianza de las chicas antes de bajar al sótano."
                        $ flags.add("gonzales_aviso_llaves")

                $ flags.add("ev_gonzales_b1_a1")
            else:
                "El Sr. Gonzales hace una pausa con su carrito y te saluda con un gesto sereno."
                show gonzales sonriendo at right
                g "Por aquí todo en orden, doctor Dante. Siga escuchando a las chicas con paciencia; aquí arriba eso vale más que cualquier receta."

            hide gonzales with dissolve

        elif dia_actual <= 10:
            # ACTO 2: La historia personal de Gonzales y la entrega de pistas
            scene bg_pasillo with fade
            show dante pensativo at left with dissolve
            show gonzales resignado at right with dissolve

            if "ev_gonzales_b1_a2" not in flags:
                "Encuentras al Sr. Gonzales sentado en un peldaño de la escalera de servicio, limpiando con un paño una vieja llave de bronce."
                g "Veinte años, doctor Dante. ¿Nunca se preguntó por qué un hombre sano se queda veinte años limpiando un manicomio con fama de maldito?"
                d "Sospecho que no es por el sueldo, Sr. Gonzales."
                show gonzales amigable at right
                g "Tenía una sobrina en Santa Clara. Se llamaba Clara, igual que el orfanato. Hace unos veinte años, durante los primeros 'traslados médicos' del programa, nos dijeron que la habían llevado al norte por una neumonía. Nunca nos entregaron un cuerpo ni una dirección."
                g "Conseguí este puesto poco después para buscarla entre los archivos, años antes de que cerraran el anexo de forma definitiva hace seis años. Tardé cinco años en descubrir que nunca salió de este terreno... y cuando comprendí lo que hacían abajo, juré que ninguna otra muchacha quedaría sola mientras yo tuviera llaves."
                g "Aprendí a moverme sin hacer ruido. A veces cambio las dosis de la enfermería por agua destilada cuando veo que la Hermana se pasa con los tranquilizantes para Ruddy, o escondo cartas reales entre la ropa limpia para que Jude sepa que el mundo de afuera sigue existiendo."
                show gonzales sonriendo at right
                g "Usted es distinto a los médicos que salían corriendo al tercer mes. He visto cómo escucha a Emma sin apurarla y cómo no se deja intimidar por Jude."
                "Saca de su bolsillo interior una copia envuelta en tela de aceite: la llave maestra del cuarto de máquinas que conecta con el Ala Norte."
                g "Guárdela bien. No la use hasta que esté listo para mirar de frente lo que ocultaron bajo estas baldosas."
                if "pista_gonzales_llave" not in flags:
                    $ flags.add("pista_gonzales_llave")
                    $ pistas_ala_norte += 1
                $ flags.add("ev_gonzales_b1_a2")
            else:
                "El Sr. Gonzales baja un momento la voz al verte pasar junto a la escalera de servicio."
                show gonzales amigable at right
                g "Conserve bien la llave maestra que le di, doctor. Recuerde que la puerta del Ala Norte tiene doble cierre; reúna suficientes pruebas antes de intentar abrirla del todo."
                d "Así lo haré, Sr. Gonzales. Gracias por confiar en mí."

            hide gonzales with dissolve

        else:
            # ACTO 3: Protección en medio del colapso
            scene bg_pasillo with fade
            show dante sorprendido at left with dissolve

            if "ev_gonzales_b1_a3" not in flags:
                show gonzales resignado at right, ddlc_shake
                "Las baldosas tiemblan bajo tus botas. El Sr. Gonzales sostiene una linterna potente y te toma del brazo para apartarte de una puerta que parece respirar."
                g "¡No entre por ahí, doctor! El pasillo del fondo lleva tres horas repitiendo el mismo tramo. Algo se está deshaciendo en este edificio."
                d "Es Lisbeth, Sr. Gonzales. Todo este hospital se está comportando como una mente encerrada que intenta reescribirnos."
                show gonzales amigable at right, ddlc_reset
                g "No entiendo de códigos ni de brujerías modernas, muchacho, pero sé proteger a los míos. Si tiene que enfrentarla para salvar a las demás, hágalo. Yo mantendré despejada la salida de emergencia."
                $ mod_stat("cordura", 5)
                $ flags.add("ev_gonzales_b1_a3")
            else:
                show gonzales amigable at right with dissolve
                "El Sr. Gonzales ilumina el corredor inestable con su linterna, firme frente a la puerta de servicio."
                g "La salida de emergencia sigue despejada, doctor. No deje que este edificio lo doblegue."

            hide gonzales with dissolve

    else:
        # BUCLE 2: El conserje siente la ausencia y empuja a Dante hacia el cierre real
        scene bg_pasillo with fade
        show dante pensativo at left with dissolve

        if "ev_gonzales_b2" not in flags:
            show gonzales resignado at right, ddlc_deform
            "El Sr. Gonzales mira su manojo de llaves con el ceño fruncido. Falta una etiqueta en su llavero, justo entre la habitación de Ruddy y la de Lanna."
            g "Qué cosa tan extraña, doctor... Ayer juro que limpié cinco habitaciones en el ala de pacientes, pero hoy mi lista solo marca cuatro."
            d "Usted también lo nota, ¿verdad? Algo fue arrancado de raíz para intentar empezar de nuevo."
            show gonzales sonriendo at right, ddlc_reset
            g "Sea lo que sea esta pesadilla, hay una cosa que no cambia: las puertas reales siguen ahí abajo, bajo el polvo y el hormigón."
            g "Emma me miró esta mañana con unos ojos que no eran de una chica asustada. Parecía saber el número exacto de pasos que doy por turno."
            show gonzales amigable at right
            g "Si ella intenta encerrarlos a todos por miedo a que vuelvan a sufrir, hágale entender que afuera todavía queda gente dispuesta a escuchar. Aquí tiene mi llave maestra otra vez, doctor. No la pierda."
            if "pista_gonzales_bucle2" not in flags:
                $ flags.add("pista_gonzales_bucle2")
                $ pistas_ala_norte += 1
            $ mod_stat("cordura", 4)
            $ flags.add("ev_gonzales_b2")
        else:
            show gonzales amigable at right with dissolve
            "El Sr. Gonzales revisa la etiqueta vacía de su llavero antes de mirarte con firmeza."
            g "Ya tiene mi llave maestra de este ciclo, doctor. Baje al Ala Norte en cuanto tenga las pruebas; no deje que Emma nos encierre aquí por miedo."

        hide gonzales with dissolve

    return


## -----------------------------------------------------------------------------
## 4. WILLIAM (EL PACIENTE 'POSEÍDO' QUE ESCUCHA LAS COSTURAS DEL CÓDIGO)
## -----------------------------------------------------------------------------
label evento_william(dia_actual, bucle_actual):

    if bucle_actual == 1:

        if dia_actual <= 5:
            # ACTO 1: Susurros inquietantes sobre marcos y líneas
            scene bg_pasillo with fade
            show dante neutral at left with dissolve
            show william extrano at right with dissolve

            if "ev_william_b1_a1" not in flags:
                "William está pegado a la pared junto al tablero de anuncios, pasando la yema de los dedos por el borde del marco como si buscara una costura invisible."
                w "Shhh... no hagas ruido, bata limpia. Si caminas muy rápido, los píxeles del fondo no alcanzan a cargar."
                d "William, ¿cómo te sientes hoy? ¿Has podido dormir algo esta noche?"
                show william susurrando at right
                w "Dormir es cuando el juego guarda la partida y apaga la pantalla, doctor. Pero yo me quedo despierto entre un día y el otro... y escucho el zumbido."
                d "¿Un zumbido en tu habitación? Podemos pedirle al Sr. Gonzales que revise las lámparas."
                show william alterado at right
                w "¡No son las lámparas! Es la voz que te dice qué opciones puedes elegir. ¿No la sientes cuando aparece el recuadro en tu cabeza?"
                $ mod_stat("cordura", -3)
                $ flags.add("ev_william_b1_a1")
            else:
                "William vuelve a pasar los dedos por el borde del tablero de anuncios y se gira hacia ti en silencio."
                show william susurrando at right
                w "No te fíes de la calma de esta semana, bata limpia... Las costuras siguen ahí aunque nadie las mire."

            hide william with dissolve

        elif dia_actual <= 10:
            # ACTO 2: Advierte directamente sobre el código y sobre Lisbeth
            scene bg_pasillo with fade
            show dante pensativo at left with dissolve

            if "ev_william_b1_a2" not in flags:
                show william susurrando at right, ddlc_glitch
                "William te intercepta en el recodo oscuro antes de subir a la planta alta. Sus ojos están inyectados en sangre, pero su voz es escalofriantemente lúcida."
                w "Escúchame bien, Dante... o mejor dicho, escucha tú, el que está leyendo esto detrás del cristal."
                d "¿William? ¿Con quién estás hablando?"
                show william alterado at right, ddlc_reset, ddlc_shake
                $ w_txt1 = glitch_text("Alguien está editando los valores de afecto.", 1)
                w "[w_txt1]"
                w "El Ala Norte no es solo un sótano de hormigón y viejos pecados de Valmont. Alguien conectó este expediente a una jaula que se repite."
                show william susurrando at right, ddlc_reset
                w "Mira a la chica más callada del Pabellón C. La que sonríe como un ángel y nunca levanta la voz. Ella también escucha las costuras del código... pero ella aprendió a coser encima de las demás."
                d "¿Hablas de Lisbeth?"
                w "Shhh... si dices su nombre tres veces cerca del archivo, nos va a bajar la cordura de un plumazo. Encuentra las pistas del Ala Norte antes del día catorce."
                if "pista_william_acto2" not in flags:
                    $ flags.add("pista_william_acto2")
                    $ pistas_ala_norte += 1
                $ mod_stat("cordura", -6)
                $ flags.add("ev_william_b1_a2")
            else:
                show william susurrando at right with dissolve
                "William te hace una seña desde el recodo oscuro de la escalera, vigilando los pasillos."
                w "No olvides lo que te dije sobre la chica del Pabellón C, doctor. Reúne las pistas del Ala Norte antes del día catorce."

            hide william with dissolve

        else:
            # ACTO 3: Ruptura total de la cuarta pared durante el caos
            scene bg_pasillo with fade
            show dante sorprendido at left with dissolve
            show william alterado at right, ddlc_glitch

            if "ev_william_b1_a3" not in flags:
                "El corredor detrás de William se estira y se encoge en espasmos breves. Él ríe con una mezcla de pánico y alivio."
                $ w_txt2 = glitch_text("¡YA SE ROMPIÓ EL ACTO TRES!", 2)
                w "[w_txt2]"
                w "¡Mírame, doctor! Mis bordes tiemblan, mi archivo está a punto de quedarse sin memoria. Ella está borrando los caminos secundarios para quedarse a solas contigo."
                d "¡William, agárrate a la barandilla! ¿Qué está pasando?"
                show william susurrando at right, ddlc_reset, ddlc_deform
                w "No me sueltes la mano de la mente, jugador. Cuando la eliminen en el clímax, el mundo va a saltar de golpe al Día Uno... pero el hueco no quedará vacío."
                w "Alguien más heredará la corona de la simulación. Alguien que solo quería que nadie volviera a llorar. Prepárate para el segundo bucle."
                $ mod_stat("cordura", -8)
                $ flags.add("ev_william_b1_a3")
            else:
                "William se sujeta de la barandilla mientras su silueta parpadea contra las baldosas."
                show william susurrando at right, ddlc_reset, ddlc_deform
                w "Ya casi llegas al borde del Acto Tres, bata limpia... No sueltes tus recuerdos cuando el mundo salte."

            hide william with dissolve

    else:
        # BUCLE 2: Testigo del borrado de Lisbeth y guía hacia la salida real
        scene bg_pasillo with fade
        show dante pensativo at left with dissolve

        if "ev_william_b2" not in flags:
            show william extrano at right, ddlc_deform
            "William está sentado en el suelo, abrazándose las rodillas. Al verte, su expresión cambia a un asombro casi reverente."
            w "Sobreviviste al salto... Volviste al Día Uno con la memoria raspada, pero aquí sigues."
            d "William, dime qué pasó con la cuarta paciente. ¿Por qué nadie puede decir su nombre?"
            show william susurrando at right, ddlc_reset, ddlc_glitch
            $ _w_del = "[" + glitch_text("ARCHIVO ELIMINADO", 2) + "]"
            w "Porque fue arrancada del directorio: [_w_del]. Pero escucharás su eco en las pinturas de Lanna y en la culpa de la monja."
            w "Yo la vi desaparecer entre dos fotogramas, doctor. Primero se le borró la sombra, luego el expediente del cajón, y al final el sistema cerró la carpeta como si nunca hubiera respirado en el Pabellón C."
            show william alterado at right, ddlc_reset
            w "Y ahora el viento sopla desde la habitación de Emma. Ella tomó el bastión, doctor. No por maldad... sino porque vio todo el dolor de ambos bucles y decidió congelar el hospital para siempre."
            d "¿Cómo rompemos el bucle de verdad, William?"
            show william susurrando at right
            w "No basta con sobrevivir catorce días ni con borrar a otra persona. Tienes que bajar al Ala Norte con todas las pruebas en la mano, abrir el Expediente Carmesí original y demostrarle a Emma —y a ti mismo— que la verdad afuera vale más que una jaula segura."
            w "Escucha el zumbido de las paredes cuando bajes. Si logras llegar al sótano con la mente intacta, incluso las costuras del mundo tendrán que ceder."
            if "pista_william_bucle2" not in flags:
                $ flags.add("pista_william_bucle2")
                $ pistas_ala_norte += 1
            $ mod_stat("cordura", -4)
            $ flags.add("ev_william_b2")
        else:
            show william susurrando at right with dissolve
            "William apoya la oreja contra la pared y alza la vista hacia ti."
            w "El zumbido sigue bajando hacia el sótano, doctor. Reúne las pruebas del Ala Norte y abre el Expediente Carmesí original; es la única salida real."

        hide william with dissolve

    return


## -----------------------------------------------------------------------------
## 5. FINAL VERDADERO (CIERRE COMPLETO TRAS SUPERAR AMBOS BUCLES Y ALA NORTE)
## -----------------------------------------------------------------------------
label final_verdadero:
    $ hud_visible = False

    scene bg_ala_norte with fade
    play music "audio/bgm_pasillo.ogg" fadein 1.5

    "Con las llaves maestras del Sr. Gonzales, las confesiones arrancadas a la Hermana Nathaly, los avisos de William y el peso de dos bucles enteros sobre los hombros, finalmente cruzas la doble puerta sellada del Ala Norte."
    "El aire allá abajo no huele a estática ni a código roto. Huele a humedad real, a papel viejo, a hierro oxidado y a ceniza de hace veinte años."

    show dante pensativo at left with dissolve
    d "(Aquí es donde empezó todo. Cada cicatriz, cada expediente alterado, cada noche de pesadilla.)"

    "Sobre una mesa metálica de observación reposa una carpeta gruesa, atada con un lazo rojo descolorido: el {b}Expediente Carmesí{/b} original."
    "Al abrirlo, las piezas del rompecabezas encajan con una claridad devastadora."
    "Los documentos confirman la red financiera de los socios de Valmont —los mismos que internaron a Jude para silenciar su auditoría— utilizando el antiguo Orfanato Santa Clara como fuente de sujetos para experimentos de disociación y borrado de memoria."
    "Entre las primeras fichas infantiles aparece un rostro de cinco años con una pequeña cicatriz detrás de la oreja izquierda: tu propio registro de ingreso, antes de que una enfermera y el Sr. Gonzales falsificaran tu adopción para sacarte vivo de allí."
    "También encuentras los recibos de la fundación de Valmont que pagó tu carrera años después: los antiguos directores querían vigilar al único sujeto que había sobrevivido al programa sin perder la capacidad de hablar, sin imaginar que volverías para desmantelar su obra."
    "Y junto a los expedientes modernos están las actas del incendio provocado en Oakhaven para destruir pruebas vinculadas al proyecto —el incendio que le costó la hermana a Emma— y los informes manipulados contra Ruddy y Lanna."

    show dante sorprendido at left
    "En la esquina de la sala, una vieja consola de registro parpadea por última vez. Su pantalla ya no muestra órdenes de reinicio, sino un mensaje tenue que tiembla como una despedida."

    show emma triste at right with dissolve
    "Emma aparece en el umbral de las escaleras. Ya no hay distorsión violenta alrededor de su silueta, solo un cansancio infinito."
    e "Llegaste hasta abajo, doctor Dante... Incluso después de todo lo que intenté reescribir para que nos quedáramos a salvo dentro de la rutina."
    e "Cuando la cuarta paciente desapareció y todo volvió al primer día, vi cada hilo de este lugar. Vi el dolor que nos esperaba si seguíamos adelante y pensé que detener el tiempo era la única forma de amarlas."
    show dante amable at left
    d "Protegerlas del dolor encerrándolas en un bucle infinito no es salvarlas, Emma. El fuego de Oakhaven, la mentira de Santa Clara, el silencio de este sótano... todo eso solo se cura sacándolo a la luz."
    d "Tu hermana no querría que vivieras atrapada en un pasillo repetido, y yo no volví a San Judas para quedarme encerrado contigo en una fotografía."
    show emma aliviada at right
    "Emma baja la mirada hacia sus manos y suelta al fin las mangas del suéter. Una lágrima cálida cae sobre el polvo del suelo."
    e "Tenía tanto miedo de que, al terminar la historia, volviéramos a estar solas..."
    d "No van a volver a estar solas. Esta vez, nadie va a borrar el archivo."

    scene bg_pasillo with fade
    "Cuando suben juntos por las escaleras del Ala Norte, el hospital entero parece exhalar por primera vez. Las luces fluorescentes dejan de zumbar y la pintura de las paredes recupera su color opaco y real."
    show gonzales sonriendo at right with dissolve
    g "Sabía que lo lograría, doctor. Ya llamé a la prensa independiente y al juzgado de instrucción antes de que alguien de Valmont pueda mover un dedo."
    g "Mi sobrina Clara no pudo ver este día, pero ustedes sí. Eso basta para que estos veinte años no hayan sido en vano."
    hide gonzales with dissolve

    show nathaly seria at right with dissolve
    n "He entregado todas las actas con mi firma a las autoridades. Asumiré mi condena sin apelaciones... Que al menos ellas tengan el futuro que yo les robé."
    hide nathaly with dissolve

    show william extrano at right with dissolve
    w "El zumbido se detuvo, Dante. Ya no escucho las costuras ni las teclas detrás de las paredes. Por primera vez en años... el silencio es de verdad."
    hide william with dissolve

    scene bg_patio with fade
    play music "audio/bgm_casa.ogg" fadein 1.5
    "Días después, el sol de la mañana entra sin filtros sobre el patio de San Judas mientras los equipos de traslado y asistencia legal terminan de clausurar el Ala Norte para siempre."
    show jude arrogante at right with dissolve
    j "Que conste que no pienso agradecerte con cursilerías, Dante. Pero mis abogados ya tienen cada contrato de Valmont sobre la mesa... y esta vez nadie volverá a encerrarme."
    hide jude with dissolve
    show ruddy sorprendida at right with dissolve
    r "No pensé que vería caer este lugar. Gracias por no rendirte cuando hasta el aire parecía estar en contra, doc."
    hide ruddy with dissolve
    show lanna euforica at right with dissolve
    la "¡Mírame, Dante! El cielo es azul de verdad, sin líneas de sangre ni letras rotas. Por fin puedo volver a pintar sin miedo a lo que salga del pincel."
    hide lanna with dissolve
    "En la verja del hospital, el viento agita una última hoja suelta de papel carbón con un nombre medio borrado: {i}Lisbeth{/i}. Aunque su cuerpo y su ruta quedaron atrapados en el primer ciclo, su memoria forma parte de la verdad que liberó a las demás."

    show dante amable at center with dissolve
    d "El Expediente Carmesí queda cerrado. Ya no somos personajes esperando un turno en la oscuridad... somos dueños de lo que viene después."

    "{b}FINAL VERDADERO: Más allá del Expediente Carmesí.{/b}"
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return


## -----------------------------------------------------------------------------
## 6. FINAL COLAPSO MENTAL (FINAL MALO SI CORDURA <= 0)
## -----------------------------------------------------------------------------
label final_colapso_mental:
    $ hud_visible = False

    scene bg_consultorio with fade
    play music "audio/bgm_pasillo.ogg" fadein 0.5
    show dante pensativo at center, ddlc_tint_red

    "El zumbido de las lámparas fluorescentes deja de venir del techo. Ahora nace directamente detrás de tus ojos."
    $ c_txt1 = glitch_text("¿Cuántos días llevo sentado en esta silla?", 2)
    d "[c_txt1]"

    show dante sorprendido at center, ddlc_glitch
    "Miras las carpetas sobre tu escritorio, pero todas tienen tu propia fotografía pegada con cinta adhesiva. En todas dice: {i}DIAGNÓSTICO: DISOCIACIÓN SEVERA. SUJETO INCAPAZ DE DISTINGUIR EL HOSPITAL DE LA SIMULACIÓN.{/i}"

    $ c_txt2 = glitch_text("No puedes salir. El bucle no tiene puerta.", 3)
    "Las paredes del consultorio se doblan hacia adentro como papel mojado. El sonido de tus propias pisadas llega un segundo después de que te muevas."
    "[c_txt2]"

    show william alterado at right, ddlc_deform
    w "Te lo advertí, bata limpia... Miraste demasiado tiempo las costuras del código y terminaste cayendo dentro."
    w "Ya no eres el psiquiatra que vino a rescatarlas. Ahora eres otro nombre más esperando a que alguien reinicie la partida."
    hide william

    show nathaly estricta at right, ddlc_shake
    n "Tráiganle la camisa de contención. El nuevo psiquiatra ha perdido por completo el juicio."
    n "Otro médico roto antes de cumplir el mes... Que alguien cierre el Ala Norte y prepare la habitación vacía."
    hide nathaly

    "Intentas levantarte, pero tus piernas responden con retraso, como si alguien hubiera desconectado los controles."
    show dante pensativo at center, ddlc_deform
    d "6:45 AM... La luz fría del amanecer se filtra por las persianas... Primer día oficial en el Hospital Psiquiátrico San Judas..."
    d "Todavía cuesta creer que aprobaran mi ingreso tan rápido... ¿o ya estuve aquí ayer? ¿o hace veinte años?"
    d "Tengo que escuchar a mis cinco pacientes... aunque ninguna puerta quiera abrirse hoy."

    scene black with fade
    $ c_txt3 = glitch_text("EXPEDIENTE ARCHIVADO: DR. DANTE — HABITACIÓN AISLADA", 3)
    "[c_txt3]"
    "{b}FINAL MALO: Colapso Mental.{/b}"
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return
