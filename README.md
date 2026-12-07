# Benchmark Windows vs Linux

Perbandingan kinerja **Ubuntu 26.04** dan **Windows 11 24H2** pada aspek CPU, RAM, dan disk. Kedua sistem operasi dijalankan sebagai mesin virtual di VirtualBox dengan spesifikasi dan pengaturan yang identik, lalu diukur menggunakan **Geekbench 7** dan **Novabench 6**.

Project akhir mata kuliah **Sistem Operasi (INF11106)**
Dosen pengampu: Feri Irawan, S.Kom., M.Kom.
Program Studi Teknik Informatika, Fakultas Teknik dan Teknologi Kemaritiman, Universitas Maritim Raja Ali Haji, 2026

## Tim 9

| Nama | NIM |
|---|---|
| Muhamad Syafiq (Ketua) | 2501020059 |
| Muhammad Januar Akbar | 2501020051 |
| Rizki Ardiansyah | 2501020097 |
| Pitri Adiantika | 2501020056 |
| Sindi Agustin | 2501020062 |

## Ringkasan Hasil

Rata-rata dari 3 percobaan per sistem operasi. Semua skor bersifat *semakin tinggi semakin baik*. Selisih dihitung terhadap Windows: nilai positif berarti Ubuntu lebih tinggi.

| Metrik | Ubuntu | CV Ubuntu | Windows | CV Windows | Selisih | Unggul |
|---|---:|---:|---:|---:|---:|---|
| Geekbench – CPU Single-Core | 1403 | 18,5% | 1847 | 7,9% | −24,1% | Windows |
| Geekbench – CPU Multi-Core | 4146 | 27,2% | 4444 | 4,7% | −6,7% | Windows* |
| Novabench – CPU | 464 | 2,9% | 430 | 1,3% | +8,0% | Ubuntu |
| Novabench – RAM | 293 | 1,6% | 201 | 5,2% | +45,4% | Ubuntu |
| Novabench – Disk | 110 | 19,7% | 68 | 5,9% | +61,0% | Ubuntu |

\* Selisih multi-core lebih kecil daripada variasi antarpercobaan Ubuntu (CV 27,2%), sehingga kedua sistem operasi dinilai relatif seimbang.

**Kesimpulan singkat:**

- Tidak ada sistem operasi yang unggul di semua aspek.
- Windows lebih baik pada CPU single-core. Pada multi-core, kedua sistem relatif seimbang.
- Ubuntu lebih tinggi pada RAM dan disk, tetapi skor disk Ubuntu kurang stabil.
- Geekbench dan Novabench tidak konsisten pada aspek CPU: Geekbench menunjuk Windows, sedangkan Novabench menunjuk Ubuntu.

![Rata-rata skor CPU Geekbench 7](grafik/cpu_geekbench.png)

Grafik RAM dan disk ada di folder [`grafik/`](grafik/). Pembahasan lengkap ada di laporan.

## Lingkungan Pengujian

**Perangkat host**

| Komponen | Spesifikasi |
|---|---|
| Prosesor | AMD Ryzen 7 7445HS w/ Radeon 740M Graphics (12 CPUs) ~3.2GHz |
| RAM | 16 GB |
| Penyimpanan | SSD NVMe 512 GB |

**Konfigurasi mesin virtual (identik untuk kedua sistem operasi)**

| Parameter | Nilai |
|---|---|
| Jumlah core CPU | 4 |
| Kapasitas RAM | 8192 MB |
| Disk virtual | VDI, Dynamically Allocated, 85,40 GB |
| Memori video | 128 MB |
| Akselerasi virtualisasi | VT-x/AMD-V |
| Jaringan | NAT |

Tangkapan layar pengaturan kedua VM ada di [`screenshots/konfigurasi_vm/`](screenshots/konfigurasi_vm/).

## Perangkat Lunak dan Tautan Unduhan Resmi

