## =============================================================================
## RUTA DE JUDE (Paciente 1 — Pabellón A)
## Archivo exclusivo de @writer-jude
## =============================================================================
## Trasfondo:
##   Jude (35 años), heredera y directora de una firma financiera en el Distrito
##   Alto de Valmont. Descubrió que sus propios socios desviaban fondos hacia
##   experimentos clandestinos en el Ala Norte del Hospital San Judas. Antes de
##   que pudiera denunciarlos, la internaron por la fuerza bajo un falso
##   diagnóstico de Trastorno Narcisista de la Personalidad con rasgos paranoides.
## =============================================================================

label sesion_jude(dia_actual, bucle_actual):

    scene bg_consultorio with fade
    play music "audio/bgm_consultorio.ogg" if_changed fadein 1.0

    # =========================================================================
    # BUCLE 2 — DEFORMACIONES, DÉJÀ VU Y AUSENCIA DE LISBETH
    # =========================================================================
    if bucle_actual == 2:

        if dia_actual <= 5:
            if "jude_b2_d1_5" not in flags:
                $ flags.add("jude_b2_d1_5")
                show dante pensativo at left with dissolve
                show jude arrogante at right with dissolve
                show jude arrogante at right, ddlc_deform

                "La puerta del consultorio se abre con un chirrido que suena exactamente igual al de la primera vez... y sin embargo, el aire huele a ozono quemado."
                j "Buenos días, doctor Dante. Qué puntualidad tan... familiar."

                show dante sorprendido at left
                d "Buenos días, Jude. Toma asiento, por favor. Te preparé un poco de té negro Earl Grey tibio, sin azúcar, para que no tengas que beber el de la enfermería."

                show jude despectiva at right, ddlc_glitch
                $ g_txt = glitch_text("¿Antes? Llevamos semanas en esta misma silla.", 1)
                j "[g_txt]"
                j "No... discúlpeme. Tuve un déjà vu absurdo. Sentí que usted ya sabía que prefiero el Earl Grey antes de que yo dijera una palabra."

                show dante pensativo at left
                d "(Un escalofrío me recorre la espalda. Yo sí recuerdo haberle servido Earl Grey en el primer ciclo... pero para ella todo acaba de reiniciarse, salvo por estas grietas de memoria.)"
                d "Solo trato de ser atento, Jude. Si te incomoda el consultorio, podemos empezar hablando de Valmont. De cómo llegaste aquí."

                show jude molesta at right, ddlc_deform
                j "Valmont... Sí. Mis socios, el consejo, el ala norte..."
                j "Dante, ¿por qué siento que falta alguien en el pasillo? Cuando venía del Pabellón A, juraría que siempre había cuatro voces más en la sala de espera. Hoy solo conté tres."

                menu:
                    "¿Qué le respondes a Jude sobre esa sensación?"
                    "Validar su percepción sin alarmarla":
                        $ mod_carino('jude', 4)
                        $ mod_stat('cordura', -3)
                        show dante amable at left
                        d "A veces la mente registra ausencias antes de que podamos ponerles nombre, Jude. Si sientes que algo no encaja en este lugar, confía en tu instinto."
                        show jude sorprendida at right, ddlc_deform
                        j "...Esa fue exactamente la frase que necesitaba oír. No sé por qué, pero me das miedo y alivio al mismo tiempo, doctor."
                    "Mantener la distancia clínica":
                        $ mod_carino('jude', -2)
                        $ mod_stat('cordura', 2)
                        show dante neutral at left
                        d "Es normal sentir desorientación los primeros días en un pabellón nuevo, Jude. Concentrémonos en tu presente."
                        show jude despectiva at right, ddlc_glitch
                        j "Claro. El manual dice que niegue la anomalía. Qué desperdicio de mente tienes cuando te escondes detrás de la bata."
            else:
                show dante pensativo at left with dissolve
                show jude arrogante at right, ddlc_deform with dissolve
                j "Otra mañana con el mismo olor a ozono, doctor. Sigo contando cuatro sombras en lugar de cinco en el comedor."
                d "Mantén la calma, Jude. Estoy atento a todo lo que ocurre en este pabellón."
                $ mod_carino('jude', 2)

        elif dia_actual <= 10:
            if "jude_b2_d6_10" not in flags:
                $ flags.add("jude_b2_d6_10")
                show dante pensativo at left with dissolve
                show jude molesta at right, ddlc_deform with dissolve

                "Las persianas del consultorio vibran sin que haya corriente de aire. Jude no se sienta; apoya ambas manos sobre tu escritorio y te mira con fijeza febril."
                j "Anoche volví a soñar con tinta roja sobre mi apellido, Dante. Y esta mañana crucé a esa chica del Pabellón B... Emma."

                show dante sorprendido at left
                d "¿Emma? ¿Ocurrió algo con ella?"

                show jude despectiva at right, ddlc_glitch
                $ g_txt = glitch_text("Ya no tiembla. Ya no baja la mirada.", 2)
                j "[g_txt]"
                j "Antes parecía un gorrión asustado que pedía perdón por respirar. Hoy me miró desde el fondo del pasillo y sus ojos... sus ojos sabían exactamente cuántas páginas tiene mi expediente."
                j "Dime la verdad, doctor: ¿qué hiciste con la otra paciente? ¿La del Pabellón C?"

                show dante pensativo at left
                d "(¿Del Pabellón C? Aparte de Lanna... ¿por qué la mente insiste en que falta un nombre que empieza con L?)"
                d "Jude, en mis registros actuales solo figuran cuatro pacientes bajo mi tutela directa junto con William en casos secundarios."

                show jude sorprendida at right, ddlc_deform
                j "[[ARCHIVO ELIMINADO]... ¿Escuchaste eso? No salió de tu boca, salió de las paredes."
                $ mod_stat('cordura', -6)

                menu:
                    "¿Cómo reaccionas ante la distorsión?"
                    "Pedirle que recuerde todo lo que pueda de Valmont y el Ala Norte":
                        $ mod_carino('jude', 5)
                        if "jude_b2_pista_valmont" not in flags:
                            $ flags.add("jude_b2_pista_valmont")
                            $ pistas_ala_norte += 1
                        show dante amable at left
                        d "Escúchame bien, Jude. Si algo está reescribiendo este hospital, la única ancla real es lo que sabes de tus socios y del Ala Norte. Dímelo ahora."
                        show jude molesta at right, ddlc_deform
                        j "Transferencias trimestrales bajo el sello de 'Fundación Santa Clara'. Mis socios en Valmont pagaban por sujetos sin reclamo legal. Cuando amenacé con ir a la fiscalía, me diagnosticaron narcisismo paranoide en veinticuatro horas."
                    "Intentar calmarla con respiración guiada":
                        $ mod_carino('jude', 2)
                        $ mod_stat('cordura', 3)
                        show dante neutral at left
                        d "Respira conmigo, Jude. Cuatro segundos adentro, cuatro afuera. No dejes que el ruido del pabellón te arranque la lucidez."
                        show jude arrogante at right, ddlc_deform
                        j "Odio admitirlo, pero tu voz sigue siendo el único sonido estable en este edificio."
            else:
                show dante pensativo at left with dissolve
                show jude molesta at right, ddlc_deform with dissolve
                j "Emma volvió a observarme desde el umbral del comedor. No le quites la vista de encima, Dante."
                d "Lo sé, Jude. No bajes la guardia, pero tampoco la provoques por tu cuenta."
                $ mod_carino('jude', 2)
                $ mod_stat('cordura', -2)

        else:
            # Bucle 2 - Acto 3 (Días 11-14)
            scene bg_consultorio at ddlc_tint_red with dissolve
            if "jude_b2_d11_14" not in flags:
                $ flags.add("jude_b2_d11_14")
                show dante sorprendido at left with dissolve
                show jude sorprendida at right, ddlc_glitch with dissolve

                "El consultorio parece estirarse hacia los bordes. La carpeta clínica de Jude sobre tu mesa cambia de título ante tus ojos antes de volver a su forma original."
                $ g_txt = glitch_text("No dejes que Emma cierre la puerta del expediente, Dante.", 3)
                j "[g_txt]"

                show dante pensativo at left
                d "Jude, quédate conmigo. ¿Qué estás viendo?"

                show jude molesta at right, ddlc_deform
                j "Veo el primer ciclo. Veo cuando me mirabas con lástima y cuando me mirabas con admiración. Veo a una chica dulce tomando el lugar de la que borraron... y diciendo que nadie volverá a sufrir si nos quedamos aquí para siempre."
                j "Yo no soy un personaje en su casa de muñecas, Dante. Soy Jude de Valmont. Y si logras llegar al Ala Norte, busca la carpeta con mis iniciales."

                $ mod_carino('jude', 4)
                $ mod_stat('cordura', -8)

                menu:
                    "¿Qué le prometes a Jude antes de que termine la sesión?"
                    "Prometer que la sacarás de San Judas y expondrás a Valmont":
                        $ mod_carino('jude', 6)
                        $ flags.add("jude_promesa_bucle2")
                        show dante amable at left
                        d "Te doy mi palabra, Jude. No importa cuántas veces intenten reiniciar estos muros, voy a sacar la verdad de Valmont a la luz."
                        show jude arrogante at right, ddlc_deform
                        j "Más te vale cumplirlo, doctor. No acepto promesas rotas ni de mis socios... ni del hombre en quien decidí confiar."
                    "Pedirle que resista mientras investigas a Emma":
                        $ mod_carino('jude', 3)
                        show dante pensativo at left
                        d "Aguanta un poco más. Necesito entender qué le pasó a Emma y qué esconde el Ala Norte antes de hacer el movimiento final."
                        show jude despectiva at right, ddlc_glitch
                        j "Entonces date prisa. Siento que mis propios recuerdos se están pixelando por los bordes."
            else:
                show dante pensativo at left with dissolve
                show jude molesta at right, ddlc_deform with dissolve
                j "Los bordes de la habitación siguen temblando, pero todavía recuerdo cada cifra de Valmont. No dejes que nos encierren en este ciclo."
                d "No lo permitiré, Jude. Aguanta un poco más."
                $ mod_carino('jude', 2)
                $ mod_stat('cordura', -2)

        return

    # =========================================================================
    # BUCLE 1 — ACTO 1 (DÍAS 1-5): SIMULADOR DE CITAS / ESGRIMA INTELECTUAL
    # =========================================================================
    if dia_actual == 1:
        show dante neutral at left with dissolve
        show jude arrogante at right with dissolve

        "Jude entra al consultorio con paso firme, como si hubiera comprado el edificio esa misma mañana. Se sienta cruzando las piernas con elegancia estudiada y observa tu escritorio."
        j "Vaya, doctor Dante. Sobrevivió a su primer turno sin salir corriendo por la puerta principal. En San Judas eso ya cuenta como una proeza."

        show dante amable at left
        d "Buenos días, Jude. Digamos que tengo más paciencia de la que aparento. ¿Cómo pasaste la noche en el Pabellón A?"

        show jude despectiva at right
        j "En una cama que debería estar en un museo de tortura, rodeada de paredes color vómito y escuchando los rezos pasivo-agresivos de la Hermana Nathaly."
        j "Pero supongo que no me llamaste para hablar de decoración de interiores. ¿Vas a hacerme el test de las manchas de tinta o prefieres preguntar si tuve una infancia difícil?"

        show dante pensativo at left
        d "Ninguna de las dos cosas. Tu expediente dice 'Trastorno Narcisista de la Personalidad con rasgos paranoides'. Yo prefiero escuchar qué dice Jude de sí misma."

        show jude sorprendida at right
        "Por una fracción de segundo, la máscara altiva de Jude se resquebraja apenas un milímetro. Inclina la cabeza, evaluándote con nuevo interés."
        j "Vaya... Qué respuesta tan astuta. Casi parece que piensas por ti mismo."

        menu:
            "¿Cómo continúas la conversación?"
            "Seguir su juego intelectual con respeto":
                $ mod_carino('jude', 5)
                show dante amable at left
                d "Me gusta pensar que un buen psiquiatra escucha antes de etiquetar. Si quieres contarme quién eres fuera de estas paredes, tienes toda mi atención."
                show jude arrogante at right
                j "Interesante. No soy una mujer fácil de impresionar, Dante, pero acabas de ganarte diez minutos de mi tiempo sin sarcasmo. Aprovecha bien ese privilegio."
            "Señalar su actitud defensiva":
                $ mod_carino('jude', -2)
                show dante neutral at left
                d "Esa armadura verbal es muy eficiente, Jude, pero aquí no necesitas defenderte de nadie."
                show jude molesta at right
                j "No confundas dignidad con armadura, doctor. Y no vuelvas a hablarme como si fueras mi salvador."

    elif dia_actual == 2:
        show dante amable at left with dissolve
        show jude arrogante at right with dissolve

        "Hoy Jude trae consigo un libro de tapa dura sin sobrecubierta. Lo deja sobre tu escritorio con un golpe seco y elegante."
        j "Tu biblioteca de hospital es deprimente, Dante. Solo tratados de psiquiatría obsoletos y panfletos religiosos. Al menos en el Pabellón A dejaron pasar esto."

        show dante pensativo at left
        d "Economía política y derecho mercantil. No es la lectura habitual en un pabellón psiquiátrico."

        show jude despectiva at right
        j "Porque no soy una paciente habitual. En Valmont dirigía una firma de inversiones con treinta y cuatro analistas bajo mi mando."
        j "¿Sabes lo que se siente pasar de firmar contratos millonarios a que una monja te cuente los cubiertos después de cenar?"

        show dante amable at left
        d "Debe ser humillante y profundamente injusto si, como dices, no deberías estar aquí."

        show jude sorprendida at right
        j "...¿Me crees?"

        menu:
            "¿Qué respondes a su pregunta directa?"
            "Decirle que su coherencia no encaja con un delirio":
                $ mod_carino('jude', 5)
                show dante pensativo at left
                d "Todavía no tengo todas las pruebas, Jude, pero tu discurso tiene estructura, memoria precisa y una lucidez que no coincide con la nota clínica que firmaron al ingresarte."
                show jude arrogante at right
                "Una sonrisa genuina—breve, casi cálida—suaviza sus facciones."
                j "Por fin alguien con ojos en la cara en este maldito hospital. Tal vez no seas tan aburrido después de todo, doctor."
            "Responder con cautela profesional":
                $ mod_carino('jude', 1)
                show dante neutral at left
                d "Mi trabajo no es creer o descreer a ciegas, sino investigar los hechos detrás de cada historia."
                show jude molesta at right
                j "Una respuesta políticamente correcta. Qué decepción, pensé que tenías más agallas."

    elif dia_actual == 3:
        show dante amable at left with dissolve
        show jude arrogante at right with dissolve

        "Antes de que Jude entre, colocas sobre la esquina del escritorio dos tazas de té negro recién preparado—sin azúcar, tal como mencionaron las notas de cocina que ella siempre pide."
        show jude sorprendida at right
        j "...¿Té Earl Grey? ¿En este agujero?"

        show dante amable at left
        d "El Sr. Gonzales me ayudó a conseguirlo en la despensa del personal. Pensé que una buena conversación merecía algo mejor que agua tibia."

        show jude arrogante at right
        "Jude toma la taza con cuidado, inhala el aroma y cierra los ojos un instante. Cuando vuelve a abrirlos, su mirada ha perdido todo el filo hostil."
        j "No sé si intentar sobornarme con té sea ético según tu código médico, Dante... pero funciona."
        j "Hablemos de Valmont. De verdad."

        show dante pensativo at left
        d "Cuando quieras empezar."

        j "Mis padres murieron cuando tenía veinticuatro años. Heredé la firma familiar junto a dos socios antiguos: Henrik y Marlowe. Durante una década hicimos crecer el capital sin mancha."
        show jude molesta at right
        j "Hasta que hace ocho meses descubrí una serie de fideicomisos fantasma. Dinero limpio saliendo de Valmont hacia una fundación médica privada... vinculada al Ala Norte de San Judas."

        menu:
            "¿Cómo reaccionas ante esta revelación?"
            "Tomar nota discreta y prometer confidencialidad":
                $ mod_carino('jude', 6)
                if "jude_b1_d3_pista_fideicomisos" not in flags:
                    $ flags.add("jude_b1_d3_pista_fideicomisos")
                    $ pistas_ala_norte += 1
                show dante pensativo at left
                d "Henrik y Marlowe... Anotaré esto fuera de la carpeta oficial, Jude. Si alguien en este hospital responde a tus socios, no conviene dejar rastro en el archivo del escritorio."
                show jude sorprendida at right
                j "...¿Fuera de la carpeta? Dante, si la Hermana Nathaly descubre que ocultas notas clínicas, podría costarte la licencia."
                d "Prefiero arriesgar la licencia que ser cómplice de un encierro ilegal."
                show jude arrogante at right
                j "Cuidado, doctor. Si sigues hablando así, voy a empezar a esperarte cada mañana con demasiadas ganas."
            "Preguntar si tiene documentos físicos que lo prueben":
                $ mod_carino('jude', 2)
                show dante neutral at left
                d "Es una acusación gravísima. ¿Conservaste copias de esos fideicomisos antes de tu ingreso?"
                show jude despectiva at right
                j "Las guardé en una caja de seguridad en Valmont... justo la noche en que irrumpieron en mi casa con una orden de internamiento de urgencia."

    elif dia_actual == 4:
        show dante neutral at left with dissolve
        show jude molesta at right with dissolve

        "Jude entra visiblemente irritada, aunque al verte suaviza la postura."
        j "Hoy el desayuno en el comedor fue un circo. Esa chica del Pabellón C, Lisbeth, se pasó veinte minutos observándome mientras fingía leer un devocionario."

        show dante sorprendido at left
        d "¿Lisbeth? Me pareció una paciente muy tranquila y reservada."

        show jude despectiva at right
        j "Las aguas mansas esconden los peores remolinos, Dante. Cuando pasó junto a mi silla, me susurró que 'los papeles importantes siempre terminan quemándose'. ¿Qué clase de niña dice algo así con una sonrisa angelical?"

        show dante pensativo at left
        d "Lo tendré en cuenta en mi sesión con ella. Pero no dejes que te saque de quicio."

        show jude arrogante at right
        j "No me saca de quicio. Solo me recuerda que aquí dentro nadie es inocente... excepto quizá tú, y eso empieza a preocuparme."
        j "Dime algo personal, Dante. Siempre escuchas, siempre anotas. ¿Por qué aceptaste un puesto en San Judas teniendo un currículum tan limpio?"

        menu:
            "¿Qué le compartes a Jude?"
            "Confesar que buscabas la verdad tras los rumores del hospital":
                $ mod_carino('jude', 5)
                show dante amable at left
                d "Porque me cansé de clínicas privadas donde solo importaba maquillar síntomas. Escuché que aquí enterraban casos difíciles, y quise comprobar quién estaba detrás."
                show jude sorprendida at right
                j "Qué ironía... Dos tercos buscando verdades en el mismo laberinto. Al menos ahora tengo con quién conversar sin sentir que hablo con una pared."
            "Mantener tu vida privada bajo reserva":
                $ mod_carino('jude', 0)
                show dante neutral at left
                d "Un médico debe mantener cierta distancia para no nublar su juicio, Jude."
                show jude despectiva at right
                j "Qué aburrido eres cuando te pones el disfraz de profesor."

    elif dia_actual == 5:
        show dante amable at left with dissolve
        show jude arrogante at right with dissolve

        "Cierre de la primera semana. Jude se acerca a la ventana del consultorio antes de sentarse, dejando que la luz de la mañana ilumine su perfil."
        j "Cinco días, doctor. Debo admitir que perdí mi propia apuesta: juraba que el viernes ya estarías pidiendo el traslado."

        show dante amable at left
        d "Todavía queda mucho trabajo por hacer, Jude. Y ahora mismo eres mi prioridad en el Pabellón A."

        show jude sorprendida at right
        "Jude se gira lentamente. Sus mejillas adquieren un leve rubor que intenta disimular alzando el mentón."
        j "Cuidado con cómo dices 'prioridad', Dante. Llevo meses rodeada de gente que me trata como una cifra o una amenaza. No estoy acostumbrada a que alguien me mire... así."

        show dante pensativo at left
        d "¿Cómo te miro?"

        show jude arrogante at right
        j "Como si valiera la pena rescatarme."
        "Se inclina hacia tu escritorio y desliza un pequeño papel doblado bajo tu carpeta."
        j "Es el número de código del fideicomiso de Valmont que vi antes de que me drogaran en mi propio despacho. Empieza por V.A.N. Si logras entrar a los archivos de la Planta Alta o al Ala Norte, búscalo."

        $ mod_carino('jude', 6)
        if "jude_codigo_van" not in flags:
            $ flags.add("jude_codigo_van")
            $ pistas_ala_norte += 1

        d "Gracias por confiar en mí, Jude. No voy a defraudarte."
        j "Eso espero, doctor... Porque si me traicionas como los demás, no pienso perdonártelo."

    # =========================================================================
    # BUCLE 1 — ACTO 2 (DÍAS 6-10): GRIETAS PSICOLÓGICAS
    # =========================================================================
    elif dia_actual == 6:
        show dante pensativo at left with dissolve
        show jude molesta at right with dissolve

        "Al iniciar la segunda semana, el ambiente en el consultorio es más frío. Jude sostiene su propio expediente—lo ha tomado del borde de tu escritorio—y pasa las hojas con el ceño fruncido."
        j "Dante, ¿por qué dice aquí que ayer tuve un episodio de agresividad verbal contra el personal de enfermería?"

        show dante sorprendido at left
        d "¿Qué? Yo no escribí eso en tu ficha. Ayer terminamos la sesión en completa calma."

        show jude despectiva at right
        j "Pues alguien lo tecleó, lo imprimió y lo selló con la firma de la Hermana Nathaly. Mira la hora del registro: 23:40. Yo estaba durmiendo."
        j "Están preparando el terreno para justificar un aumento de dosis... o un traslado al Ala Norte."

        $ mod_stat('cordura', -4)

        menu:
            "¿Qué decides hacer con la hoja alterada?"
            "Arrancar y guardar la hoja falsificada como prueba":
                $ mod_carino('jude', 5)
                if "jude_b1_d6_pista_hoja" not in flags:
                    $ flags.add("jude_b1_d6_pista_hoja")
                    $ pistas_ala_norte += 1
                show dante pensativo at left
                d "Voy a guardar esta hoja aparte y confrontar a la dirección cuando tenga respaldo. Nadie va a trasladarte sin mi firma médica."
                show jude sorprendida at right
                j "Dante... estás jugando un juego muy peligroso por mí."
            "Anotar una corrección formal en el sistema":
                $ mod_carino('jude', 1)
                show dante neutral at left
                d "Dejaré una fe de erratas oficial desmintiendo ese incidente."
                show jude molesta at right
                j "¿Una fe de erratas? ¿Crees que a la gente que compra hospitales les importa una nota al pie?"

    elif dia_actual == 7:
        show dante neutral at left with dissolve
        show jude molesta at right with dissolve

        "Jude entra más despacio de lo habitual. Sus ojeras son visibles bajo la piel pálida, y le tiembla levemente la mano derecha cuando intenta acomodarse el cabello."
        d "Jude, te ves agotada. ¿Pudiste dormir?"

        show jude despectiva at right
        j "Dormir no... me apagaron. Anoche la enfermería repartió un sedante nuevo antes de apagar las luces. Tenía un sabor metálico horrible."
        j "Lo más extraño fue que Lisbeth pasó por el pasillo de nuestro pabellón con una bandeja. ¿Desde cuándo una paciente del Pabellón C ayuda a repartir medicación en el A?"

        show dante sorprendido at left
        d "Eso viola todos los protocolos del hospital. Voy a revisarlo de inmediato."

        show jude molesta at right
        j "No te hagas el ingenuo, Dante. Aquí los protocolos solo existen cuando sirven para encerrarnos. Siento que mi memoria de esta mañana tiene... huecos. Como si alguien hubiera pasado un borrador por encima."

        $ mod_carino('jude', 3)
        $ mod_stat('cordura', -5)

    elif dia_actual == 8:
        show dante pensativo at left with dissolve
        show jude despectiva at right with dissolve

        "Hoy no hay sarcasmo en la voz de Jude. Se sienta con la espalda recta, pero sus manos están entrelazadas con fuerza sobre las rodillas."
        j "¿Quieres saber cómo se siente que te roben la vida en diez minutos, Dante?"
        j "Era un martes lluvioso en Valmont. Había citado a Henrik y Marlowe en mi biblioteca para exigirles explicaciones por los pagos a San Judas."

        show dante amable at left
        d "Te escucho, Jude. Tómate tu tiempo."

        show jude molesta at right
        j "No vinieron solos. Trajeron a un psiquiatra pagado y a dos guardias privados. Enseñaron correos falsos supuestamente escritos por mí, amenazas inventadas, informes de 'delirios de grandeza'."
        j "Cuando grité que estaban financiando experimentos humanos en el Ala Norte, el psiquiatra sonrió y escribió: 'Confirmación de ideación paranoide'. Tres horas después desperté aquí."

        show dante pensativo at left
        d "Te convirtieron la verdad en un síntoma. Es la trampa perfecta: cuanto más insistes en denunciarlos, más 'enferma' pareces en el papel."

        show jude sorprendida at right
        j "...Exacto. Por eso cuando llegaste tú, te odié los primeros cinco minutos. Pensé que eras otro verdugo con sonrisa amable."
        menu:
            "¿Qué le dices en este momento de vulnerabilidad?"
            "Tomar su mano suavemente sobre el escritorio":
                $ mod_carino('jude', 6)
                show dante amable at left
                d "No soy ellos, Jude. Y no voy a dejar que Valmont ni este hospital te borren."
                show jude sorprendida at right
                "Jude no retira la mano. Sus dedos se cierran alrededor de los tuyos con una fuerza inesperada."
                j "Si me sueltas ahora, Dante, no creo que pueda volver a armarme."
            "Mantener la escucha empática sin contacto físico":
                $ mod_carino('jude', 3)
                show dante amable at left
                d "Tu lucidez sigue intacta, Jude. Vamos a usar esa misma mente brillante para desmontar su mentira."
                show jude arrogante at right
                j "Gracias, doctor. A veces olvido que aún tengo aliados."

    elif dia_actual == 9:
        show dante pensativo at left with dissolve
        show jude molesta at right with dissolve

        "Durante la sesión, el reloj analógico de la pared emite un chasquido doble. Miras la hora: 10:14 AM. Cinco minutos después, vuelves a mirarlo: 10:12 AM."
        show jude sorprendida at right
        j "¿Lo viste tú también?"

        show dante sorprendido at left
        d "¿El reloj? Debe estar fallando la batería..."

        show jude despectiva at right
        j "No es la batería, Dante. Esta mañana encontré una frase escrita con mi propia letra en mi cuaderno: 'Solo importa Lisbeth'. Yo jamás escribiría esa estupidez."
        $ g_txt = glitch_text("Alguien está tocando los números en nuestras cabezas.", 1)
        j "[g_txt]"

        $ mod_stat('cordura', -6)
        $ mod_carino('jude', 2)

    elif dia_actual == 10:
        show dante pensativo at left with dissolve
        show jude molesta at right, ddlc_shake with dissolve

        "Jude entra respirando con dificultad. Cierra la puerta del consultorio con pestillo—algo que nunca había hecho."
        j "Dante, escúchame. Algo en este hospital se está rompiendo. Las otras pacientes... Emma parece aterrorizada hasta de su propia sombra, Ruddy dice que escucha pasos detrás de las paredes, y Lanna está pintando códigos que ni ella entiende."

        show dante sorprendido at left
        d "Jude, baja la voz. ¿Qué viste exactamente?"

        show jude despectiva at right, ddlc_reset
        j "Vi a la Hermana Nathaly discutiendo con alguien por teléfono sobre 'la contención del Pabellón A' y mencionando el nombre de mi socio Henrik."
        j "El tiempo se nos acaba. Si no entras pronto al Ala Norte o no consigues pruebas definitivas en la Planta Alta, van a cerrarnos la boca a los dos."

        $ mod_carino('jude', 4)
        $ mod_stat('cordura', -5)

    # =========================================================================
    # BUCLE 1 — ACTO 3 (DÍAS 11-14): CAOS DDLC
    # =========================================================================
    elif dia_actual == 11:
        scene bg_consultorio at ddlc_tint_red with dissolve
        show dante sorprendido at left with dissolve
        show jude molesta at right, ddlc_shake with dissolve

        "Una luz rojiza se filtra por las rendijas de la puerta, tiñendo las carpetas clínicas del escritorio como si estuvieran empapadas."
        j "Dante... ¿por qué siento que cuando intento hablar de Valmont, las palabras se me traban en la garganta?"

        show jude despectiva at right, ddlc_glitch
        $ g_txt = glitch_text("Trastorno Narcisista. Trastorno Narcisista. No, yo no soy eso.", 2)
        j "[g_txt]"

        show dante pensativo at left
        d "¡Jude! Mírame a los ojos. Concéntrate en mi voz."

        show jude sorprendida at right, ddlc_shake
        j "Es como si alguien estuviera sobrescribiendo mi mente, doctor. Siento que mi afecto, mi rabia, mis recuerdos... todo está metido en una tabla que alguien más edita."
        $ mod_stat('cordura', -8)
        $ mod_carino('jude', 3)

    elif dia_actual == 12:
        scene bg_consultorio at ddlc_tint_red with dissolve
        show dante pensativo at left with dissolve
        show jude despectiva at right, ddlc_glitch with dissolve

        "Jude no mira a Dante cuando entra. Mira directamente al frente, más allá de la pantalla, con los ojos muy abiertos."
        j "¿Quién está ahí atrás? No me refiero a usted, doctor... Me refiero a quien está pasando las líneas."

        show dante sorprendido at left
        d "¿Jude? ¿Con quién hablas?"

        show jude molesta at right, ddlc_shake
        $ g_txt = glitch_text("Lisbeth está en el archivo. Ella está cambiando nuestros valores.", 2)
        j "[g_txt]"
        j "No me mires como si hubiera perdido la razón, Dante. ¡Tú también lo sientes! Sientes que los días se repiten como un bucle mal cerrado."

        $ mod_stat('cordura', -8)
        $ mod_carino('jude', 4)

    elif dia_actual == 13:
        scene bg_consultorio at ddlc_tint_red with dissolve
        show dante sorprendido at left with dissolve
        show jude sorprendida at right, ddlc_glitch with dissolve

        "Tu propia bata parece pesar toneladas. Sobre el escritorio, el expediente de Jude parpadea: por un segundo su nombre aparece tachado en tinta negra."
        j "Dante... tengo miedo. Por primera vez en mi vida tengo verdadero pánico."
        j "Pude enfrentar a mis socios, pude soportar este maldito sanatorio, pero no sé cómo pelear contra algo que borra mis recuerdos mientras hablo contigo."

        menu:
            "¿Cómo sostienes a Jude en medio del colapso?"
            "Abrazarla con firmeza y recordarle quién es":
                $ mod_carino('jude', 6)
                $ mod_stat('cordura', -4)
                show dante amable at left
                d "Eres Jude de Valmont. No eres un diagnóstico, no eres una cifra en un archivo y nadie va a borrarte mientras yo esté aquí."
                show jude sorprendida at right, ddlc_shake
                j "Dante... no me sueltes. Si este mundo se reinicia mañana, prométeme que vas a volver a buscarme."
            "Mantenerla anclada con los hechos del caso":
                $ mod_carino('jude', 3)
                show dante pensativo at left
                d "Repite conmigo: Henrik y Marlowe, fideicomisos V.A.N., Ala Norte de San Judas. No dejes que te quiten los hechos."
                show jude molesta at right, ddlc_glitch
                j "V.A.N... Ala Norte... Sí. Todavía puedo sostenerlo."

    else:
        # Día 14 del Bucle 1
        scene bg_consultorio at ddlc_tint_red with dissolve
        show dante pensativo at left with dissolve
        show jude arrogante at right, ddlc_glitch with dissolve

        "Es el último día del ciclo. El aire del consultorio vibra como si todo el edificio estuviera a punto de colapsar hacia adentro."
        j "Llegamos al borde, doctor. Hoy todo va a reventar... siento la presencia de Lisbeth detrás de cada puerta."

        show dante amable at left
        d "Pase lo que pase hoy, Jude, no voy a olvidarme de ti ni de lo que descubrimos juntos."

        show jude sorprendida at right, ddlc_deform
        $ g_txt = glitch_text("Si volvemos a empezar... busca V.A.N. No confíes en la dulzura.", 3)
        j "[g_txt]"
        j "Adiós por ahora, Dante. O hasta la próxima primera sesión."
        $ mod_carino('jude', 5)
        $ mod_stat('cordura', -10)

    return


