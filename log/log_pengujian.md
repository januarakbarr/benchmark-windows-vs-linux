# Log Pengujian

Catatan setiap percobaan benchmark. Kolom **Jam** dan **Catatan kondisi** diisi oleh anggota yang menjalankan pengujian.

Ketentuan yang berlaku pada setiap percobaan (lihat Subbab 4.5 laporan):

- Hanya satu mesin virtual yang berjalan, dan mesin virtual dimulai ulang sebelum pengujian.
- Aplikasi lain pada host dan mesin virtual ditutup.
- Kondisi daya host sama pada setiap pengujian.
- Ada jeda antarpercobaan untuk mengurangi pengaruh suhu dan *cache*.

## Geekbench 7.1.0

| No | Tanggal | Jam | Sistem Operasi | Percobaan | Single-Core | Multi-Core | Tautan Hasil | Catatan kondisi |
|---|---|---|---|---|---|---|---|---|
| 1 | 15-11-2026 | | Windows 11 24H2 (build 10.0.26100) | 1 | 1680 | 4669 | [887120](https://browser.geekbench.com/v7/cpu/887120) | |
| 2 | 15-11-2026 | | Windows 11 24H2 (build 10.0.26100) | 2 | 1948 | 4262 | [887332](https://browser.geekbench.com/v7/cpu/887332) | |
| 3 | 15-11-2026 | | Windows 11 24H2 (build 10.0.26100) | 3 | 1914 | 4401 | [887402](https://browser.geekbench.com/v7/cpu/887402) | |
| 4 | 18-11-2026 | | Ubuntu 26.04.1 LTS | 1 | 1185 | 2849 | [908396](https://browser.geekbench.com/v7/cpu/908396) | Skor multi-core jauh di bawah dua percobaan lainnya |
| 5 | 18-11-2026 | | Ubuntu 26.04.1 LTS | 2 | 1333 | 4892 | [908555](https://browser.geekbench.com/v7/cpu/908555) | |
| 6 | 18-11-2026 | | Ubuntu 26.04.1 LTS | 3 | 1691 | 4696 | [908586](https://browser.geekbench.com/v7/cpu/908586) | |

## Novabench 6.2.2

| No | Tanggal | Jam | Sistem Operasi | Percobaan | CPU | RAM | Disk | Tautan Hasil | Catatan kondisi |
|---|---|---|---|---|---|---|---|---|---|
| 7 | 23-11-2026 | | Windows 11 24H2 (build 10.0.26100) | 1 | 436 | 213 | 72 | [2e0368af](https://novabench.com/result/2e0368af-732c-442b-b9c0-fb84b3442cd6) | |
| 8 | 23-11-2026 | | Windows 11 24H2 (build 10.0.26100) | 2 | 427 | 198 | 64 | [ffbc78fb](https://novabench.com/result/ffbc78fb-6ef2-497b-9e67-288f2b9c1d65) | |
| 9 | 23-11-2026 | | Windows 11 24H2 (build 10.0.26100) | 3 | 426 | 193 | 69 | [ddb97979](https://novabench.com/result/ddb97979-1395-4f4f-a6b8-5293042bbbeb) | |
| 10 | 02-12-2026 | | Ubuntu 26.04.1 LTS | 1 | 449 | 289 | 134 | [60d753df](https://novabench.com/result/60d753df-2adf-4f3a-93d3-3b91ec6000ff) | |
| 11 | 02-12-2026 | | Ubuntu 26.04.1 LTS | 2 | 474 | 298 | 92 | [83a848f5](https://novabench.com/result/83a848f5-aa10-4b6a-b539-50ed5c8bfaae) | |
| 12 | 02-12-2026 | | Ubuntu 26.04.1 LTS | 3 | 469 | 291 | 104 | [aa0a64b6](https://novabench.com/result/aa0a64b6-f6c9-495e-a4bb-64397b4f072b) | |

## Hasil yang tidak dipakai

| Tanggal | Sistem Operasi | Alat Uji | Skor Total | Alasan |
|---|---|---|---|---|
| 18-11-2026 | Ubuntu 26.04.1 LTS | Novabench | 1048 | Percobaan awal dengan pengaturan berbeda dari Windows |
| 18-11-2026 | Ubuntu 26.04.1 LTS | Novabench | 907 | Percobaan awal dengan pengaturan berbeda dari Windows |
| 18-11-2026 | Ubuntu 26.04.1 LTS | Novabench | 1050 | Percobaan awal dengan pengaturan berbeda dari Windows |
| 02-12-2026 | Ubuntu 26.04.1 LTS | Novabench | 950 | Percobaan awal dengan pengaturan berbeda dari Windows |

Skor total Novabench = CPU + RAM + disk. Tiga hasil Ubuntu yang dipakai berskor total 872, 864, dan 864, sedangkan tiga hasil Windows berskor total 721, 689, dan 688.

## Catatan umum

- Pengujian Ubuntu dan Windows dilaksanakan pada hari yang berbeda, sehingga kondisi host dapat berbeda (lihat keterbatasan pada Subbab 5.8).
- Novabench membaca kapasitas memori sekitar 7 GB pada Ubuntu dan 8 GB pada Windows, meskipun keduanya diatur 8192 MB.
- Tangkapan layar setiap percobaan disimpan di folder `screenshots/geekbench/` dan `screenshots/novabench/`.
