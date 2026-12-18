# Kebijakan Keamanan

## Cakupan Keamanan
Repositori **Academic Translation** terutama berisi file instruksi Markdown, aturan YAML, skrip validasi Python, dan API *read-only* FastAPI (`chatgpt-plugin/`) yang menyajikan instruksi dan aturan (tidak mengeksekusi dokumen pengguna atau menyimpan data pribadi).

Aspek keamanan yang termasuk dalam cakupan:
- Kerentanan pada kode `chatgpt-plugin/app/main.py` atau skrip Python (`scripts/`).
- Eksposur kredensial, token, atau konfigurasi sensitif (`PLUGIN_BASE_URL`, `PLUGIN_CONTACT_EMAIL`, `.env`).
- Masalah keamanan pada dependensi (`requirements.txt` / `requirements-dev.txt`).
- Risiko *prompt injection* berat atau instruksi yang berpotensi menyesatkan secara sistematis pada file skill.

## Melaporkan Kerentanan
**Mohon jangan melaporkan kerentanan keamanan melalui GitHub Issue publik.**

1. Gunakan fitur **Private Vulnerability Reporting** (tab **Security → Advisories → Report a vulnerability**) di repositori ini:
   https://github.com/Student-060195229/Academic-Translation/security
2. Sertakan informasi berikut agar laporan mudah ditinjau:
   - Deskripsi singkat kerentanan dan lokasinya (file/endpoint/baris).
   - Langkah reproduksi atau contoh dampak.
   - Saran perbaikan (jika ada).

## Praktik Keamanan untuk Pengguna & Deployer
- **Jangan** menyimpan API key, password, atau email pribadi ke dalam repositori publik.
- Saat menjalankan `chatgpt-plugin/`, selalu gunakan HTTPS publik untuk `PLUGIN_BASE_URL` dan konfigurasikan variabel lingkungan melalui *secret manager* platform hosting.
- Selalu periksa konten dokumen sebelum mengunggah file internal atau sensitif ke platform AI pihak ketiga.
