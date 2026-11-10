# cyb03_fim (File Integrity Monitoring System)

Proyek ini merupakan implementasi sistem File Integrity Monitoring (FIM) untuk mendeteksi perubahan tidak sah pada file sistem menggunakan modul baseline HMAC.

##  Struktur Repository
- `src/` : Source code utama aplikasi.
- `config/` : Template konfigurasi (contoh: `app.example.yaml`, `policy.example.yaml`).
- `data/` : Direktori untuk penyimpanan data baseline atau log.
- `fim/` : Modul utama File Integrity Monitoring.
- `tests/` : Skrip pengujian validasi integritas.

##  Konfigurasi
File konfigurasi aktual (`.env` atau file dengan kredensial) **tidak** disimpan di repository. Gunakan file `config/app.example.yaml` sebagai referensi template konfigurasi yang aman.

##  Keamanan
Repository ini telah dikonfigurasi dengan `.gitignore` untuk mencegah commit file sensitif seperti:
- `.env`, `*.key`, `*.pem`
- Folder `secrets/`
- Artefak build dan log operasional

##  Tim cyb03
Proyek ini dikembangkan sebagai bagian dari praktikum Rekayasa Sistem: Version Control & Collaborative Engineering.

## Environment Setup (Modul 6)

1. Clone repositori:
   git clone https://github.com/faisalajax/cyb03_fim.git
   cd cyb03_fim

2. Install dependency yang sudah dikunci:
   pip install -r requirements.txt

3. Buat file konfigurasi lokal dari template:
   cp config/app.example.yaml config/app.yaml
