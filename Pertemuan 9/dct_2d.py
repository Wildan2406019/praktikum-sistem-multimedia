import matplotlib.pyplot as plt
import numpy as np
from scipy.fft import dctn

from data_praktikum import HASIL, baca_gambar

gambar = baca_gambar()
blok = gambar[:8, :8]
koefisien = dctn(blok - 128, type=2, norm="ortho")

print("Blok asli 8 × 8:")
print(blok.astype(int))
print("Matriks koefisien DCT 2D:")
print(np.array2string(koefisien, precision=2, suppress_small=True, max_line_width=110))
energi = np.sum(koefisien ** 2)
if energi > 0:
    energi_awal = 100 * np.sum(koefisien[:2, :2] ** 2) / energi
    print(f"Energi empat koefisien kiri atas: {energi_awal:.2f}%")

fig, (asli, heatmap) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
asli.imshow(blok, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
asli.set_title("Blok gambar asli 8 × 8")
peta = heatmap.imshow(np.log1p(np.abs(koefisien)), cmap="viridis", interpolation="nearest")
heatmap.set(title="Heatmap koefisien DCT 2D", xlabel="Frekuensi horizontal", ylabel="Frekuensi vertikal")
fig.colorbar(peta, ax=heatmap, label="Log magnitudo")
fig.savefig(HASIL / "dct_2d_gambar.png", dpi=150)
plt.show()
