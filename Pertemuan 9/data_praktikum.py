from pathlib import Path

import numpy as np
from PIL import Image
from scipy.io import wavfile

FOLDER = Path(__file__).resolve().parent
HASIL = FOLDER / "hasil"
HASIL.mkdir(exist_ok=True)


def baca_audio():
    sample_rate, data = wavfile.read(FOLDER / "input_audio.wav")
    audio = data[:2 * sample_rate].astype(float)
    if data.dtype == np.uint8:
        audio -= 128
    if audio.ndim == 2:
        audio = audio.mean(axis=1)
    if audio.size == 0:
        raise ValueError("File WAV kosong.")
    puncak = np.max(np.abs(audio))
    if puncak > 0:
        audio /= puncak
    print(f"Sample rate: {sample_rate} Hz | Jumlah sampel: {audio.size}")
    return sample_rate, audio


def baca_gambar():
    with Image.open(FOLDER / "input_gambar.png") as file:
        gambar = np.asarray(file.convert("L"), dtype=float)
    if min(gambar.shape) < 8:
        raise ValueError("Gambar harus berukuran minimal 8 × 8 piksel.")
    print(f"Dimensi gambar: {gambar.shape}")
    return gambar