## =============================================================================
## EVENTOS DE LOCACIONES DE JUDE
## =============================================================================

label evento_patio_jude:

    scene bg_patio with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.0

    if bucle == 2:
        if "jude_patio_b2" not in flags:
            $ flags.add("jude_patio_b2")
            show dante pensativo at left with dissolve
            show jude arrogante at right, ddlc_deform with dissolve

            "Encuentras a Jude junto a la verja oxidada del patio, mirando los árboles secos como si recordara un verano que nunca existió en este ciclo."
            j "Qué curioso, Dante. En este patio siempre hay exactamente tres bancos vacíos... aunque juraría que antes alguien se sentaba en el cuarto a leer."

            show dante amable at left
            d "El aire fresco ayuda a pensar mejor que el consultorio. ¿Qué ves más allá de la verja?"

            show jude despectiva at right, ddlc_glitch
            $ g_txt = glitch_text("Camiones sin matrícula descargando cajas hacia el Ala Norte.", 2)
            j "[g_txt]"
            j "Ya lo habíamos visto antes, ¿verdad? Tú y yo, de pie aquí mismo, fingiendo que este lugar es un hospital normal."

            $ mod_carino('jude', 4)
            $ mod_stat('cordura', -4)
            if "jude_patio_b2_camiones" not in flags:
                $ flags.add("jude_patio_b2_camiones")
                $ pistas_ala_norte += 1
        else:
            show dante pensativo at left with dissolve
            show jude arrogante at right, ddlc_deform with dissolve
            j "La verja sigue intacta y el cuarto banco sigue vacío. Apresúrate antes de que vuelvan a mover los suministros."
            d "No perderemos de vista el portón lateral, Jude."

    elif acto == 1:
        if "jude_patio_a1" not in flags:
            $ flags.add("jude_patio_a1")
            show dante amable at left with dissolve
            show jude arrogante at right with dissolve

            "El patio está bañado por una luz dorada de media tarde. Jude camina por el sendero de grava con las manos en los bolsillos de su abrigo, manteniendo intacto su porte de Valmont."
            j "Vaya, el doctor salió de su cueva clínica. ¿Viene a vigilar que no escale la verja?"

            show dante amable at left
            d "Solo vine a tomar aire. Aunque la compañía mejora bastante el paisaje."

            show jude sorprendida at right
            "Jude suelta una risa breve, genuinamente halagada."
            j "Directo al grano, ¿eh? Me gusta eso en un hombre. Camina conmigo un momento, Dante."
            j "Aquí fuera, lejos de los fluorescentes, casi puedo recordar el olor de la lluvia en Valmont."

            menu:
                "¿Cómo aprovechas el paseo por el patio?"
                "Preguntarle qué es lo que más extraña de su vida anterior":
                    $ mod_carino('jude', 5)
                    show dante amable at left
                    d "Más allá del poder y la firma... ¿qué extrañas de verdad cuando estás sola en el Pabellón A?"
                    show jude arrogante at right
                    j "El silencio elegido, no impuesto. Tomar café frente a mi ventanal a las seis de la mañana sabiendo que nadie decidía por mí. Y..."
                    j "Bueno. Ahora también tendría que añadir conversaciones como esta."
                "Observar con ella la entrada de suministros del patio":
                    $ mod_carino('jude', 3)
                    if "jude_patio_a1_suministros" not in flags:
                        $ flags.add("jude_patio_a1_suministros")
                        $ pistas_ala_norte += 1
                    show dante pensativo at left
                    d "Mira hacia el portón lateral, Jude. Ese camión no lleva logotipos médicos."
                    show jude molesta at right
                    j "Es el mismo tipo de transporte privado que vi en los registros de mis socios. Están moviendo material hacia el Ala Norte a plena vista."
        else:
            show dante amable at left with dissolve
            show jude arrogante at right with dissolve
            j "¿Otro paseo por el jardín, doctor? Al menos aquí fuera se respira mejor que en el Pabellón A."
            d "Siempre viene bien despejar la mente unos minutos, Jude."

    elif acto == 2:
        if "jude_patio_a2" not in flags:
            $ flags.add("jude_patio_a2")
            show dante pensativo at left with dissolve
            show jude molesta at right with dissolve

            "El cielo sobre el patio está cubierto de nubes plomizas. Jude permanece pegada a la sombra del muro, vigilando el portón de servicio."
            j "Llegas justo a tiempo, Dante. Hace diez minutos vi al Sr. Gonzales discutiendo en voz baja con la Hermana Nathaly junto al cobertizo."

            show dante sorprendido at left
            d "¿Gonzales? Él siempre parece tan tranquilo..."

            show jude despectiva at right
            j "Porque lleva veinte años sobreviviendo aquí. Me miró de reojo y dejó caer esto cerca de mi banco antes de irse."
            "Jude te muestra una etiqueta de envío arrancada: 'DESTINO: ALA NORTE — REF. VALMONT-09'."
            $ mod_carino('jude', 5)
            if "jude_patio_a2_etiqueta" not in flags:
                $ flags.add("jude_patio_a2_etiqueta")
                $ pistas_ala_norte += 1
            $ mod_stat('cordura', -3)
        else:
            show dante pensativo at left with dissolve
            show jude molesta at right with dissolve
            j "El portón de servicio está cerrado con candado doble desde esta mañana. Esa etiqueta que encontramos los delata."
            d "La tengo a buen recaudo, Jude."

    else:
        # Acto 3
        scene bg_patio at ddlc_tint_red with dissolve
        if "jude_patio_a3" not in flags:
            $ flags.add("jude_patio_a3")
            show dante sorprendido at left with dissolve
            show jude sorprendida at right, ddlc_glitch with dissolve

            "Las hojas de los árboles del patio parecen congeladas en medio de una ráfaga de viento. Jude se sujeta las sienes."
            $ g_txt = glitch_text("El cielo no se mueve, Dante. Es una imagen plana.", 2)
            j "[g_txt]"
            j "Acompáñame adentro antes de que nos vean mirando las costuras de este sitio."
            $ mod_carino('jude', 3)
            $ mod_stat('cordura', -6)
        else:
            show dante sorprendido at left with dissolve
            show jude sorprendida at right, ddlc_glitch with dissolve
            j "No te quedes mirando el cielo demasiado tiempo, Dante. Volvamos al edificio."

    return


