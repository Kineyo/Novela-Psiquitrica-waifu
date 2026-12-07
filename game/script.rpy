# Juego corto introductorio alineado con proyecto_de_novela_visual.md
# Todos los sprites (personaje_expresion.png) y fondos (bg_escenario.png) están en game/images/

# Ajuste de fondos a 1920x1080 sin deformarse.
image bg_casa = Transform("images/bg_casa.png", xysize=(1920, 1080), fit="cover")
image bg_pasillo = Transform("images/bg_pasillo.png", xysize=(1920, 1080), fit="cover")
image bg_consultorio = Transform("images/bg_consultorio.png", xysize=(1920, 1080), fit="cover")
image bg_patio = Transform(("images/bg_patio.png" if renpy.loadable("images/bg_patio.png") else "images/bg_casa.png"), xysize=(1920, 1080), fit="cover")
image bg_planta_alta = Transform(("images/bg_planta_alta.png" if renpy.loadable("images/bg_planta_alta.png") else "images/bg_pasillo.png"), xysize=(1920, 1080), fit="cover")
image bg_habitaciones = Transform(("images/bg_habitaciones.png" if renpy.loadable("images/bg_habitaciones.png") else "images/bg_casa.png"), xysize=(1920, 1080), fit="cover")
image bg_comedor = Transform(("images/bg_comedor.png" if renpy.loadable("images/bg_comedor.png") else "images/bg_casa.png"), xysize=(1920, 1080), fit="cover")
image bg_ala_norte = Transform(("images/bg_ala_norte.png" if renpy.loadable("images/bg_ala_norte.png") else "images/bg_pasillo.png"), xysize=(1920, 1080), fit="cover", matrixcolor=TintMatrix("#aa3344"))

