# Pertemuan 11 - Simulasi Streaming Multimedia dengan HLS

Wildan Sonhajul Mukarom (2406019) — Informatika A, Institut Teknologi Garut.

## Unduh hasil

Unduh [HLS_Pertemuan_11_Lengkap.zip](HLS_Pertemuan_11_Lengkap.zip), lalu ekstrak seluruh isinya ke satu folder sebelum menjalankan server. Arsip memuat seluruh 19 file segmen .ts, 5 playlist .m3u8, input, skrip, serta log pengujian dalam struktur folder di bawah. File utama juga tersedia langsung di repository.

Laporan PDF dan ringkasan hasil uji HTTP tersedia di folder ini.

## Struktur
- `input.mp4`: video sumber 30 detik, 1280 × 720, H.264/AAC dari https://lorem.space/sample-video/sample-30s-720p.mp4.
- `output/`: hasil segmentasi awal, empat segmen 8,33 + 8,33 + 8,33 + 5 detik.
- `hls_360p/`, `hls_480p/`, `hls_720p/`: tiga varian dengan lima segmen masing-masing berdurasi 6 detik.
- `master.m3u8`: master playlist tiga varian.
- `generate_hls.py`: skrip pembentukan playlist dan segmen.
- `test_hls.py`: uji HTTP dan decode semua playlist.
- `evidence/`: log pembentukan serta pengujian ulang.

## Cara menjalankan

Buka terminal pada folder Pertemuan 11. Pastikan FFmpeg, Python dan VLC terpasang.
Jika ingin membentuk ulang hasil, jalankan `python generate_hls.py` (hasil lama pada empat folder akan diganti).
Jalankan server:

```sh
python -m http.server 8000
```

VLC > Media > Open Network Stream, buka salah satu URL:
- http://localhost:8000/output/output.m3u8
- http://localhost:8000/master.m3u8
- http://localhost:8000/hls_360p/playlist.m3u8
- http://localhost:8000/hls_480p/playlist.m3u8
- http://localhost:8000/hls_720p/playlist.m3u8

ABR mengikuti target jobsheet (360p/800 kbps + 96 kbps, 480p/1400 kbps + 128 kbps, 720p/2500 kbps + 128 kbps). Pada pengujian ulang ditambahkan keyframe 6 detik yang sejajar untuk tiga varian. Nilai BANDWIDTH pada master playlist merupakan estimasi dari jobsheet.

Tutup server manual sebelum menjalankan `python test_hls.py`, karena skrip uji menjalankan server sendiri di port 8000. Pengujian ini memverifikasi akses HTTP dan decode FFmpeg; tidak mengukur perpindahan kualitas otomatis VLC.