label evento_habitacion_jude:

    scene bg_habitaciones with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.0

    if bucle == 2:
        if "jude_hab_b2" not in flags:
            $ flags.add("jude_hab_b2")
            show dante pensativo at left with dissolve
            show jude molesta at right, ddlc_deform with dissolve

            "La habitación de Jude en el Pabellón A es espartana pero impecable. Sobre su mesa de noche hay un cuaderno abierto con tachaduras violentas."
            j "No deberías estar en el cuarto de una paciente a solas, doctor... aunque supongo que a estas alturas las reglas de este archivo ya no importan."

            show dante amable at left
            d "¿Qué escribiste en ese cuaderno, Jude?"

            show jude despectiva at right, ddlc_glitch
            $ g_txt = glitch_text("Escribí tu nombre diez veces para no olvidarlo cuando cambie el día.", 2)
            j "[g_txt]"
            if acto >= 2:
                j "Y debajo escondí las cifras de Valmont. Si Emma viene a revisar este pabellón, no dejes que toque mi cama."
            else:
                j "Y debajo escondí las cifras de Valmont. Si la Hermana Nathaly o algún enfermero vienen a revisar este pabellón, no dejes que toquen mi cama."

            $ mod_carino('jude', 5)
            $ mod_stat('cordura', -5)
        else:
            show dante pensativo at left with dissolve
            show jude molesta at right, ddlc_deform with dissolve
            j "Las cifras de Valmont siguen escondidas bajo el colchón. No confíes en nadie fuera de esta puerta, Dante."
            d "Las mantendremos a salvo, Jude."

    elif acto == 1:
        if "jude_hab_a1" not in flags:
            $ flags.add("jude_hab_a1")
            show dante neutral at left with dissolve
            show jude arrogante at right with dissolve

            "Haces una ronda de verificación en el Pabellón A y encuentras la puerta de Jude entreabierta. Todo en su cuarto está doblado y alineado con precisión milimétrica."
            j "Vaya, qué visita tan inesperada. Pase, doctor, pero límpiese los pies metafóricamente; esta es mi única fortaleza aquí dentro."

            show dante amable at left
            d "Impresiona lo ordenado que mantienes este espacio, Jude."

            show jude despectiva at right
            j "Cuando te quitan el control de tu empresa, tu cuenta bancaria y tu libertad, aprendes a controlar al menos el ángulo en que reposa tu almohada."
            "Jude levanta suavemente el borde del colchón y saca un recorte de periódico amarillento de Valmont."
            j "Esta es mi foto antes de entrar aquí. Mírala bien, Dante. No soy la lunática que describen tus carpetas."

            menu:
                "¿Qué le respondes al ver el recorte?"
                "Reconocer la injusticia que cometieron contra ella":
                    $ mod_carino('jude', 5)
                    show dante amable at left
                    d "Veo a una mujer brillante a la que traicionaron por tener principios. Vamos a devolverte tu lugar, Jude."
                    show jude sorprendida at right
                    j "...Eres peligroso para mi orgullo, Dante. Sigue así y terminaré bajando la guardia del todo."
                "Preguntar cómo logró esconder el recorte":
                    $ mod_carino('jude', 2)
                    show dante pensativo at left
                    d "¿Cómo lo pasaste por el registro de ingreso?"
                    show jude arrogante at right
                    j "En el forro del abrigo. Subestimar a una mujer de Valmont siempre sale caro."
        else:
            show dante amable at left with dissolve
            show jude arrogante at right with dissolve
            j "Todo sigue en su ángulo exacto, doctor. El recorte sigue bajo el colchón, lejos de las manos de Nathaly."
            d "Me alegra saberlo. Descansa cuando puedas, Jude."

    elif acto == 2:
        if "jude_hab_a2" not in flags:
            $ flags.add("jude_hab_a2")
            show dante pensativo at left with dissolve
            show jude molesta at right with dissolve

            "Encuentras a Jude sentada en el suelo de su habitación, rodeada de notas rotas."
            j "Alguien entró mientras estaba en el comedor, Dante. Mis cosas siguen en su sitio, pero mis apuntes sobre Henrik desaparecieron."

            show dante sorprendido at left
            d "¿Tienes idea de quién tiene llave de este pabellón?"

            show jude despectiva at right
            j "La Hermana Nathaly... y cualquiera a quien ella deje pasar. Siento que me están acorralando en mi propio cuarto."
            $ mod_carino('jude', 4)
            $ mod_stat('cordura', -4)
        else:
            show dante pensativo at left with dissolve
            show jude molesta at right with dissolve
            j "He dejado de anotar nombres en papel suelto. Si vuelven a registrar mi habitación, no encontrarán nada más."
            d "Haces bien, Jude. Memoriza lo esencial y déjame el resto a mí."

    else:
        scene bg_habitaciones at ddlc_tint_red with dissolve
        if "jude_hab_a3" not in flags:
            $ flags.add("jude_hab_a3")
            show dante pensativo at left with dissolve
            show jude sorprendida at right, ddlc_shake with dissolve

            "Las paredes del cuarto de Jude muestran sombras que no corresponden a ningún mueble."
            j "¡Dante! ¡Qué bueno que viniste! Escuché mi propia voz hablando desde el pasillo, pero yo estaba aquí sentada."
            $ mod_carino('jude', 4)
            $ mod_stat('cordura', -7)
        else:
            show dante pensativo at left with dissolve
            show jude sorprendida at right, ddlc_shake with dissolve
            j "Las sombras siguen pegadas a la puerta, Dante. No te alejes demasiado del pabellón."

    return


