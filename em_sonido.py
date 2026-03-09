import numpy as np
import sounddevice as sd
import matplotlib.pyplot as plt
import time
import random

sample_rate = 44100

def reproducir_pulso(freq, duracion=0.2, volumen=0.5):
    t = np.linspace(0, duracion, int(sample_rate * duracion), False)
    onda = np.sin(freq * t * 2 * np.pi) * volumen
    sd.play(onda, sample_rate)
    sd.wait()

plt.ion()
fig, ax = plt.subplots(subplot_kw={'polar': True})
ax.set_ylim(0, 1)
ax.set_title("Radar electromagnético simulado")

puntos = []

while True:
    # Simular una “señal electromagnética”
    frecuencia_em = random.uniform(100e6, 1000e6)
    intensidad = random.uniform(0.2, 1)
    angulo = random.uniform(0, 360)

    # Convertir a sonido
    freq_audio = (frecuencia_em / 1e6) * 10
    reproducir_pulso(freq_audio, volumen=intensidad)

    # Añadir al radar
    puntos.append((np.radians(angulo), intensidad))
    if len(puntos) > 50:
        puntos.pop(0)

    ax.clear()
    ax.set_ylim(0, 1)
    ax.set_title("Radar electromagnético simulado")
    for a, i in puntos:
        ax.scatter(a, i, s=200*i, alpha=0.7, c='cyan')

    plt.pause(0.01)
    time.sleep(0.05)