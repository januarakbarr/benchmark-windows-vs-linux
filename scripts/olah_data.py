"""Mengolah data mentah benchmark menjadi rata-rata, simpangan baku, CV, dan selisih. """
import csv
import statistics
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / 'data'
UBUNTU, WINDOWS = 'Ubuntu 26.04', 'Windows 11 24H2'

# (berkas, kolom, nama metrik)
METRIK = [
    ('geekbench.csv', 'single_core', 'Geekbench - CPU Single-Core'),
    ('geekbench.csv', 'multi_core', 'Geekbench - CPU Multi-Core'),
    ('novabench.csv', 'cpu', 'Novabench - CPU'),
    ('novabench.csv', 'ram', 'Novabench - RAM'),
    ('novabench.csv', 'disk', 'Novabench - Disk'),
]


def baca(berkas):
    with open(DATA / berkas, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def ringkas(nilai):
    rata = statistics.mean(nilai)
    sb = statistics.stdev(nilai)          # simpangan baku sampel (dibagi n - 1)
    cv = sb / rata * 100
    return rata, sb, cv


hasil = []
for berkas, kolom, nama in METRIK:
    baris = baca(berkas)
    per_os = {}
    for os_ in (UBUNTU, WINDOWS):
        nilai = [float(b[kolom]) for b in baris if b['sistem_operasi'] == os_]
        per_os[os_] = ringkas(nilai)
    rata_u, rata_w = per_os[UBUNTU][0], per_os[WINDOWS][0]
    selisih = (rata_u - rata_w) / rata_w * 100
    hasil.append({
        'metrik': nama,
        'ubuntu_rata': round(rata_u, 1), 'ubuntu_sb': round(per_os[UBUNTU][1], 1),
        'ubuntu_cv_persen': round(per_os[UBUNTU][2], 1),
        'windows_rata': round(rata_w, 1), 'windows_sb': round(per_os[WINDOWS][1], 1),
        'windows_cv_persen': round(per_os[WINDOWS][2], 1),
        'selisih_persen': round(selisih, 1),
        'unggul': 'Ubuntu' if selisih > 0 else 'Windows',
    })

with open(DATA / 'olahan.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(hasil[0].keys()))
    w.writeheader()
    w.writerows(hasil)

kop = f"{'Metrik':30} {'Ubuntu':>8} {'SB':>7} {'CV%':>6} {'Windows':>8} {'SB':>7} {'CV%':>6} {'Selisih%':>9}  Unggul"
print(kop)
print('-' * len(kop))
for h in hasil:
    print(f"{h['metrik']:30} {h['ubuntu_rata']:>8} {h['ubuntu_sb']:>7} {h['ubuntu_cv_persen']:>6} "
          f"{h['windows_rata']:>8} {h['windows_sb']:>7} {h['windows_cv_persen']:>6} "
          f"{h['selisih_persen']:>+9}  {h['unggul']}")
print(f"\nDisimpan ke {DATA / 'olahan.csv'}")