label evento_planta_alta_jude:

    scene bg_planta_alta with fade
    play music "audio/bgm_pasillo.ogg" if_changed fadein 1.0

    if bucle == 2:
        if "jude_planta_b2" not in flags:
            $ flags.add("jude_planta_b2")
            show dante pensativo at left with dissolve
            show jude molesta at right, ddlc_deform with dissolve

            "En el archivo de la Planta Alta, Jude señala una gaveta metálica forzada."
            j "Ya estuve aquí en el otro ciclo, ¿no es así, Dante? Sé exactamente qué carpeta está al fondo a la izquierda."

            show dante sorprendido at left
            d "Ábrela con cuidado. Veamos qué quedó."

            show jude despectiva at right, ddlc_glitch
            "Saca un recibo de transferencia bancaria con el sello de Valmont y el código V.A.N. intacto."
            if acto >= 2:
                j "Al menos los números de mi firma resisten mejor que las personas en este lugar. Toma, guárdalo antes de que Emma o Nathaly suban las escaleras."
            else:
                j "Al menos los números de mi firma resisten mejor que las personas en este lugar. Toma, guárdalo antes de que Nathaly o algún guardia suban las escaleras."
            $ mod_carino('jude', 5)
            if "prueba_valmont_b2_obtenida" not in flags:
                $ flags.add("prueba_valmont_b2_obtenida")
                $ pistas_ala_norte += 2
        else:
            show dante pensativo at left with dissolve
            show jude molesta at right, ddlc_deform with dissolve
            j "La gaveta ya está vacía; guardaste el recibo bancario con el código V.A.N. No tiene sentido arriesgarnos más tiempo aquí arriba."
            d "Tienes razón, Jude. Bajemos antes de que suba Nathaly."

    elif acto == 1:
        if "jude_planta_a1" not in flags:
            $ flags.add("jude_planta_a1")
            show dante pensativo at left with dissolve
            show jude arrogante at right with dissolve

            "Te cruzas con Jude en el rellano de la Planta Alta, supuestamente restringida para pacientes sin escolta."
            d "Jude, ¿qué haces aquí arriba? Si la Hermana Nathaly te ve..."

            show jude despectiva at right
            j "Estaba 'buscando la enfermería', doctor. Pero ya que estás aquí, mira por la puerta entreabierta de contabilidad."
            j "En la mesa hay cajas con el membrete de mi antigua firma en Valmont. No estoy loca, Dante. Mi dinero está pagando las reformas de este edificio."

            $ mod_carino('jude', 4)
            if "jude_planta_a1_contabilidad" not in flags:
                $ flags.add("jude_planta_a1_contabilidad")
                $ pistas_ala_norte += 1
        else:
            show dante pensativo at left with dissolve
            show jude arrogante at right with dissolve
            j "Ya cerraron contabilidad con llave, pero esas cajas de Valmont no van a desaparecer solas."
            d "Baja al pabellón antes de la ronda, Jude. Ya tengo suficiente para empezar a tirar del hilo."

    elif acto == 2:
        if "jude_planta_a2" not in flags:
            $ flags.add("jude_planta_a2")
            show dante pensativo at left with dissolve
            show jude molesta at right with dissolve

            "Aprovechando un cambio de turno, acompañas a Jude al archivo de la Planta Alta. Encuentran un libro de ingresos oculto."
            j "Aquí está: 'Ingreso involuntario — Jude de Valmont. Autorizado por Henrik V. y Dirección San Judas. Observación: Mantener aislada del contacto externo'."
            show dante sorprendido at left
            d "Esto es una prueba irrefutable de secuestro institucional. Con esto y las facturas del Ala Norte podemos hundirlos."
            $ mod_carino('jude', 6)
            if "prueba_valmont_obtenida" not in flags:
                $ flags.add("prueba_valmont_obtenida")
                $ pistas_ala_norte += 2
        else:
            show dante pensativo at left with dissolve
            show jude molesta at right with dissolve
            j "El libro de ingresos ya está registrado en tus notas. Salgamos de aquí antes de que cambie el turno."
            d "Vamos, Jude."

    else:
        scene bg_planta_alta at ddlc_tint_red with dissolve
        if "jude_planta_a3" not in flags:
            $ flags.add("jude_planta_a3")
            show dante pensativo at left with dissolve
            show jude despectiva at right, ddlc_glitch with dissolve

            "Los archivadores de la Planta Alta están llenos de hojas en blanco, excepto una carpeta que sangra tinta roja."
            $ g_txt = glitch_text("Todo se repite hasta que rompas el Ala Norte, Dante.", 2)
            j "[g_txt]"
            $ mod_carino('jude', 3)
            $ mod_stat('cordura', -6)
        else:
            show dante pensativo at left with dissolve
            show jude despectiva at right, ddlc_glitch with dissolve
            j "Las hojas en blanco siguen multiplicándose en los archivadores. No perdamos tiempo aquí."

    return


