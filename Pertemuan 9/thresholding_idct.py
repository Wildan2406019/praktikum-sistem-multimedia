import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from scipy.fft import dctn, idctn

from data_praktikum import HASIL, baca_gambar

gambar = baca_gambar()
koefisien = dctn(gambar, type=2, norm="ortho")
energi_awal = np.sum(koefisien ** 2)
fig, sumbu = plt.subplots(2, 2, figsize=(10, 8), layout="constrained")
sumbu.flat[0].imshow(gambar, cmap="gray", vmin=0, vmax=255)
sumbu.flat[0].set_title("Gambar asli (grayscale)")

print("Ambang | Jumlah nol / total | Persen nol | Energi tersisa (%) | MSE")
for ambang, ax in zip((10, 30, 60), sumbu.flat[1:]):
    tersisa = koefisien.copy()
    tersisa[np.abs(tersisa) < ambang] = 0
    rekonstruksi = idctn(tersisa, type=2, norm="ortho")
    hasil = np.clip(np.rint(rekonstruksi), 0, 255).astype(np.uint8)
    nol = np.count_nonzero(tersisa == 0)
    persen_nol = 100 * nol / tersisa.size
    energi = 100 * np.sum(tersisa ** 2) / energi_awal if energi_awal else 0
    mse = np.mean((gambar - hasil) ** 2)
    print(f"{ambang:6} | {nol:7}/{tersisa.size:<7} | {persen_nol:9.2f}% | {energi:17.4f} | {mse:.3f}")
    ax.imshow(hasil, cmap="gray", vmin=0, vmax=255)
    ax.set_title(f"Ambang {ambang} | nol {persen_nol:.2f}% | MSE {mse:.2f}")
    Image.fromarray(hasil).save(HASIL / f"rekonstruksi_threshold_{ambang}.png")

for ax in sumbu.flat:
    ax.axis("off")
fig.savefig(HASIL / "perbandingan_threshold.png", dpi=150)
plt.show()
