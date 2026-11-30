import matplotlib.pyplot as plt
import numpy as np
from scipy.fft import dct

from data_praktikum import HASIL, baca_audio

sample_rate, audio = baca_audio()
koefisien = dct(audio, type=2, norm="ortho")
energi = np.cumsum(koefisien ** 2)
kumulatif = np.zeros_like(energi)
if energi[-1] > 0:
    kumulatif = 100 * energi / energi[-1]
awal = max(1, audio.size // 10)
print(f"Jumlah koefisien: {koefisien.size}")
print(f"Energi {awal} koefisien awal (~10%): {kumulatif[awal - 1]:.2f}%")
if energi[-1] == 0:
    print("Sinyal senyap: kompaksi energi tidak dapat dinilai.")

fig, sumbu = plt.subplots(3, 1, figsize=(10, 7), layout="constrained")
sumbu[0].plot(np.arange(audio.size) / sample_rate, audio)
sumbu[0].set(title="Sinyal audio asli", xlabel="Waktu (detik)", ylabel="Amplitudo")
sumbu[1].plot(np.abs(koefisien))
sumbu[1].set(title="Koefisien DCT 1D", xlabel="Indeks koefisien", ylabel="Magnitudo")
sumbu[2].plot(kumulatif)
sumbu[2].axvline(awal - 1, ls="--", color="tab:orange", label="Batas 10% awal")
sumbu[2].legend()
sumbu[2].set(title="Kompaksi energi DCT", xlabel="Indeks koefisien", ylabel="Energi kumulatif (%)")
for ax in sumbu:
    ax.grid(alpha=0.3)

fig.savefig(HASIL / "dct_1d_audio.png", dpi=150)
plt.show()
