# Pertemuan 12 - Analisis QoS dan Adaptive Bitrate (ABR) Streaming

Wildan Sonhajul Mukarom (2406019) | Informatika A | Institut Teknologi Garut.

## Cara menjalankan
1. Bentuk HLS dari video P11: `python "Pertemuan 11/generate_hls.py"`.
2. Jalankan `python "Pertemuan 12/uji_qos.py"`.
3. Uji VLC dengan `python "Pertemuan 12/uji_qos.py" --server normal` kemudian buka http://127.0.0.1:8000/master.m3u8. Ulangi dengan `--server terbatas`.

## Hasil pengujian HTTP dan model ABR
| Parameter | Normal | Terbatas |
|---|---:|---:|
| Bandwidth (kbps) | 8000 | 1200 |
| Latency HTTP (ms) | 21,56 | 122,19 |
| Bitrate media (kbps) | 2484,56 | 1071,15 |
| Throughput (kbps) | 7795,18 | 1169,84 |
| Jitter antar blok (ms) | 0,270 | 2,058 |
| Startup (s) | 1,183 | 7,769 |
| Rebuffer (s) | 0 | 0 |
| ABR | 480p → 720p | 480p → 360p |

Transfer segmen asli diukur melalui HTTP; buffer dan pemilihan ABR dimodelkan oleh Python. Jitter adalah jitter blok aplikasi, bukan jitter paket. Statistik VLC belum diukur; template statistik_vlc.csv disediakan.

## Analisis dan rekomendasi
Pada kondisi terbatas, ABR memilih 360p setelah segmen pertama untuk mencegah buffer habis. Pertahankan tiga varian, tambahkan 240p untuk koneksi lebih lambat, uji segmen 4 detik, dan gunakan margin throughput 20%.

## Bukti
Laporan PDF, kode Python, CSV hasil per segmen, ringkasan QoS, log pengujian, dan template statistik VLC tersedia pada folder ini.