## =============================================================================
## FINALES DE JUDE
## =============================================================================

label final_jude_bueno:

    $ hud_visible = False
    scene bg_pasillo with fade
    play music "audio/bgm_casa.ogg" fadein 1.5

    show dante amable at left with dissolve
    show jude arrogante at right with dissolve

    "Tres semanas después de entregar a la fiscalía el dossier completo sobre Valmont y los experimentos del Ala Norte, las puertas de hierro del Hospital San Judas se abren por última vez para Jude."
    "Viste un abrigo oscuro impecable, sin bata ni número de pabellón. Cuando se detiene en el umbral, por primera vez no hay arrogancia en su postura, sino una calma luminosa."

    j "Henrik y Marlowe están bajo arresto preventivo. Mis cuentas han sido descongeladas y el consejo de Valmont está pidiendo disculpas por escrito."
    show dante amable at left
    d "Y tu diagnóstico falso quedó anulado oficialmente esta mañana. Eres libre, Jude."

    show jude sorprendida at right
    "Jude da un paso hacia ti, acortando la distancia que durante semanas separó el escritorio de tu consultorio."
    j "Todos en la ciudad piensan que sobreviví gracias a mi apellido o a mis abogados. Pero tú y yo sabemos la verdad."
    j "Sin un psiquiatra terco que se atreviera a escuchar detrás de mi soberbia, todavía estaría pudriéndome en el Pabellón A."

    show dante pensativo at left
    d "¿Qué harás ahora que recuperaste la firma?"

    show jude arrogante at right
    j "Limpiar cada rastro de corrupción que dejaron mis socios... y asegurarme de que el Dr. Dante acepte una invitación a cenar en Valmont este viernes. Sin carpetas clínicas, sin té tibio y sin batas blancas."

    d "Trato hecho, señorita Valmont."
    j "Llámame simplemente Jude, Dante. Ya te ganaste ese derecho."

    "Caminan juntos hacia la salida mientras el sol de la mañana disipa la niebla sobre San Judas. Por primera vez en mucho tiempo, el expediente de Jude se cierra con tinta limpia."
    "FINAL BUENO DE JUDE — Libertad en Valmont."
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return


