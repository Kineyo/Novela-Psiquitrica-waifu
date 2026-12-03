# Juego corto introductorio alineado con proyecto_de_novela_visual.md
# Todos los sprites (personaje_expresion.png) y fondos (bg_escenario.png) están en game/images/

# Ajuste de fondos a 1920x1080 sin deformarse.
image bg_casa = Transform("images/bg_casa.png", xysize=(1920, 1080), fit="cover")
image bg_pasillo = Transform("images/bg_pasillo.png", xysize=(1920, 1080), fit="cover")
image bg_consultorio = Transform("images/bg_consultorio.png", xysize=(1920, 1080), fit="cover")

# Definición de expresiones por tag de personaje (con espacio para que Ren'Py
# reemplace automáticamente la expresión anterior sin amontonarlas).
image michael neutral = "images/michael_neutral.png"
image michael pensativo = "images/michael_pensativo.png"
image michael sorprendido = "images/michael_sorprendido.png"
image michael amable = "images/michael_amable.png"

image nathaly estricta = "images/nathaly_estricta.png"
image nathaly seria = "images/nathaly_seria.png"
image nathaly desaprobatoria = "images/nathaly_desaprobatoria.png"

image gonzales amigable = "images/gonzales_amigable.png"
image gonzales sonriendo = "images/gonzales_sonriendo.png"
image gonzales resignado = "images/gonzales_resignado.png"

image william extrano = "images/william_extrano.png"
image william alterado = "images/william_alterado.png"
image william susurrando = "images/william_susurrando.png"

image jude arrogante = "images/jude_arrogante.png"
image jude molesta = "images/jude_molesta.png"
image jude despectiva = "images/jude_despectiva.png"
image jude sorprendida = "images/jude_sorprendida.png"

image emma timida = "images/emma_timida.png"
image emma triste = "images/emma_triste.png"
image emma nerviosa = "images/emma_nerviosa.png"
image emma aliviada = "images/emma_aliviada.png"

image ruddy tensa = "images/ruddy_tensa.png"
image ruddy enojada = "images/ruddy_enojada.png"
image ruddy impaciente = "images/ruddy_impaciente.png"
image ruddy sorprendida = "images/ruddy_sorprendida.png"

image lisbeth neutral = "images/lisbeth_neutral.png"
image lisbeth amable = "images/lisbeth_amable.png"
image lisbeth inquietante = "images/lisbeth_inquietante.png"
image lisbeth pensativa = "images/lisbeth_pensativa.png"

image lanna impredecible = "images/lanna_impredecible.png"
image lanna frustrada = "images/lanna_frustrada.png"
image lanna euforica = "images/lanna_euforica.png"
image lanna decaida = "images/lanna_decaida.png"

# Declaración de personajes.
define m = Character("Dr. Michael", color="#4da6ff")
define n = Character("Hermana Nathaly", color="#b3b3cc")
define g = Character("Sr. Gonzales", color="#66cc99")
define w = Character("William", color="#9966cc")

define j = Character("Jude", color="#cc3355")
define e = Character("Emma", color="#809fff")
define r = Character("Ruddy", color="#ff704d")
define li = Character("Lisbeth", color="#99e6e6")
define la = Character("Lanna", color="#e6b800")


