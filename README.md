# Sistem Pakar Troubleshooting Laptop (Dual-Method Web App)

Aplikasi web lokal berbasis **Python & Flask** untuk diagnosis kerusakan laptop menggunakan **satu basis aturan bersama** (`03_model_python/data/rules.json`) dan **dua metode inferensi** yang dapat dipilih langsung pada antarmuka:

1. **Forward Chaining** *(default)*: inferensi *data-driven* dari gejala terpilih (`G01`–`G36`) menuju kesimpulan kerusakan (`K1`–`K8`) beserta urutan aturan (`steps`).
2. **Backward Chaining**: inferensi *goal-driven* untuk menguji satu target hipotesis kerusakan (`goal`), menampilkan status `TERBUKTI` / `BELUM TERBUKTI`, fakta yang masih kurang (`missing`), serta jejak pembuktian (`trace`).

---

## Struktur Direktori & Kesesuaian Jobset UAS

```text
C:\Kelompok_Uas_KB\
├── README.md
├── requirements.txt
├── Tabel gejala dan jenis laptop.xlsx
├── jurnal sistem pakar.zip
└── 03_model_python\
    ├── app.py
    ├── evaluate.py
    ├── notebook.ipynb
    ├── requirements.txt
    ├── data\
    │   └── rules.json
    ├── dataset\
    │   └── Tabel gejala dan jenis laptop.xlsx
    ├── engine\
    │   ├── __init__.py
    │   ├── forward.py
    │   └── backward.py
    ├── model\
    │   └── rules.json
    ├── scripts\
    │   └── sync_rules_from_report.py
    ├── static\
    │   └── styles.css
    └── templates\
        └── index.html
```

### Checklist Berkas Pengumpulan ZIP (`UAS_KB_<Kelas>_<NamaKetua>.zip`)
Sesuai Tabel 5 Ketentuan UAS:
- [ ] `01_Template_Jurnal/` — template asli dari laman jurnal (`.docx`/`.doc`/`.tex`), tautan laman jurnal, dan tangkapan layar bukti peringkat SINTA/Scopus.
- [ ] `02_Artikel_Jurnal/` — artikel lengkap (`.docx` & `.pdf`) + Lampiran 1 Tabel Kontribusi Anggota + file PDF seluruh referensi (`jurnal sistem pakar.zip`, disitasi via Mendeley/Zotero).
- [x] `03_Model_Python/` — `notebook.ipynb`, `requirements.txt`, `dataset/`, `model/rules.json`, `evaluate.py`, dan kode engine.
- [ ] `05 Deployment (Jika Ada)/` — salinan kode aplikasi Flask (`app.py`, `templates/`, `static/`, `data/`, `engine/`), tautan aplikasi daring (jika dideploy), serta video demo maksimal 3 menit.

---

## Cara Menjalankan Aplikasi & Evaluasi

Pastikan berada di root workspace (`C:\Kelompok_Uas_KB`) dan gunakan `.venv` yang sudah terpasang dependensi dari `requirements.txt` (`Flask 3.1.3`, `pandas 3.1.2`, `openpyxl 3.1.5`):

```powershell
# Jalankan aplikasi web Flask
.\.venv\Scripts\python.exe 03_model_python\app.py

# Jalankan skrip evaluasi & black-box testing
.\.venv\Scripts\python.exe 03_model_python\evaluate.py

# (Opsional) Sinkronisasi ulang rules.json dari file Excel laporan
.\.venv\Scripts\python.exe 03_model_python\scripts\sync_rules_from_report.py
```

Buka browser ke `http://127.0.0.1:5000`.

---

## Catatan Metodologi, Evaluasi & Pengungkapan AI

- **Sumber Aturan & Gejala**: Seluruh kode gejala (`G01`–`G36`), jenis kerusakan (`K1`–`K8`), dan rule IF-THEN (`R1`–`R8`) dipetakan ke `03_model_python/data/rules.json` (serta tersimpan di `03_model_python/model/rules.json`).
- **Evaluasi Terukur (`evaluate.py`)**:
  - Kesesuaian rule Forward & Backward terhadap basis aturan `R1`–`R8`: **100.0%** (8/8 rule terpicu dan terbukti ketika seluruh premisnya diberikan).
  - Black-box testing (4 skenario: fakta kosong, gejala parsial Forward, gejala parsial Backward `missing`, dan multi-kerusakan): **100.0%** (4/4 lulus).
  - *Batasan*: Ini merupakan evaluasi konsistensi basis aturan & *black-box testing*, bukan akurasi pada dataset kasus lapangan berlabel terpisah.
- **Penggunaan AI Generatif (Pasal 4.3 Poin 3)**: AI generatif digunakan untuk membantu penyusunan kode antarmuka Flask, skrip evaluasi, dan tata bahasa dokumentasi; seluruh basis aturan dan hasil evaluasi berasal dari data kelompok dan eksekusi kode aktual.

---

## Lampiran 1. Tabel Kontribusi Anggota (Template Jobset)

- **Judul project:** Sistem Pakar Troubleshooting Kerusakan Laptop Menggunakan Metode Forward Chaining dan Backward Chaining Berbasis Web
- **Target jurnal dan peringkat:** *(Isi nama jurnal & peringkat SINTA/Scopus)*

| No | Nama / NIM | Urutan penulis | Tugas yang dikerjakan | Persentase kontribusi |
| --- | --- | --- | --- | --- |
| 1 | *(Ketua Kelompok / NIM)* | Penulis 1 (ketua) | Pengumpulan data, penyusunan aturan, integrasi Flask & deployment | 25% |
| 2 | *(Anggota 2 / NIM)* | Penulis 2 | Implementasi mesin inferensi & evaluasi black-box | 25% |
| 3 | *(Anggota 3 / NIM)* | Penulis 3 | Penulisan artikel jurnal & sitasi Mendeley/Zotero | 25% |
| 4 | *(Anggota 4 / NIM)* | Penulis 4 | Pengujian, pembuatan slide & video demo | 25% |
| | | **Total** | | **100%** |

> **Dosen Pengampu:** Bayu Aji Santoso., M.Kom — Program Studi S1 Sistem Informasi, Fakultas Sains dan Teknologi, Universitas Harkat Negeri (Tegal, 2026).