| Perangkat Lunak | Versi yang Dipakai | Unduhan Resmi |
|---|---|---|
| Oracle VirtualBox | 7.2.16 | https://www.virtualbox.org/wiki/Downloads |
| Ubuntu Desktop | 26.04.1 LTS (amd64) | https://ubuntu.com/download/desktop · arsip ISO: https://releases.ubuntu.com/26.04/ |
| Windows 11 | 24H2 Home, build 10.0.26100 | https://www.microsoft.com/software-download/windows11 |
| Geekbench | 7.1.0 (AVX2) | https://www.geekbench.com/download/ |
| Novabench | 6.2.2 | https://novabench.com/ |

Catatan:

- **Windows 11:** halaman unduhan Microsoft hanya menyediakan rilis terbaru (saat README ini ditulis: versi 26H2). Hasil pengujian ulang dengan versi tersebut bisa berbeda dari 24H2. Selain itu, Windows memerlukan lisensi yang sah.
- **Geekbench dan Novabench** gratis untuk penggunaan pribadi. Pastikan versi yang dipakai sama, karena skor antarversi utama (misalnya Geekbench 6 dan 7) tidak dapat dibandingkan.
- File ISO dan disk virtual (`.vdi`) **tidak** disertakan di repositori ini, karena ukurannya besar dan ISO Windows tidak boleh disebarkan ulang.

## Prosedur Pengujian

1. Jalankan hanya satu mesin virtual, lalu mulai ulang mesin virtual tersebut.
2. Tutup aplikasi lain pada host dan mesin virtual.
3. Jalankan alat uji (Geekbench atau Novabench) hingga selesai.
4. Catat skor dan simpan tangkapan layar atau tautan hasilnya.
5. Beri jeda sebelum pengujian berikutnya.
6. Ulangi langkah 1–5 hingga setiap alat uji dijalankan 3 kali.
7. Ulangi seluruh langkah pada sistem operasi lainnya.

Sebelum pengujian, kedua sistem operasi dipasang dalam keadaan bersih, diperbarui, dipasangi VirtualBox Guest Additions, lalu pembaruan otomatis dinonaktifkan.

Pada Novabench, hanya **CPU Tests, Memory Tests, dan Storage Tests** yang dijalankan. GPU Tests dan NPU Tests tidak dipilih.

**Hasil yang tidak dipakai:** riwayat Novabench di Ubuntu juga memuat hasil dengan skor total 1048, 907, dan 1050 (18 November 2026) serta 950 (2 Desember 2026). Hasil tersebut merupakan percobaan awal dengan pengaturan yang berbeda dari pengujian di Windows, sehingga tidak dipakai dalam pengolahan data. Data yang dipakai adalah tiga hasil berskor total 872, 864, dan 864. Skor total Novabench sama dengan jumlah skor CPU, RAM, dan disk.

<img src="grafik/diagram_alir_prosedur.png" alt="Diagram alir prosedur pengujian" width="420">

## Dokumentasi

| Geekbench 7 – Ubuntu 26.04 | Geekbench 7 – Windows 11 24H2 |
|---|---|
| <img src="screenshots/geekbench/ubuntu_hasil_908396.png" width="400"> | <img src="screenshots/geekbench/windows_hasil_887120.png" width="400"> |

| Novabench percobaan 3 – Ubuntu 26.04 (skor 864) | Novabench percobaan 3 – Windows 11 24H2 (skor 688) |
|---|---|
| <img src="screenshots/novabench/ubuntu_hasil_percobaan3.png" width="400"> | <img src="screenshots/novabench/windows_hasil_percobaan3.png" width="400"> |

| Pengaturan tes Novabench – Ubuntu 26.04 | Pengaturan tes Novabench – Windows 11 24H2 |
|---|---|
| <img src="screenshots/novabench/ubuntu_pengaturan_tes.png" width="400"> | <img src="screenshots/novabench/windows_pengaturan_tes.png" width="400"> |

Tangkapan layar lainnya (tampilan aplikasi, proses pengujian, dan halaman unduhan) ada di folder [`screenshots/`](screenshots/).

