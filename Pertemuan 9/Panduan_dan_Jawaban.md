# Praktikum Sistem Multimedia — Pertemuan 9
**Wildan Sonhajul Mukarom | 2406019 | Informatika A**

## 1. Persiapan di Windows
1. Ekstrak ZIP dengan **Extract All**, lalu buka folder **Pertemuan 9** di VS Code melalui **File → Open Folder**. Pastikan empat skrip utama, `data_praktikum.py`, `requirements.txt`, dan kedua input ada di folder yang sama.
2. Klik **Terminal → New Terminal**. Jalankan:
   ```powershell
   py --version
   py -m pip install -r requirements.txt
   ```
   Jika `py` tidak dikenali dan `python --version` berhasil, ganti `py` dengan `python` pada semua perintah. Kode memakai Pillow untuk membaca gambar grayscale.
3. Paket sudah berisi audio nada sintetis 2 detik dan screenshot GTA RP yang kamu kirim. Kamu bisa langsung menggunakannya untuk percobaan. Untuk memakai data sendiri, ganti kedua input dengan WAV PCM dan PNG bernama persis `input_audio.wav` dan `input_gambar.png`. Audio diambil maksimal 2 detik pertama. Untuk gambar, pilih ukuran minimal 8 × 8 piksel. Pakai satu pasangan input yang sama pada semua percobaan.

## 2. Jalankan dan ambil screenshot
Gunakan **Win + Shift + S** dan simpan tangkapan sebagai PNG. Maksimalkan grafik jika teks terlalu kecil. Tutup jendela grafik untuk kembali ke terminal sebelum menjalankan program berikutnya. File grafik juga tersimpan otomatis di folder `hasil`.

| Urutan | Perintah | Yang perlu terlihat pada screenshot |
|---|---|---|
| 1 | `py dct_1d.py` | **01_DCT_1D.png** — tiga grafik: audio asli, magnitudo DCT, energi kumulatif. Catat angka energi 10% awal di terminal. |
| 2 | `py dct_2d.py` | **02_DCT_2D.png** — blok 8 × 8 asli dan heatmap beserta skala warna. |
| 3 | Terminal dari langkah 2 | **03_Matriks_DCT_2D.png** — judul matriks dan semua 8 baris koefisien. Lebarkan terminal supaya baris tidak terpotong. |
| 4 | `py thresholding_idct.py` | **04_Threshold_IDCT.png** — empat panel: gambar asli dan rekonstruksi ambang 10, 30, 60. Catat tabel di terminal atau jadikan SS tambahan. |
| 5 | `py dwt_haar.py` | **05_DWT_Haar.png** — lima grafik: asli, approximation, detail, IDWT, dan IDWT setelah threshold. Catat MSE di terminal atau jadikan SS tambahan. |

## 3. Jawaban Tugas dan Latihan

### Tugas 1 — DCT 1D dan DCT 2D
1. Audio asli menunjukkan perubahan amplitudo terhadap waktu. Hasil DCT 1D menunjukkan seberapa besar kontribusi masing-masing basis kosinus. Pada audio contoh, 3.200 dari 32.000 koefisien pertama memuat **97,63% energi**.
2. Heatmap contoh paling terang di kiri atas. Koefisien DC (0,0) bernilai −940,00, jauh lebih besar secara magnitudo daripada koefisien lain. Empat sel kiri atas memuat sekitar **100,00% energi** setelah pembulatan. Blok dari pojok kiri atas gambar GTA relatif gelap dan rata, sehingga komponen DC mendominasi.
3. Perubahan piksel yang perlahan dan area yang relatif rata banyak diwakili oleh frekuensi rendah. Koefisien DC di kiri atas menggambarkan rata-rata blok setelah dikurangi 128. Tepi tajam dan tekstur halus juga dapat memberi kontribusi pada frekuensi tinggi.

### Tugas 2 — Threshold dan IDCT
Hasil uji pada gambar contoh (1.327.104 koefisien):

| Ambang | Jumlah koefisien nol | Persen nol | Energi tersisa | MSE |
|---:|---:|---:|---:|---:|
| 10 | 953.284 | 71,83% | 99,8631% | 15,867 |
| 30 | 1.242.886 | 93,65% | 99,3139% | 79,996 |
| 60 | 1.300.280 | 97,98% | 98,6876% | 153,746 |

1. Saat ambang dinaikkan, bentuk utama masih terlihat, tetapi motif rompi dan tekstur bodi mobil makin berkurang. MSE naik, artinya selisih rata-rata kuadrat piksel dari gambar asli bertambah.
2. Jumlah nol meningkat karena lebih banyak koefisien memenuhi syarat nilai absolut di bawah ambang.
3. Pada contoh ini, perubahan mulai terlihat pada detail kecil di ambang 10, lebih mudah diamati pada ambang 30, dan paling jelas pada ambang 60.
4. Setiap koefisien mewakili kontribusi suatu pola frekuensi. Koefisien yang dijadikan nol kehilangan kontribusinya saat IDCT. Banyaknya nol menunjukkan potensi penghematan jika koefisien dikodekan, sedangkan energi tersisa menunjukkan besarnya energi yang dipertahankan.

### Tugas 3 — DWT Haar dan IDWT
1. Approximation (cA) adalah komponen rata-rata pasangan sampel yang diskalakan. Detail (cD) adalah komponen selisih pasangan sampel yang diskalakan.
2. Approximation memperlihatkan bentuk umum sinyal. Detail memperlihatkan perubahan lokal antar-sampel. Pada contoh, masing-masing berisi 16.000 koefisien.
3. IDWT menghasilkan kembali 32.000 sampel. MSE sekitar 5,56 × 10⁻³³, sehingga hasilnya praktis sama dengan audio asli hingga batas pembulatan numerik.
4. Soft thresholding pada detail memakai ambang 0,016113. Magnitudo yang berada pada atau di bawah ambang menjadi nol dan magnitudo yang lebih besar dikurangi sebesar ambang. Bentuk umum masih terlihat, dengan MSE sekitar 1,06 × 10⁻⁴ terhadap audio asli.

## 4. Susun hasil tugas
Buat tiga bagian sesuai urutan tugas. Sertakan kode DCT 1D dan DCT 2D dengan SS 01–03 di bagian pertama, kode threshold-IDCT dan SS 04 di bagian kedua, lalu kode DWT Haar dan SS 05 di bagian ketiga. Sertakan `data_praktikum.py` jika kode dikumpulkan sebagai proyek. Pakai angka dari terminal dan pengamatan dari grafikmu jika mengganti input. Grafik PNG bawaan ZIP adalah hasil uji paket yang bisa dipakai sebagai acuan saat mengambil screenshot.
