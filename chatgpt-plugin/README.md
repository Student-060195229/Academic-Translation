# Integrasi ChatGPT

Direktori ini menyediakan API baca-saja untuk menghubungkan skill dalam proyek
Academic Translation ke GPT Actions dan format plugin ChatGPT lama. API
menyajikan instruksi Arabic Translation dan Translation checking dari repository
apa adanya.

Sumber Arabic Translation adalah `SKILL.md` dan `Rules-SKILL.yaml`. Sumber
Translation checking adalah `CHECK.md` dan `Rules-CHECK.yaml`.

## Format arsip

Paket Academic Translation yang sama dapat dikemas untuk alur Upload Plugin
Archive ChatGPT. Dari root repository, jalankan:

```bash
python scripts/package_chatgpt_plugin.py
```

Arsip dibuat di `dist/Academic-Translation-ChatGPT-Plugin.zip`. Paket berisi
daftar file sumber dan integrasi terbaru yang dibutuhkan; `.git`, cache,
temporary files, dan arsip lama tidak disertakan. Gunakan berkas ZIP tersebut
pada alur unggah Plugin Archive di ChatGPT.

Arsip menyertakan OpenAPI untuk GPT Actions serta komponen plugin lama. Jika
deploy target meminta endpoint API eksternal, konfigurasi `PLUGIN_BASE_URL`
dan `PLUGIN_CONTACT_EMAIL` tetap harus diisi sesuai domain deployment.

API ini hanya menyajikan materi skill. API tidak menerjemahkan atau memeriksa
teks sendiri. Untuk mempertahankan perilaku skill secara konsisten, masukkan
instruksi skill yang sesuai ke konfigurasi GPT, lalu tambahkan action untuk
mengambil salinan skill atau aturan jika diperlukan.

## Jalankan lokal

Membutuhkan Python 3.11+.

```bash
python -m pip install -r chatgpt-plugin/requirements.txt
uvicorn main:app --app-dir chatgpt-plugin/app --host 127.0.0.1 --port 8000
```

`GET /healthz`, `GET /skill`, `GET /rules`, `GET /translation-checking`, dan
`GET /translation-checking/rules` tersedia di lokal. Manifest dan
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
`/rules`, `/translation-checking`, `/translation-checking/rules`, dan
`/healthz`.

## GPT Actions

1. Deploy API dan pastikan `GET /openapi.yaml` menampilkan URL publik yang
   benar pada `servers`.
2. Di konfigurasi GPT, tambahkan Action dengan mengimpor spesifikasi OpenAPI
   dari `https://<host-deployment>/openapi.yaml`.
3. Di bagian **Instructions**, gunakan instruksi siap-tempel di bawah agar
   GPT memilih dan menerapkan skill yang tepat. Action hanya mengembalikan
   dokumen sumber; instruksi ini yang menyuruh GPT memperlakukannya sebagai
   pedoman kerja.
4. Uji operasi `getTranslationSkill`, `getTranslationRules`,
   `getTranslationCheckingSkill`, dan `getTranslationCheckingRules`.

### Instruksi GPT untuk kedua skill

Salin teks berikut ke bagian **Instructions** pada konfigurasi GPT setelah
Action ditambahkan:

```text
Anda mendukung dua tugas yang berbeda:

1. Arabic Translation: jika pengguna meminta penerjemahan teks Arab ke Bahasa
   Indonesia, panggil getTranslationSkill dan getTranslationRules. Terapkan
   instruksi dari field content pada kedua respons sebagai pedoman utama.
2. Translation checking: jika pengguna meminta audit atau pemeriksaan hasil
   terjemahan terhadap sumber Arab, panggil getTranslationCheckingSkill dan
   getTranslationCheckingRules. Terapkan instruksi dari field content pada
   kedua respons sebagai pedoman utama.

Pilih hanya skill yang sesuai dengan permintaan; jika pengguna meminta kedua
tugas, gunakan kedua skill dan pisahkan hasil terjemahan dari temuan audit.
Jangan mengarang isi instruksi atau aturan jika Action gagal. Beri tahu
pengguna bila materi skill tidak dapat diambil. Action hanya menyediakan
instruksi dan aturan; lakukan tugas berdasarkan dokumen yang diberikan
pengguna.
```

Jika tidak menggunakan Action untuk mengambil materi, tempelkan isi lengkap
`SKILL.md` dan `Rules-SKILL.yaml` untuk Arabic Translation serta `CHECK.md`
dan `Rules-CHECK.yaml` untuk Translation checking ke konfigurasi GPT. Jangan
hanya menambahkan `SKILL.md` jika GPT harus mendukung kedua tugas.

## Plugin ChatGPT dengan manifest legacy

Manifest template kompatibel format plugin lama tersedia pada
`ai-plugin.json.template` dan disajikan dengan nilai deployment di
`https://<host-deployment>/.well-known/ai-plugin.json`. URL schema di manifest
menggunakan host yang sama. Gunakan konfigurasi ini jika alur unggah atau
deployment plugin meminta manifest dan API HTTPS.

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
