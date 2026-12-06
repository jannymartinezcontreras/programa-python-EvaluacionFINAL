
# FASE 5 - EVALUACION FINAL POA
# PROBLEMA 4: VIDEOTECA DIGITAL
# UNAD

# Matriz de peliculas en español
# [Titulo, Anio, Calificacion, Genero]

videoteca = [
    ["El origen", 2010, 8.8, "Ciencia ficcion"],
    ["Duna", 2021, 8.0, "Ciencia ficcion"],
    ["Soul: Una aventura con alma", 2020, 8.0, "Animacion"],
    ["Spider-Man: Sin camino a casa", 2021, 8.2, "Accion"],
    ["Guason", 2019, 8.4, "Drama"],
    ["Batman", 2022, 7.8, "Accion"],
    ["Oppenheimer", 2023, 8.5, "Drama"]
]

calificacion_minima = 8.0
anio_limite = 2020


def contar_titulos(matriz, calificacion_minima, anio_limite):

    contador = 0

    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


print("===================================")
print("       SISTEMA DE VIDEOTECA")
print("===================================")

total = contar_titulos(
    videoteca,
    calificacion_minima,
    anio_limite
)

print("Calificacion minima:", calificacion_minima)
print("Anio limite:", anio_limite)

print("-----------------------------------")
print("Total de peliculas que cumplen:")
print(total)

print("===================================")
print("       FIN DEL PROGRAMA")
print("===================================")
