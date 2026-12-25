# distribusi-obat-daerah-terpencil

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Kesehatan-10B981?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Optimasi distribusi dua eselon obat ke daerah terpencil (MILP): pemilihan depot regional, moda transportasi, validasi rantai dingin, dan rencana dispatch.

![Preview distribusi-obat-daerah-terpencil](assets/preview.png)

## Struktur Proyek

```
distribusi-obat-daerah-terpencil/
├── .gitignore
├── requirements.txt
├── data/
│   ├── puskesmas_demand.csv
│   ├── transport_modes.csv
├── src/
│   ├── cold_chain_check.py
│   ├── dispatch_plan.py
│   ├── multi_echelon_opt.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/multi_echelon_opt.py
python src/cold_chain_check.py
python src/dispatch_plan.py
```


## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
