# distribusi-obat-daerah-terpencil

Optimasi distribusi dua eselon obat ke daerah terpencil (MILP): pemilihan depot regional, moda transportasi, validasi rantai dingin, dan rencana dispatch.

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
