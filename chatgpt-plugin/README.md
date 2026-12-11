# Integrasi ChatGPT

Direktori ini menyediakan API baca-saja untuk menghubungkan skill Academic
Translation ke GPT Actions dan format plugin ChatGPT lama. API menyajikan
`SKILL.md` dan `Rules.yaml` langsung dari repository; berkas sumber tersebut
tidak disalin, ditulis ulang, atau diubah.

## Batasan format

ChatGPT tidak menyediakan alur resmi untuk mengunggah ZIP sebagai plugin.
Format plugin lama membutuhkan API yang di-host pada URL HTTPS publik, dengan
manifest di `/.well-known/ai-plugin.json`. GPT Actions saat ini menerima
spesifikasi OpenAPI melalui konfigurasi Actions, bukan melalui ZIP. Paket ZIP
repository ini karenanya perlu di-deploy terlebih dahulu; ZIP bukan berkas
impor ChatGPT.

API ini hanya menyajikan materi skill. API tidak menerjemahkan teks sendiri.
Untuk mempertahankan perilaku skill secara konsisten, masukkan isi `SKILL.md`
yang asli ke instruksi GPT tanpa perubahan, lalu tambahkan action untuk
mengambil salinan skill atau aturan jika diperlukan.

## Jalankan lokal

Membutuhkan Python 3.11+.

```bash
python -m pip install -r chatgpt-plugin/requirements.txt
uvicorn main:app --app-dir chatgpt-plugin/app --host 127.0.0.1 --port 8000
```

`GET /healthz`, `GET /skill`, dan `GET /rules` tersedia di lokal. Manifest dan
spesifikasi OpenAPI memerlukan konfigurasi URL HTTPS publik dan email kontak:

```bash
export PLUGIN_BASE_URL="https://translation.example.org"
export PLUGIN_CONTACT_EMAIL="maintainer@example.org"
```

Kedua nilai ini merupakan konfigurasi deployment, bukan kredensial. Jangan
mengisi URL contoh di atas sebagai alamat deployment sebenarnya.

## Deploy dengan Docker

Dari root repository:

```bash
docker build -f chatgpt-plugin/Dockerfile -t academic-translation-chatgpt .
docker run --rm -p 8000:8000 \
  -e PLUGIN_BASE_URL="https://translation.example.org" \
  -e PLUGIN_CONTACT_EMAIL="maintainer@example.org" \
  academic-translation-chatgpt
```

Pasang reverse proxy/TLS atau gunakan platform hosting yang memberikan HTTPS,
lalu arahkan `PLUGIN_BASE_URL` ke URL publik yang sama. Pastikan URL tersebut
dapat mengakses `/openapi.yaml`, `/.well-known/ai-plugin.json`, `/skill`,
`/rules`, dan `/healthz`.

## GPT Actions

1. Deploy API dan pastikan `GET /openapi.yaml` menampilkan URL publik yang
   benar pada `servers`.
2. Di konfigurasi GPT, tambahkan Action dengan mengimpor spesifikasi OpenAPI
   dari `https://<host-deployment>/openapi.yaml`.
3. Tempelkan `SKILL.md` asli ke instruksi GPT. Jangan mengandalkan API sebagai
   pengganti instruksi GPT: pemanggilan Action hanya mengembalikan konten.
4. Uji operasi `getTranslationSkill` dan `getTranslationRules`.

## Plugin ChatGPT lama

Manifest template kompatibel format plugin lama tersedia pada
`ai-plugin.json.template` dan disajikan dengan nilai deployment di
`https://<host-deployment>/.well-known/ai-plugin.json`. URL schema di manifest
menggunakan host yang sama. Daftarkan URL manifest tersebut hanya pada
lingkungan/plugin legacy yang masih menerima plugin; format ini tidak dapat
diimpor sebagai ZIP ke ChatGPT.

## Konfigurasi

| Variabel | Wajib | Keterangan |
| --- | --- | --- |
| `PLUGIN_BASE_URL` | Ya untuk manifest/OpenAPI | URL HTTPS publik root API, tanpa path tambahan |
| `PLUGIN_CONTACT_EMAIL` | Ya untuk manifest | Email kontak pemilik plugin |

API tidak memerlukan kunci OpenAI, tidak mengirim input pengguna ke layanan
eksternal, dan tidak mengubah konten skill.

## Pengujian

```bash
python -m pip install -r chatgpt-plugin/requirements-dev.txt
python -m unittest discover -s tests
```