label final_jude_tragico:

    $ hud_visible = False
    scene bg_consultorio at ddlc_tint_red with fade
    play music "audio/bgm_pasillo.ogg" fadein 1.0

    show dante sorprendido at left with dissolve
    show jude molesta at right, ddlc_deform with dissolve

    "Llegas demasiado tarde al consultorio. La puerta del Pabellón A ya ha sido sellada por orden directa de la dirección tras una llamada urgente desde Valmont."
    "Encuentras a Jude sentada en la silla de siempre, pero su mirada está perdida en un punto vacío de la pared. La dosis de sedantes y la presión constante han hecho mella en su lucidez."

    d "¡Jude! Escúchame, ya tengo parte de las pruebas, vamos a apelar tu ingreso..."

    show jude despectiva at right, ddlc_glitch
    $ g_txt = glitch_text("¿Pruebas? Henrik dijo que todo estaba en mi cabeza...", 2)
    j "[g_txt]"
    j "No te esfuerces, doctor. Tenías razón... soy solo una mujer narcisista inventando conspiraciones. Al menos en el Ala Norte dejaré de molestar a la gente importante."

    show dante pensativo at left
    d "Jude, no digas eso. ¡Tú sabes lo que hicieron!"

    show jude sorprendida at right, ddlc_deform
    "Por un segundo, un destello de la antigua Jude cruza sus ojos llenos de lágrimas antes de apagarse por completo."
    j "Gracias por escucharme mientras aún quedaba alguien dentro de mí, Dante... Lástima que no alcanzamos a salir."

    hide jude with dissolve
    "Dos enfermeros la acompañan hacia el corredor del Ala Norte. Sobre tu escritorio queda únicamente su expediente sellado con una palabra en rojo: IRRECUPERABLE."
    "FINAL TRÁGICO DE JUDE — Silenciada en el Pabellón."
    python:
        while renpy.call_stack_depth() > 0:
            renpy.pop_call()
    return
