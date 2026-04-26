# Color Quantization using K-Means Clustering

Proyek ini mengimplementasikan Color Quantization menggunakan algoritma K-means clustering, sebuah teknik machine learning unsupervised yang populer. K-means clustering secara efisien mempartisi semua pixel gambar ke dalam K cluster berdasarkan nilai warnanya, menggunakan centroid dari setiap cluster sebagai warna perwakilan untuk semua pixel dalam cluster tersebut, sehingga memungkinkan pengguna untuk mengurangi jumlah warna dalam gambar sambil mempertahankan kualitas visual. Aplikasi ini menyediakan GUI yang intuitif bagi pengguna untuk membuka gambar, menentukan jumlah warna untuk color quantization, dan menyimpan gambar yang dikuantisasi.

## Screenshot Gambar

![GUI Tampilan](./screenshots/gui.png)

![Kuantisasi 3 Warna](./screenshots/quantize_3_colors.png)

![Kuantisasi 8 Warna](./screenshots/quantize_8_colors.png)

## Features

- **Representasi Gambar Optimal**: K-means clustering secara efisien mempartisi ruang warna, menghasilkan representasi gambar optimal untuk Color Quantization dengan jumlah warna yang ditentukan sambil mempertahankan kualitas visualnya.

- **Cepat dan Scalable**: Algoritma K-means clustering diimplementasikan dengan teknik vektorisasi dan optimasi, memastikan eksekusi cepat bahkan untuk gambar besar dan ruang warna berdimensi tinggi.

- **Konvergensi dan Akurasi**: Algoritma konvergen ketika centroid cluster stabil, memastikan bahwa gambar yang dikuantisasi secara akurat mewakili gambar asli dengan jumlah warna yang ditentukan.

- **Dapat Direproduksi**: Inisialisasi acak dari centroid diberi seed untuk reproducibility, memungkinkan pengguna memperoleh hasil yang konsisten di seluruh beberapa run.

- **Modular dan Extensible**: Fungsionalitas K-means clustering untuk Color Quantization dienkapsulasi dalam modul terpisah, memudahkan integrasi ke proyek lain dan perpanjangan dengan fitur atau optimasi tambahan.

- **Kode yang Terdokumentasi dengan Baik**: Implementasi algoritma K-means clustering untuk Color Quantization disertai dengan komentar dan dokumentasi terperinci, memudahkan developer untuk memahami dan memodifikasi sesuai kebutuhan.

- **Interface Pengguna yang Intuitif**: GUI berbasis Tkinter dengan dark mode theme yang nyaman dipandang.

- **Dukungan Multiple Format**: Ekspor gambar dalam format PNG, JPEG, dan BMP.

## Project Structure

Proyek mengikuti struktur spesifik untuk mengorganisir file dan direktorinya:

```
Color_Quantization/
├── src/
│   ├── main.py
│   ├── gui.py
│   ├── image_processor.py
│   └── kmeans_clustering.py
├── requirements.txt
└── README.md
```

**src/**: Direktori ini berisi semua file kode sumber proyek.

- **main.py**: Skrip utama untuk menjalankan aplikasi. Ini mengorkestra inisialisasi modul GUI dan pemrosesan gambar, memungkinkan pengguna berinteraksi dengan aplikasi.

- **gui.py**: Modul untuk antarmuka pengguna grafis. Ini menangani interaksi pengguna, seperti memuat gambar, menetapkan jumlah warna untuk kuantisasi, dan menampilkan gambar asli dan yang dikuantisasi.

- **image_processor.py**: Modul untuk memuat, memproses, dan menyimpan gambar. Ini menyediakan fungsi untuk membaca file gambar, memanipulasi data pixel, dan menyimpan gambar yang diproses. Selain itu, menangani konversi antara format gambar yang berbeda dan memastikan kompatibilitas dengan modul GUI.

- **kmeans_clustering.py**: Modul untuk implementasi algoritma K-means clustering. Ini berisi logika untuk melakukan Color Quantization menggunakan K-means clustering, di mana pixel dikelompokkan ke dalam cluster berdasarkan kesamaan warna mereka. Modul ini menawarkan fungsi untuk menginisialisasi centroid, mengassign pixel ke cluster, dan memperbarui centroid secara iteratif hingga konvergen, menghasilkan data gambar yang dikuantisasi.

## Requirements

- Python 3.8 atau lebih tinggi
- NumPy
- Pillow (Python Imaging Library)
- Tkinter (untuk GUI)

## Instalasi dan Penggunaan

### Instalasi

1. Clone atau download repository ini
   ```bash
   git clone https://github.com/username/Color_Quantization.git
   cd Color_Quantization
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Jalankan aplikasi
   ```bash
   python src/main.py
   ```

### Cara Menggunakan

1. **Muat Gambar** - Klik tombol "📂 Muat Gambar" dan pilih file gambar dari komputer Anda (format: JPG, PNG, BMP, TIFF)

2. **Tentukan Jumlah Warna** - Gunakan spinner "Jumlah Warna (k)" untuk memilih berapa warna yang diinginkan (range: 2-64 warna)

3. **Jalankan Color Quantization** - Klik tombol "▶ Kuantisasi" dan tunggu proses selesai

4. **Simpan Hasil** - Klik tombol "💾 Simpan Hasil" untuk menyimpan gambar terkuantisasi dalam format pilihan Anda

## Contoh Penggunaan

```python
from image_processor import load_image, image_to_pixels, pixels_to_image
from kmeans_clustering import kmeans, quantize_pixels

# Load gambar
image = load_image('foto.jpg')

# Konversi ke pixel array
pixels, shape = image_to_pixels(image)

# Jalankan K-Means untuk Color Quantization dengan 8 warna
labels, centroids = kmeans(pixels, k=8)

# Color Quantization - ganti setiap pixel dengan warna centroidnya
quantized_pixels = quantize_pixels(pixels, labels, centroids)

# Convert kembali ke gambar
result = pixels_to_image(quantized_pixels, shape)
```

## Algoritma K-Means untuk Color Quantization

Proses K-means clustering untuk Color Quantization bekerja sebagai berikut:

1. **Inisialisasi Centroid**: Pilih k centroid secara acak dari pixel gambar
2. **Assignment**: Assign setiap pixel ke centroid terdekat berdasarkan jarak Euclidean
3. **Update Centroid**: Hitung ulang centroid sebagai mean dari semua pixel yang di-assign
4. **Konvergensi**: Ulangi langkah 2-3 hingga centroid stabil atau mencapai iterasi maksimal
5. **Kuantisasi**: Ganti setiap pixel dengan warna centroid clusternya

Parameter dapat dikonfigurasi di `kmeans_clustering.py`:
```python
kmeans(pixels, k, max_iterations=100, tolerance=1e-4)
```

- `max_iterations`: Maksimal iterasi (default: 100)
- `tolerance`: Threshold konvergensi (default: 1e-4)