# Definición de expresiones por tag de personaje (con espacio para que Ren'Py
# reemplace automáticamente la expresión anterior sin amontonarlas).
image dante neutral = "images/dante_amable.png"
image dante pensativo = "images/dante_pensativo.png"
image dante sorprendido = "images/dante_sorprendido.png"
image dante amable = "images/dante_amable.png"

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
define d = Character("Dr. Dante", color="#4da6ff")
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
    $ asegurar_fecha_base()
    $ hud_visible = False

    # -------------------------------------------------------------------------
    # ESCENA 1: LA CASA DEL PROTAGONISTA
    # -------------------------------------------------------------------------
    scene bg_casa with fade
    play music "audio/bgm_casa.ogg" fadein 1.5
    show dante neutral at center with dissolve

    "6:45 AM. La luz fría del amanecer se filtra por las persianas mientras terminas de abotonar la bata blanca sobre tu abrigo carmesí."
    d "Día de inducción en el Hospital Psiquiátrico San Judas. Mañana comenzarán las consultas formales, pero todavía cuesta creer que aprobaran mi ingreso tan rápido..."

    show dante pensativo at center
    d "En toda la ciudad circulan rumores sobre este lugar: expedientes extraviados, alas clausuradas y médicos que renuncian antes de cumplir el mes."

    show dante amable at center
    d "Pero detrás de cada expediente hay una persona que nadie quiso escuchar. Mantén la mente fría, sé profesional... y descubre qué se esconde entre esos muros."

    # -------------------------------------------------------------------------
    # ESCENA 2: PASILLOS DEL HOSPITAL (PERSONAJES SECUNDARIOS)
    # -------------------------------------------------------------------------
    scene bg_pasillo with fade
    play music "audio/bgm_pasillo.ogg" fadein 1.5

    "El olor a desinfectante antiguo y humedad impregna los corredores. Las lámparas fluorescentes zumban sobre tu cabeza como un enjambre eléctrico."

    show dante neutral at left with dissolve
    show nathaly estricta at right with dissolve

    n "Llega puntual, doctor Dante. Es un alivio comprobar que aún queda algo de disciplina en su generación."
    d "Buenos días, Hermana Nathaly. Agradezco la confianza para integrarme al equipo."

    show nathaly seria at right
    n "No me agradezca todavía. Esta institución no tolera médicos blandos ni curiosidades malsanas. Aquí la fe y el orden sostienen lo que la razón no alcanza."
    n "En su escritorio aguardan cinco expedientes prioritarios. Preséntese ante sus pacientes en el consultorio sin demora; mañana iniciarán las sesiones formales."

    menu:
        "¿Cómo respondes a la Hermana Nathaly?"
        "Mostrar disposición profesional":
            show dante amable at left
            d "Entendido, Hermana. Cumpliré con el protocolo y atenderé cada caso con rigor."
            show nathaly seria at right
            n "Eso espero. La observación constante es la única defensa contra el caos."
        "Preguntar por los rumores del hospital":
            show dante pensativo at left
            d "Antes de venir escuché comentarios inquietantes sobre el ala norte... ¿Hay alguna precaución especial que deba tomar?"
            show nathaly desaprobatoria at right
            n "Los murmullos son el refugio de las mentes ociosas. Limítese a sus cinco pacientes y no husmee donde no le corresponde."

    show nathaly estricta at right
    n "Antes de que cruce esa puerta, grábese el reglamento del San Judas: un médico descuidado se convierte en paciente."
    n "Aliméntese todos los días sin falta, descanse sus horas completas al regresar a casa y mantenga la mente firme ante cualquier delirio que escuche aquí dentro."
    n "Vigilar su alimentación, su sueño y su cordura no es una sugerencia, doctor Dante. Es la única razón por la que seguirá en pie."

    $ hud_visible = True
    hide nathaly with dissolve

    "La directora se aleja con pasos medidos y secos que resuenan por todo el corredor."

    show gonzales amigable at right with dissolve
    g "¡Buenos días, doctor! ¿El nuevo psiquiatra, verdad? Soy el Sr. Gonzales, encargado del mantenimiento."

    show dante amable at left
    d "Mucho gusto, Sr. Gonzales. Soy el Dr. Dante."

    show gonzales sonriendo at right
    g "No se tome tan a pecho la frialdad de la Hermana Nathaly. Llevo más de veinte años limpiando estos pasillos y, créame, he visto cosas que ningún libro explica."

    show gonzales resignado at right
    g "Aquí el caos siempre encuentra una rendija, pero uno aprende a sonreír y seguir adelante. Si necesita una llave o un consejo, búsqueme."

    hide gonzales with dissolve

    "Justo cuando posas la mano en el picaporte de tu consultorio, una silueta encorvada se desliza pegada a la pared."

    show william extrano at right with dissolve
    w "Otra bata limpia... Dime, doctor, ¿tú también vienes a escuchar lo que susurran las grietas?"

    show dante sorprendido at left
    d "¿Disculpa? ¿Te encuentras bien? ¿Necesitas que llame a enfermería?"

    show william susurrando at right
    w "Ellos lo llaman psicosis para poder dormir tranquilos... pero yo vi lo que respira detrás de la puerta del ala norte. No cierres los ojos en tu consultorio."

    show william alterado at right
    w "¡Jajaja...! Shhh, ya vienen los pasos... ya me voy, ya me voy."

    hide william with dissolve
    show dante pensativo at left
    d "(Ese debe ser William... Ingresó por un presunto episodio de posesión, aunque su ficha oficial marca psicosis paranoide. Este lugar respira tensión por todas partes.)"

    # -------------------------------------------------------------------------
    # ESCENA 3: EL CONSULTORIO (LAS 5 PACIENTES PRINCIPALES)
    # -------------------------------------------------------------------------
    scene bg_consultorio with fade
    play music "audio/bgm_consultorio.ogg" fadein 1.5

    "Al entrar en tu consultorio encuentras cinco carpetas alineadas con precisión quirúrgica sobre el escritorio. Una a una, recibes a tus pacientes para una breve toma de contacto previa al inicio de las sesiones."

    # --- Paciente 1: Jude ---
    show dante neutral at left with dissolve
    show jude arrogante at right with dissolve

    "La primera en cruzar la puerta camina como si inspeccionara una propiedad suya. Te evalúa de pies a cabeza antes de tomar asiento."
    j "Así que tú eres el nuevo psiquiatra. Qué rostro tan joven. Dime, ¿de verdad crees tener el nivel para descifrarme?"

    show dante amable at left
    d "Buenos días, Jude. No vengo a competir ni a juzgarte; solo quiero escuchar tu versión y empezar a trabajar juntos."

    show jude despectiva at right
    j "Todos recitan el mismo guion. Me encerraron porque mi lucidez resulta incómoda para los mediocres. No malgastes mi tiempo con preguntas de manual."

    show jude molesta at right
    j "Volveremos a conversar cuando demuestres que estás a mi altura."
    hide jude with dissolve

    # --- Paciente 2: Emma ---
    show emma timida at right with dissolve

    "La segunda paciente entra casi sin hacer ruido, ocultando las manos dentro de las mangas de su suéter."
    d "Pasa, Emma. Toma asiento con calma; aquí estás en un espacio seguro."

    show emma nerviosa at right
    e "Lo... lo siento mucho, doctor. No quiero robarle su tiempo. Seguro hay personas mucho más graves esperando afuera..."

    show emma triste at right
    e "A veces siento que ni siquiera debería ocupar una silla en este lugar."

    show dante amable at left
    d "Tu historia importa exactamente igual que la de cualquiera, Emma. Nadie te va a apurar; iremos a tu ritmo."

    show emma aliviada at right
    e "...Gracias, doctor Dante. Hacía tiempo que nadie me hablaba sin prisa."
    hide emma with dissolve

    # --- Paciente 3: Ruddy ---
    show ruddy tensa at right with dissolve

    "Apenas se cierra la puerta tras Emma, Ruddy irrumpe caminando de un extremo al otro sin intención de sentarse."
    r "¡Estupendo, otro médico nuevo! ¿Cuántos llevamos este año? ¿Tres? ¿Cuatro? ¿Cuánto apuestas a que tampoco aguantas?"

    show dante neutral at left
    d "Hola, Ruddy. Si te sientes más cómoda de pie, no hay problema, aunque podemos hablar más tranquilos si te sientas."

    show ruddy impaciente at right
    r "¡No quiero sentarme! Odio esperar, odio estas paredes blancas y odio que me miren como si fuera una bomba a punto de estallar."

    show ruddy enojada at right
    r "Ahórrate los sermones, ¿entendido? Dime qué quieres sacarme y terminemos con esto."

    show dante pensativo at left
    d "Hoy solo quería presentarme y saber qué te molesta de estar aquí, Ruddy. Mañana continuamos."

    show ruddy sorprendida at right
    r "...¿Ya está? Qué tipo tan raro eres. Bueno... supongo que eso lo hace menos insoportable."
    hide ruddy with dissolve

    # --- Paciente 4: Lisbeth ---
    show lisbeth neutral at right with dissolve

    "La cuarta paciente es la más joven del pabellón. Entra en silencio absoluto y entrelaza las manos sobre el regazo."
    d "Hola, Lisbeth. Bienvenida. ¿Cómo te sientes hoy?"

    show lisbeth amable at right
    li "Estoy muy bien, doctor Dante. Su voz es distinta a la de los demás... transmite mucha paz."

    show dante amable at left
    d "Me alegra escucharlo. Si hay algo que quieras compartir hoy, tienes toda mi atención."

    show lisbeth pensativa at right
    li "..."

    show lisbeth inquietante at right
    li "Todavía no es el momento. Pero sé que nos llevaremos muy bien... siempre y cuando usted también sepa guardar secretos."
    hide lisbeth with dissolve

    # --- Paciente 5: Lanna ---
    show lanna impredecible at right with dissolve

    "La última paciente entra tarareando una melodía irregular, con manchas de pintura seca en los nudillos y las mangas."
    la "¡Vaya, vaya! Un lienzo en blanco con bata nueva. Dime, doctor, ¿de qué color se tiñe mi mente cuando me miras?"

    show dante sorprendido at left
    d "Buenas tardes, Lanna. Soy el Dr. Dante."

    show lanna euforica at right
    la "¡El mundo entero está hecho de trazos rotos, Dante! Intenté pintarlo, intenté apagarlo con pastillas, pero las líneas siempre vuelven a sangrar..."

    show lanna frustrada at right
    la "Nadie en este maldito hospital entiende el arte. ¡Me confiscaron mis pinceles!"

    show lanna decaida at right
    la "...Perdón. A veces ni yo sé qué estoy diciendo. Nos vemos mañana, doctor."
    hide lanna with dissolve

    # -------------------------------------------------------------------------
    # CIERRE DEL PRÓLOGO DE PRESENTACIÓN
    # -------------------------------------------------------------------------
    show dante pensativo at center with move
    d "Cinco pacientes completamente distintas... una directora implacable, un conserje que lo ha visto todo y susurros que no dejan de crecer."
    d "Mañana comenzarán las sesiones reales. Y algo me dice que este expediente apenas empieza a abrirse."

    stop music fadeout 2.0
    "Fin del prólogo — Expediente Carmesí."
    jump ciclo_principal
