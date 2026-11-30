import matplotlib.pyplot as plt
import numpy as np
import pywt

from data_praktikum import HASIL, baca_audio

sample_rate, audio = baca_audio()
approximation, detail = pywt.dwt(audio, "haar")
rekonstruksi = pywt.idwt(approximation, detail, "haar")[:audio.size]
ambang = 0.1 * np.max(np.abs(detail))
detail_baru = pywt.threshold(detail, ambang, mode="soft") if ambang > 0 else detail
rekonstruksi_baru = pywt.idwt(approximation, detail_baru, "haar")[:audio.size]

print(f"Jumlah approximation: {approximation.size}")
print(f"Jumlah detail: {detail.size}")
print(f"Jumlah sampel rekonstruksi: {rekonstruksi.size}")
print(f"Ambang detail: {ambang:.6f}")
print(f"MSE tanpa threshold: {np.mean((audio - rekonstruksi) ** 2):.4e}")
print(f"MSE setelah threshold: {np.mean((audio - rekonstruksi_baru) ** 2):.4e}")

fig, sumbu = plt.subplots(5, 1, figsize=(10, 9), layout="constrained")
grafik = [
    ("Sinyal audio asli", audio, sample_rate),
    ("Komponen approximation (cA)", approximation, sample_rate / 2),
    ("Komponen detail (cD)", detail, sample_rate / 2),
    ("Rekonstruksi IDWT", rekonstruksi, sample_rate),
    ("Rekonstruksi setelah thresholding detail", rekonstruksi_baru, sample_rate),
]
for ax, (judul, nilai, laju) in zip(sumbu, grafik):
    ax.plot(np.arange(nilai.size) / laju, nilai)
    ax.set(title=judul, xlabel="Waktu (detik)", ylabel="Amplitudo")
    ax.grid(alpha=0.3)

fig.savefig(HASIL / "dwt_haar_audio.png", dpi=150)
plt.show()
