import numpy as np
import matplotlib.pyplot as plt

ARCHIVO_ENTRADA = "equiposChampions.csv"
ARCHIVO_SALIDA = "tabla_posiciones.csv"
IMAGEN_SALIDA = "grafica_puntos.png"

nombres = np.genfromtxt(
    ARCHIVO_ENTRADA, delimiter=",", skip_header=1, usecols=0, dtype=str, encoding="utf-8"
)
datos = np.genfromtxt(
    ARCHIVO_ENTRADA, delimiter=",", skip_header=1, usecols=range(2, 7), dtype=int, encoding="utf-8"
)
ganados, empatados, perdidos = datos[:, 0], datos[:, 1], datos[:, 2]
goles_favor, goles_contra = datos[:, 3], datos[:, 4]

puntos = ganados * 3 + empatados * 1 + perdidos * 0

diferencia = goles_favor - goles_contra

orden = np.lexsort((-diferencia, -puntos))
nombres, puntos, diferencia = nombres[orden], puntos[orden], diferencia[orden]

with open(ARCHIVO_SALIDA, "w", encoding="utf-8") as f:
    f.write("equipo,puntos,diferencia_goles\n")
    for equipo, pts, dg in zip(nombres, puntos, diferencia):
        f.write(f"{equipo},{pts},{dg}\n")
print(f"Archivo guardado: {ARCHIVO_SALIDA}")

fig, ax = plt.subplots(figsize=(10, 7))
posiciones = np.arange(len(nombres))
barras = ax.barh(posiciones, puntos, color="#2a6fb0", height=0.7)
ax.set_yticks(posiciones)
ax.set_yticklabels(nombres)
ax.invert_yaxis()  # el líder arriba
ax.bar_label(barras, padding=3, fontsize=9)
ax.set_title("Puntos obtenidos por equipo - Champions League", fontsize=14, pad=12)
ax.set_xlabel("Puntos")
ax.set_ylabel("Equipo")
ax.set_xlim(0, puntos.max() + 2)
ax.spines[["top", "right"]].set_visible(False)
ax.xaxis.grid(True, alpha=0.25)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig(IMAGEN_SALIDA, dpi=150)
print(f"Gráfica guardada: {IMAGEN_SALIDA}")