Catatan: frekuensi dasar 21,7 GHz yang terbaca oleh Geekbench dan Novabench di Windows adalah kesalahan pembacaan di dalam mesin virtual, bukan frekuensi prosesor yang sebenarnya.

## Struktur Repositori

```
benchmark-windows-vs-linux/
├── README.md
├── laporan/                  Laporan akhir (PDF)
├── data/
│   ├── geekbench.csv         Skor mentah Geekbench per percobaan + tautan hasil
│   ├── novabench.csv         Skor mentah Novabench (CPU, RAM, disk) + data pendukung
│   └── olahan.csv            Rata-rata, simpangan baku, CV, dan selisih (hasil skrip)
├── log/
│   └── log_pengujian.md      Catatan setiap percobaan
├── scripts/
│   └── olah_data.py          Skrip pengolahan data
├── grafik/                   Grafik hasil dan diagram alir prosedur
└── screenshots/
    ├── konfigurasi_vm/       Pengaturan kedua mesin virtual
    ├── instalasi/            Halaman unduhan resmi Geekbench dan Novabench
    ├── geekbench/            Tampilan, proses, dan hasil Geekbench
    └── novabench/            Pengaturan tes, proses, dan hasil Novabench
```

## Mengolah Ulang Data

Skrip hanya memakai pustaka bawaan Python 3, jadi tidak perlu instalasi tambahan:

```bash
python scripts/olah_data.py
```

Skrip membaca `data/geekbench.csv` dan `data/novabench.csv`, lalu menghitung:

- **Rata-rata:** x̄ = Σxᵢ / n
- **Simpangan baku sampel:** s = √( Σ(xᵢ − x̄)² / (n − 1) )
- **Koefisien variasi:** CV = s / x̄ × 100%
- **Selisih:** (x̄ Ubuntu − x̄ Windows) / x̄ Windows × 100%

Hasilnya ditampilkan di terminal dan disimpan ke `data/olahan.csv`. Angkanya sama dengan Tabel 5.3 dan 5.4 pada laporan.

## Tautan Hasil Asli

Setiap hasil pengujian diunggah ke basis data resmi masing-masing alat uji dan dapat diverifikasi:

| Alat Uji | Ubuntu 26.04 | Windows 11 24H2 |
|---|---|---|
| Geekbench 7 | [1](https://browser.geekbench.com/v7/cpu/908396) · [2](https://browser.geekbench.com/v7/cpu/908555) · [3](https://browser.geekbench.com/v7/cpu/908586) | [1](https://browser.geekbench.com/v7/cpu/887120) · [2](https://browser.geekbench.com/v7/cpu/887332) · [3](https://browser.geekbench.com/v7/cpu/887402) |
| Novabench 6 | [1](https://novabench.com/result/60d753df-2adf-4f3a-93d3-3b91ec6000ff) · [2](https://novabench.com/result/83a848f5-aa10-4b6a-b539-50ed5c8bfaae) · [3](https://novabench.com/result/aa0a64b6-f6c9-495e-a4bb-64397b4f072b) | [1](https://novabench.com/result/2e0368af-732c-442b-b9c0-fb84b3442cd6) · [2](https://novabench.com/result/ffbc78fb-6ef2-497b-9e67-288f2b9c1d65) · [3](https://novabench.com/result/ddb97979-1395-4f4f-a6b8-5293042bbbeb) |

## Keterbatasan

- Pengujian dilakukan di lingkungan virtual, sehingga hasilnya tidak mewakili kinerja pada perangkat keras fisik.
- Disk virtual bertipe *dynamically allocated* dapat memengaruhi skor dan kestabilan pengujian disk.
- RAM dan disk hanya diukur oleh satu alat uji (Novabench).
- Hanya 3 percobaan per sistem operasi, sehingga simpangan baku dan CV bersifat perkiraan kasar.
- Pengujian Ubuntu dan Windows dilaksanakan pada hari yang berbeda.
