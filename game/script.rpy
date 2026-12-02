# Coloca el código de tu juego en este archivo.

# Ajusta el fondo para que cubra toda la pantalla (1920x1080) sin deformarse.
image bg store = Transform("images/bg store.jpg", xysize=(1920, 1080), fit="cover")

# Declara los personajes usados en el juego.
define d = Character("Dante", color="#ff4d4d")
define v = Character("Vergil", color="#4da6ff")


# El juego comienza aquí.
label start:

    scene bg store with fade

    show dante sexy at center with dissolve

    d "Hola, soy Dante."
    d "Con mi prescencia, Los demonios podrían llorar 6."
    d "Vine a la tienda por una pizza congelada y un refresco"
    d "Pero, hice a los demonios llorar..."

    show dante sexy at left with move
    show vergil pinguino at right with dissolve

    v "Dante, que estas haciendo en aqui?"
    d "Vergil, Por que eres un pingüino?"
    v "No cuestiones mi estilo, necesito hacer llorar a los demonios y una bebida energética."
    d "Ya veo, pues solo queda una en el refrigerador."

    menu:
        "Qué debería hacer Dante?"

        "Darle la bebida energetica a Vergil":
            jump dar_bebida

        "Hacer llorar a los demonio y tomarsela el mismo":
            jump tomar_bebida


label dar_bebida:

    d "Ten, hermano, se ve que la necesitas más que yo."
    v "Hmmm, un gesto inesperado, pero aceptable, ahora tengo suficiente motivación."
    d "Genial, entonces tú pagas la pizza?"
    v "No."

    "Final 1: Hermanos en la tienda."
    return


label tomar_bebida:

    d "Demasiado lento Vergil! Esta es mia."
    v "Insolente, me las pagarás justo después de que pase por la caja."
    d "Atrápame si puedes"

    "Final 2: Pelea por la última bebida."
    return