# El juego comienza aquí.
label start:

    # -------------------------------------------------------------------------
    # ESCENA 1: LA CASA DEL PROTAGONISTA
    # -------------------------------------------------------------------------
    scene bg_casa with fade
    show michael neutral at center with dissolve

    "6:45 AM. El departamento permanece en silencio mientras terminas de abotonar tu bata."
    m "Primer día oficial. Todavía me sorprende que me contrataran tan rápido a los veinticinco años..."

    show michael pensativo at center
    m "Todo el mundo en la ciudad habla pestes de ese hospital psiquiátrico. Dicen que los expedientes se pierden y que nadie dura más de un mes."

    show michael amable at center
    m "Pero alguien tiene que escuchar a esas personas. Mantén la calma, sé profesional... y descubre qué pasa ahí dentro."

    # -------------------------------------------------------------------------
    # ESCENA 2: PASILLOS DEL HOSPITAL (PERSONAJES SECUNDARIOS)
    # -------------------------------------------------------------------------
    scene bg_pasillo with fade

    "El olor a desinfectante antiguo y humedad impregna los corredores del hospital. Las luces fluorescentes zumban sobre tu cabeza."

    show michael neutral at left with dissolve
    show nathaly estricta at right with dissolve

    n "Llega puntual, doctor Michael. Eso es al menos un buen comienzo."
    m "Buenos días, Hermana Nathaly. Gracias por la oportunidad."

    show nathaly seria at right
    n "No me agradezca todavía. Este hospital no es un lugar para médicos blandos. Aquí la disciplina y la fe sostienen el orden donde la mente falla."
    n "Ni bien cruce esa puerta, le serán asignados cinco casos prioritarios. Espérelos en su consultorio."

    menu:
        "¿Cómo respondes a la Hermana Nathaly?"
        "Mostrar disposición profesional":
            show michael amable at left
            m "Entendido, Hermana. Haré mi trabajo con el mayor rigor posible."
            show nathaly seria at right
            n "Eso espero. Dios observa cada decisión que tome aquí."
        "Preguntar por los rumores del hospital":
            show michael pensativo at left
            m "He oído que este lugar tiene una reputación... complicada. ¿Hay algo que deba saber?"
            show nathaly desaprobatoria at right
            n "Los chismes son obra de mentes ociosas. Limítese a sus cinco pacientes y no husmee donde no le corresponde."

    hide nathaly with dissolve

    "La directora se aleja con pasos rígidos por el pasillo."

    show gonzales amigable at right with dissolve
    g "¡Buenos días, doctor! ¿Nuevo por aquí? Soy el Sr. Gonzales, el conserje."

    show michael amable at left
    m "Mucho gusto, Sr. Gonzales. Soy Michael."

    show gonzales sonriendo at right
    g "No le haga mucho caso al tono de la Hermana Nathaly. Llevo años limpiando estos pisos y, créame, he visto de todo."

    show gonzales resignado at right
    g "Aquí siempre hay un poco de caos, pero uno aprende a sonreír y seguir adelante. Si necesita algo, búsqueme."

    hide gonzales with dissolve

    "Justo cuando estás por abrir la puerta de tu consultorio, una figura encorvada pasa murmurando junto a la pared."

    show william extrano at right with dissolve
    w "Otro traje blanco... ¿También vienes a escuchar lo que dicen las paredes, doctor?"

    show michael sorprendido at left
    m "¿Disculpa? ¿Necesitas ayuda?"

    show william susurrando at right
    w "Los demás dicen que es psicosis... pero yo sé lo que vive en el ala norte. No te duermas en tu consultorio."

    show william alterado at right
    w "¡Jajaja...! Perdón, perdón... ya me llevan, ya me voy."

    hide william with dissolve
    show michael pensativo at left
    m "(Ese debe ser William... El expediente mencionaba un ingreso por supuesta posesión, aunque el diagnóstico oficial es psicosis. Qué lugar tan extraño.)"

    # -------------------------------------------------------------------------
    # ESCENA 3: EL CONSULTORIO (LAS 5 PACIENTES PRINCIPALES)
    # -------------------------------------------------------------------------
    scene bg_consultorio with fade

    "Entras a tu consultorio y encuentras cinco carpetas sobre el escritorio. Uno a uno, comienzas a recibir a tus casos asignados para una primera toma de contacto."

    # --- Paciente 1: Jude ---
    show michael neutral at left with dissolve
    show jude arrogante at right with dissolve

    "La primera en entrar camina como si fuera la dueña del edificio. Te observa de arriba abajo antes de sentarse."
    j "Así que tú eres el nuevo psiquiatra. Qué joven. Dime, ¿de verdad crees que tienes la capacidad para analizarme?"

    show michael amable at left
    m "Buenos días, Jude. No vengo a juzgarte, solo a conocerte y empezar a trabajar juntos."

    show jude despectiva at right
    j "Todos dicen lo mismo. Soy superior a la gente que me rodea y por eso me encerraron aquí. No pierdas mi tiempo con preguntas absurdas."

    show jude molesta at right
    j "Volveremos a hablar cuando demuestres que estás a mi altura."
    hide jude with dissolve

    # --- Paciente 2: Emma ---
    show emma timida at right with dissolve

    "La siguiente paciente entra casi sin hacer ruido, abrazando las mangas de su suéter."
    m "Pasa, Emma. Toma asiento, por favor. Estás segura aquí."

    show emma nerviosa at right
    e "Lo... lo siento, doctor. No quiero quitarle su tiempo. Sé que probablemente hay casos más importantes que el mío..."

    show emma triste at right
    e "A veces siento que ni siquiera debería estar aquí ocupando espacio."

    show michael amable at left
    m "Tu historia importa tanto como la de cualquiera, Emma. Iremos a tu ritmo."

    show emma aliviada at right
    e "...Gracias, doctor Michael. Eso... se siente un poco mejor."
    hide emma with dissolve

    # --- Paciente 3: Ruddy ---
    show ruddy tensa at right with dissolve

    "Apenas se cierra la puerta tras Emma, entra Ruddy caminando de un lado a otro sin sentarse."
    r "¡Genial, otro doctor más! ¿Cuántos van ya este año? ¿Tres? ¿Cuatro?"

    show michael neutral at left
    m "Hola, Ruddy. Si quieres puedes sentarte para que conversemos más cómodos."

    show ruddy impaciente at right
    r "¡No quiero sentarme! Odio esperar, odio este cuarto y odio que todos me miren como si fuera a explotar en cualquier segundo."

    show ruddy enojada at right
    r "No me des sermones, ¿entendido? Solo dime qué quieres de mí."

    show michael pensativo at left
    m "Solo quería presentarme hoy, Ruddy. Mañana hablaremos con más calma."

    show ruddy sorprendida at right
    r "...¿Ya está? Qué raro eres. Bueno, mejor para mí."
    hide ruddy with dissolve

    # --- Paciente 4: Lisbeth ---
    show lisbeth neutral at right with dissolve

    "La cuarta paciente es la más joven. Entra en completo silencio y se sienta con las manos juntas sobre el regazo."
    m "Hola, Lisbeth. Bienvenida. ¿Cómo te sientes hoy?"

    show lisbeth amable at right
    li "Estoy muy bien, doctor Michael. Tiene una voz muy tranquila."

    show michael amable at left
    m "Me alegra escucharlo. Si hay algo que quieras contarme hoy, te escucho."

    show lisbeth pensativa at right
    li "..."

    show lisbeth inquietante at right
    li "Todavía no es momento. Pero sé que nos llevaremos muy bien... si usted también guarda nuestros secretos."
    hide lisbeth with dissolve

    # --- Paciente 5: Lanna ---
    show lanna impredecible at right with dissolve

    "La última paciente entra tarareando una melodía errática, con manchas de pintura seca en los dedos."
    la "¡Vaya, vaya! Un lienzo en blanco con bata nueva. Dime, doctor, ¿qué color ves cuando me miras?"

    show michael sorprendido at left
    m "Buenas tardes, Lanna. Soy el Dr. Michael."

    show lanna euforica at right
    la "¡El mundo entero está hecho de trazos rotos, Michael! Intenté pintarlo, intenté olvidarlo con pastillas, pero siempre vuelve..."

    show lanna frustrada at right
    la "Nadie aquí entiende el arte. ¡Me quitaron mis pinceles!"

    show lanna decaida at right
    la "...Perdón. A veces ni yo sé qué estoy diciendo. Nos vemos mañana, doctor."
    hide lanna with dissolve

    # -------------------------------------------------------------------------
    # CIERRE DEL PRÓLOGO DE PRESENTACIÓN
    # -------------------------------------------------------------------------
    show michael pensativo at center with move
    m "Cinco pacientes completamente distintas... una directora implacable, un conserje que lo ha visto todo y rumores que no dejan de crecer."
    m "Mañana comenzarán las sesiones reales. Y algo me dice que este hospital esconde mucho más de lo que figura en los expedientes."

    "Fin de la introducción de personajes."
    return
