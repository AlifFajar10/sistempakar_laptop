# Sistem Pakar Troubleshooting Laptop (Dual-Method Web App)

Aplikasi web lokal berbasis **Python & Flask** untuk diagnosis kerusakan laptop menggunakan **satu basis aturan bersama** (`03_model_python/data/rules.json`) dan **dua metode inferensi** yang dapat dipilih langsung pada antarmuka:

1. **Forward Chaining** *(default)*: inferensi *data-driven* dari gejala terpilih (`G01`–`G31`) menuju kesimpulan kerusakan (`K1`–`K8`) beserta urutan aturan (`steps`).
2. **Backward Chaining**: inferensi *goal-driven* untuk menguji satu target hipotesis kerusakan (`goal`), menampilkan status `TERBUKTI` / `BELUM TERBUKTI`, fakta yang masih kurang (`missing`), serta jejak pembuktian (`trace`).

---

## Struktur Direktori

```text
C:\Kelompok_Uas_KB\
├── README.md
├── requirements.txt
├── Tabel gejala dan jenis laptop.xlsx
├── jurnal sistem pakar.zip
└── 03_model_python\
    ├── app.py
    ├── data\
    │   └── rules.json
    ├── engine\
    │   ├── __init__.py
    │   ├── forward.py
    │   └── backward.py
    ├── scripts\
    │   └── sync_rules_from_report.py
    ├── static\
    │   └── styles.css
    └── templates\
        └── index.html
```

---

## Cara Menjalankan Aplikasi

Pastikan berada di root workspace (`C:\Kelompok_Uas_KB`) dan gunakan `.venv` yang sudah terpasang dependensi dari `requirements.txt` (`Flask 3.1.3`, `pandas 3.1.2`, `openpyxl 3.1.5`):

```powershell
# (Opsional) Sinkronisasi ulang rules.json dari file Excel laporan
.\.venv\Scripts\python.exe 03_model_python\scripts\sync_rules_from_report.py

# Jalankan server Flask
.\.venv\Scripts\python.exe 03_model_python\app.py
```

Buka browser ke `http://127.0.0.1:5000`.

---

## Catatan Metodologi & Sumber Basis Pengetahuan

- **Sumber Aturan & Gejala**: Seluruh kode gejala (`G01`–`G31`), jenis kerusakan (`K1`–`K8`), dan rule IF-THEN (`R1`–`R8`) dipetakan langsung dari `Tabel gejala dan jenis laptop.xlsx` ke `03_model_python/data/rules.json`.
- **Perbandingan Metode**:
  - **Forward Chaining** sesuai ketika pengguna memasukkan sekumpulan gejala awal dan ingin mengetahui seluruh kesimpulan kerusakan yang memenuhi premis rule.
  - **Backward Chaining** sesuai ketika pengguna/teknisi sudah memiliki dugaan awal terhadap satu jenis kerusakan (`goal`) dan ingin memverifikasi kecukupan fakta atau mengidentifikasi gejala yang belum terpenuhi.
  - Pemilihan dan perbandingan kedua metode ini merujuk pada korpus literatur sistem pakar pada arsip `jurnal sistem pakar.zip`.
- **Batasan**: Sistem ini menggunakan logika IF-THEN deterministik tanpa metode probabilistik (seperti *Certainty Factor* atau *Naive Bayes*). Tidak ada klaim angka akurasi karena belum dilakukan pengujian terhadap dataset kasus uji berlabel secara terpisah.

---

## Catatan Penulis & Kontribusi Kelompok

*(Sesuaikan nama dan NIM anggota kelompok; urutkan berdasarkan porsi kontribusi/lead, atau beri keterangan setara apabila pembagian kerja merata.)*

| Urutan | Nama / NIM | Peran & Kontribusi | Porsi |
| --- | --- | --- | --- |
| 1 | Anggota 1 (Lead / Koordinator) | Penyusunan basis aturan (`Tabel gejala dan jenis laptop.xlsx`), integrasi Flask & UI | Setara / Lead |
| 2 | Anggota 2 | Implementasi mesin inferensi Forward & Backward Chaining | Setara |
| 3 | Anggota 3 | Kajian literatur jurnal sistem pakar & dokumentasi laporan | Setara |
