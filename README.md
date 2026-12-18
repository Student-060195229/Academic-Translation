# Academic Translation

<p align="center">
  <img src="assets/banner.png" alt="Academic Translation" width="600">
</p>

Proyek ini menyediakan dua skill untuk pengolahan teks berbahasa Arab: **Arabic Translation** untuk menerjemahkan teks Arab ke Bahasa Indonesia secara setia dan terstruktur, serta **Translation checking** untuk memeriksa dan mengaudit hasil terjemahan bahasa Arab ke bahasa target secara menyeluruh. Dalam pelaksanaannya, proyek ini memprioritaskan kesetiaan terhadap teks sumber, ketepatan makna dan struktur, konsistensi istilah syar'i, kelengkapan terjemahan, serta penggunaan bahasa target yang baku, formal, edukatif, dan layak digunakan dalam kurikulum pendidikan maupun pesantren.

> **Aman Makna | Aman Teks | Aman Struktur | Aman Istilah | Layak Kurikulum**

## Ringkasan

Academic Translation bukan alat peringkas, penafsir, pensyarah, atau editor isi kitab. Proyek ini memuat dua skill yang terpisah:

- **Arabic Translation** menerjemahkan teks Arab ke Bahasa Indonesia secara setia.
- **Translation checking** mengaudit dokumen terjemahan terhadap dokumen Arab sumber.

### Dua skill dalam proyek

| Skill | Kegunaan | Input utama |
|---|---|---|
| [Arabic Translation](SKILL.md) | Menerjemahkan teks Arab ke Bahasa Indonesia dengan menjaga makna, struktur, kelengkapan, dan istilah. | Teks Arab atau gambar teks Arab. |
| [Translation checking](CHECK.md) | Mengaudit dokumen terjemahan terhadap sumber Arab, mencakup akurasi, kelengkapan, bahasa target, konsistensi, dan kesesuaian audiens. | Dokumen sumber Arab dan dokumen terjemahan. |

Gunakan **Arabic Translation** untuk membuat terjemahan. Setelah itu, bila perlu, berikan dokumen sumber Arab beserta dokumen terjemahan kepada **Translation checking** untuk audit. Skill pemeriksaan tidak menggantikan atau mengubah skill penerjemah; keduanya dapat dipakai secara terpisah.

## Dukungan Platform

Repository ini menyediakan spesifikasi umum sekaligus paket siap digunakan untuk Claude:

- `SKILL.md` adalah sumber utama instruksi **Arabic Translation**;
- `arabic-translation/` adalah paket skill **Arabic Translation** untuk Claude dan integrator berbasis format Gemini;
- `CHECK.md` memuat instruksi **Translation checking**;
- `translation-checking/` menyediakan paket skill checker untuk Claude;
- `.claude-plugin/` mendaftarkan kedua skill untuk integrasi Claude;
- `chatgpt-plugin/` menyediakan API FastAPI, OpenAPI/GPT Actions, dan manifest plugin ChatGPT;
- `Program.py` menyediakan akses spesifikasi melalui Python;
- `Rules-SKILL.yaml` dan `Rules-CHECK.yaml` memuat aturan terstruktur untuk masing-masing skill.

## Struktur Repository

```text
Academic-Translation/
├── .claude-plugin/
│   ├── marketplace.json       # Registrasi paket pada Claude marketplace
│   └── plugin.json            # Metadata plugin Claude
├── .github/
│   └── workflows/
│       └── quality.yml        # Pemeriksaan sinkronisasi dan pengujian otomatis
├── arabic-translation/
│   ├── README.md             # Petunjuk instalasi paket Claude
│   └── SKILL.md              # Skill Arabic Translation untuk Claude
├── CHECK.md                  # Instruksi Translation checking
├── Rules-CHECK.yaml          # Aturan terstruktur Translation checking
├── Rules-SKILL.yaml          # Aturan terstruktur Arabic Translation
├── translation-checking/
│   ├── README.md             # Petunjuk instalasi paket Claude/Gemini
│   └── SKILL.md              # Paket Claude/Gemini dari CHECK.md
├── chatgpt-plugin/
│   ├── app/main.py           # API FastAPI baca-saja
│   ├── openapi.yaml          # Spesifikasi untuk GPT Actions
│   ├── ai-plugin.json.template
│   ├── Dockerfile
│   └── README.md             # Petunjuk integrasi ChatGPT
├── dist/
│   ├── Academic-Translation-ChatGPT-Plugin.zip
│   ├── arabic-translation.zip
│   └── translation-checking.zip
├── scripts/
│   ├── sync_skill.py         # Sinkronisasi sumber, Program.py, dan paket
│   ├── validate_structure.py # Validasi struktur dan arsip
│   ├── package_skills.py     # Pembuatan ZIP per skill
│   ├── package_chatgpt_plugin.py
│   └── README.md
├── tests/
│   └── test_project.py       # Pengujian kualitas proyek
├── HISTORI.md                # Sejarah latar belakang dan perkembangan proyek
├── LICENSE                   # Lisensi Academic Use License (AUL) 1.0
├── Program.py                # Pemuat spesifikasi skill
├── README.md                 # Dokumentasi proyek
├── SKILL.md                  # Sumber utama skill Arabic Translation
└── .gitignore
```

## Berkas Utama

### `SKILL.md`

Sumber utama yang memuat identitas, ruang lingkup, prinsip penerjemahan, hierarki prioritas, larangan, mode output, dan standar kualitas skill.

### `Rules-SKILL.yaml` dan `Rules-CHECK.yaml`

Metadata terstruktur masing-masing untuk Arabic Translation dan Translation checking.

### `arabic-translation/`

Paket **Arabic Translation** untuk Claude, berisi `SKILL.md` beserta petunjuk penggunaannya.

### `translation-checking/`

Paket Claude untuk skill checker. Isi `SKILL.md` di folder ini diselaraskan dengan sumber utama [`CHECK.md`](CHECK.md); aturan auditnya ada di [`Rules-CHECK.yaml`](Rules-CHECK.yaml).

### `.claude-plugin/`

Berisi manifest integrasi Claude:

- `plugin.json` mendeskripsikan proyek Academic Translation dan mendaftarkan kedua skill;
- `marketplace.json` mendaftarkan Arabic Translation dan Translation checking.

### `chatgpt-plugin/`

Menyediakan integrasi ChatGPT melalui API baca-saja:

- endpoint `/skill` mengembalikan **Arabic Translation**, `/translation-checking` mengembalikan **Translation checking**, `/rules` mengembalikan `Rules-SKILL.yaml`, dan `/translation-checking/rules` mengembalikan `Rules-CHECK.yaml`;
- `/openapi.yaml` digunakan sebagai spesifikasi GPT Actions;
- `/.well-known/ai-plugin.json` menyediakan manifest plugin ChatGPT lama;
- `Dockerfile` dan dokumentasi menyediakan alur menjalankan serta deploy API;
- arsip `dist/Academic-Translation-ChatGPT-Plugin.zip` dapat digunakan pada alur Plugin Archive.

API ini hanya menyajikan materi sumber dan tidak menerjemahkan atau memeriksa teks. Instruksi skill yang sesuai tetap harus dimasukkan ke GPT; gunakan endpoint `/skill` dan `/rules` untuk Arabic Translation serta `/translation-checking` dan `/translation-checking/rules` untuk Translation checking.

### `Program.py`

Memuat teks `SKILL.md` melalui fungsi `get_skill()` dan variabel `SKILL` untuk kompatibilitas integrasi lama.

### `scripts/sync_skill.py`

Memastikan `Program.py` sinkron dengan `SKILL.md` dan isi inti paket
`arabic-translation/SKILL.md` serta `translation-checking/SKILL.md` sinkron
dengan sumber utamanya. Skrip tidak menimpa `SKILL.md` atau `CHECK.md`.

### `tests/`

Memeriksa ketersediaan instruksi dan aturan, sinkronisasi paket, manifest,
endpoint ChatGPT, validasi struktur, dan kasus instruksi dua skill.

## Sejarah Proyek

Academic Translation bermula dari kebutuhan Pondok Pesantren Darul Ihsan
Madiun untuk menerjemahkan modul kurikulum berbahasa Arab. Pengalaman pada
versi penerjemahan pertama yang belum lengkap menjadi dasar pengembangan
pendekatan terstruktur berdasarkan prinsip **memahami sebelum
menerjemahkan**.

Riwayat latar belakang, penyusunan metode, perluasan penggunaan pada
berbagai platform AI, prinsip proyek, visi jangka panjang, dan catatan
kronologinya terdokumentasi pada [`HISTORI.md`](HISTORI.md).

## Prinsip Penerjemahan

### Hierarki prioritas

Urutan prioritas penerjemahan adalah:

1. kesetiaan terhadap teks asli;
2. ketepatan makna;
3. ketepatan struktur;
4. ketepatan istilah syar'i;
5. kelengkapan;
6. konsistensi;
7. keterbacaan; dan
8. keindahan bahasa.

### Unsur yang dijaga

Skill ini memperhatikan jumlah ismiyyah dan fi'liyyah, mubtada, khabar, fi'il, fa'il, maf'ul bih, na'at, man'ut, idhafah, jar-majrur, dhamir, nafy, istitsna', taukid, qashr, hashr, syarat, dan hubungan antarkalimat.

Negasi, pengecualian, dan penegasan harus tetap terasa dalam terjemahan. Misalnya, pola `ما ... إلا` atau `لا ... إلا` dipertahankan dalam bentuk setara seperti “tidak ... kecuali ...” jika tidak mengubah makna.

### Batasan sumber

Skill hanya menerjemahkan teks yang benar-benar tersedia pada input. Skill tidak:

- melanjutkan teks yang terpotong atau hilang;
- menebak bagian yang tidak terbaca;
- mengarang lafaz dari ingatan;
- mengambil konteks dari edisi lain;
- menambah dalil, hadis, tafsir, atau syarah;
- memperbaiki teks sumber secara diam-diam;
- mengubah istilah syar'i secara bebas; atau
- memasukkan opini penerjemah.

Untuk teks tidak terbaca pada gambar, skill menggunakan penanda `[teks tidak terbaca]`. Jika rujukan dhamir tidak dapat dipastikan, dapat digunakan `[rujukan dhamir perlu verifikasi]`.

## Mode Penggunaan

### Terjemahan

Jika pengguna hanya memberikan teks Arab, output default adalah:

```markdown
## Terjemahan

[hasil terjemahan]
```

### Pemeriksaan terjemahan

Gunakan **Translation checking** (`CHECK.md`) ketika tersedia dokumen Arab sumber dan dokumen terjemahan yang perlu diaudit. Skill ini menilai akurasi terjemahan, kualitas bahasa target, kelengkapan dokumen, konsistensi, dan kesesuaian audiens sasaran dengan aturan pada `Rules-CHECK.yaml`.

### Penjelasan

Jika pengguna meminta penjelasan, terjemahan dipisahkan dari penjelasan agar komentar tidak tercampur ke dalam teks terjemahan.

### Perbandingan versi

Untuk membandingkan beberapa versi terjemahan, gunakan **Translation checking**. Skill ini melaporkan temuan audit dan prioritas perbaikan.

## Instalasi Claude

### Claude.ai atau Claude Desktop

1. Unduh repository sebagai ZIP atau lakukan clone.
2. Jalankan `python scripts/package_skills.py`, lalu dapatkan ZIP terpisah [Arabic Translation](dist/arabic-translation.zip) dan [Translation checking](dist/translation-checking.zip); ZIP nama folder induk harus sama dengan `name:` frontmatter, yaitu `arabic-translation/SKILL.md` dan `translation-checking/SKILL.md`.
3. Buka **Customize > Skills** pada akun Claude, lalu unggah ZIP paket skill.
4. Ulangi proses unggah untuk kedua ZIP, lalu aktifkan Arabic Translation dan Translation checking sesuai kebutuhan.

Detail lengkap tersedia pada [`arabic-translation/README.md`](arabic-translation/README.md).

### Claude Code

Salin folder `arabic-translation` ke salah satu lokasi berikut:

```text
.claude/skills/arabic-translation/
~/.claude/skills/arabic-translation/
```

Pastikan `SKILL.md` berada di dalam folder `arabic-translation`.

Untuk skill pemeriksaan, salin folder `translation-checking` ke lokasi sibling:

```text
.claude/skills/translation-checking/
~/.claude/skills/translation-checking/
```

## Integrasi ChatGPT

### Instalasi Plugin Archive (Ringkas)

Untuk alur Plugin Archive yang tersedia pada akun ChatGPT:

1. Buka ChatGPT melalui browser.
2. Masuk ke **Settings → Apps / Plugins**.
3. Pilih **Upload Plugin Archive**.
4. Unggah `dist/Academic-Translation-ChatGPT-Plugin.zip`.
5. Tunggu proses validasi.
6. Jika berhasil, aktifkan plugin dan uji kemampuannya dalam percakapan.

### GPT Actions

Pasang dependensi dan jalankan API secara lokal:

```bash
python -m pip install -r chatgpt-plugin/requirements.txt
uvicorn main:app --app-dir chatgpt-plugin/app --host 127.0.0.1 --port 8000
```

Untuk manifest dan OpenAPI, setel URL HTTPS publik serta email kontak:

```bash
export PLUGIN_BASE_URL="https://translation.example.org"
export PLUGIN_CONTACT_EMAIL="maintainer@example.org"
```

Kemudian impor `https://<host-deployment>/openapi.yaml` sebagai Action pada
konfigurasi GPT. Agar GPT mendukung **kedua** skill, ikuti petunjuk di
[`chatgpt-plugin/README.md`](chatgpt-plugin/README.md#instruksi-gpt-untuk-kedua-skill).
Mengimpor OpenAPI saja hanya menyediakan empat operasi pengambilan materi;
itu tidak otomatis memasang atau mengaktifkan instruksi kedua skill.

Untuk deploy dengan Docker:

```bash
docker build -f chatgpt-plugin/Dockerfile -t academic-translation-chatgpt .
docker run --rm -p 8000:8000 \
  -e PLUGIN_BASE_URL="https://translation.example.org" \
  -e PLUGIN_CONTACT_EMAIL="maintainer@example.org" \
  academic-translation-chatgpt
```

Detail lengkap tersedia pada [`chatgpt-plugin/README.md`](chatgpt-plugin/README.md).

## Menjalankan di Lokal

Pastikan Python 3.11 atau versi Python 3 yang kompatibel sudah terpasang.

```bash
python Program.py
```

Perintah tersebut mencetak seluruh spesifikasi skill dari `SKILL.md`.

### Mengambil Skill dari Aplikasi Python

```python
from Program import get_skill

skill = get_skill()
print(skill)
```

Variabel lama `SKILL` tetap tersedia:

```python
import Program

print(Program.SKILL)
```

## Sinkronisasi dan Pengujian

Periksa sinkronisasi skill:

```bash
python scripts/sync_skill.py --check
```

Validasi struktur, manifest, YAML, endpoint, frontmatter, dan isi arsip:

```bash
python scripts/validate_structure.py
```

Buat ZIP mandiri per skill dan paket integrasi ChatGPT:

```bash
python scripts/package_skills.py
python scripts/package_chatgpt_plugin.py
```

## Kebijakan folder `dist/`

Folder `dist/` disimpan di Git agar paket rilis dapat ditelusuri. Proses build
menimpa paket bernama yang sama dan tidak menghapus arsip lama yang berbeda
nama. Sebelum rilis, pemeriksaan validasi membandingkan isi paket terhadap
sumber terbaru dan menandai paket kedaluwarsa. Rilis dapat menyimpan paket lama
sebagai artefak historis; arsip lama tidak boleh dianggap paket rilis saat ini.

Perbarui file konfigurasi bila skrip mendeteksi ketidaksesuaian:

```bash
python scripts/sync_skill.py
```

Jalankan pengujian:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions pada `.github/workflows/quality.yml` menjalankan pemeriksaan sinkronisasi dan pengujian untuk push dan pull request.

## Contoh Instruksi Integrasi

### Ringkas untuk Gemini

#### Unggah sebagai Gemini Skill

1. Di GitHub, pilih **Code > Download ZIP**, lalu ekstrak.
2. Siapkan folder skill dengan `SKILL.md` langsung di dalamnya dan hanya file referensi yang diperlukan. Jangan sertakan cache, arsip ZIP bersarang, atau kode yang tidak didukung; batasnya 100 file dan 100 MB.
3. Pastikan `SKILL.md` diawali metadata berikut (`name` huruf kecil dan tanda hubung):

   ```yaml
   ---
   name: arabic-translation
   description: Menerjemahkan teks Arab klasik ke Bahasa Indonesia secara setia.
   ---
   ```

4. Di Gemini, buka **Skills > Create > Upload**, pilih folder atau ZIP skill, tinjau isinya, lalu klik **Create**.

Ulangi proses tersebut dengan folder `translation-checking/` untuk menambahkan skill Translation checking. Paket Claude diselaraskan dengan sumber instruksi `CHECK.md`; gunakan aturan pada `Rules-CHECK.yaml`.

Gunakan instruksi berikut untuk membuat skill pemeriksaan:

```text
Buat skill bernama Translation checking untuk mengaudit dokumen terjemahan
terhadap dokumen sumber berbahasa Arab. Gunakan CHECK.md sebagai instruksi
utama dan Rules-CHECK.yaml sebagai aturan. Periksa akurasi, kelengkapan,
kualitas bahasa target, konsistensi istilah, dan kesesuaian dengan audiens.
```

```text
Buat skill bernama Arabic Translation untuk menerjemahkan teks Arab,
terutama kitab kuning dan literatur Islam klasik, ke Bahasa Indonesia akademis.
Gunakan sebagai sumber utama:
https://github.com/Student-060195229/Academic-Translation.git

Ikuti SKILL.md dan Rules-SKILL.yaml. Prioritaskan kesetiaan makna dan struktur,
kelengkapan, konsistensi istilah syar'i, serta keterbacaan formal. Jangan
menambah dalil, tafsir, hadis, syarah, atau informasi lain yang tidak terdapat
pada teks sumber.
```

### Ringkas untuk GPT atau ChatGPT

```text
Anda adalah Arabic Translation, skill penerjemahan teks Arab, kitab kuning,
dan literatur Islam klasik ke dalam Bahasa Indonesia. Untuk memeriksa
terjemahan, gunakan instruksi Translation checking dari endpoint
`/translation-checking` dan aturannya dari `/translation-checking/rules`.

Gunakan repository berikut sebagai sumber utama:
https://github.com/Student-060195229/Academic-Translation

Prioritaskan kesetiaan teks, ketepatan makna, struktur, istilah syar'i,
kelengkapan, konsistensi, keterbacaan, dan gaya bahasa. Jangan menambah atau
mengurangi teks yang tidak diberikan pengguna.
```

### Ringkas untuk Claude

Untuk integrasi Claude, gunakan paket [`arabic-translation`](arabic-translation/) untuk Arabic Translation dan folder [`translation-checking`](translation-checking/) untuk Translation checking. Sumber utama checker adalah [`CHECK.md`](CHECK.md) beserta [`Rules-CHECK.yaml`](Rules-CHECK.yaml); manifest [`.claude-plugin`](.claude-plugin/) mendaftarkan keduanya.

## Kegunaan

Repository ini dapat digunakan untuk:

- pengembangan skill AI Arabic Translation dan Translation checking;
- penyusunan bahan ajar kitab kuning;
- pemeriksaan terjemahan akademik dengan skill Translation checking;
- dukungan pengajaran dan kurikulum pesantren;
- pengembangan integrasi Python atau sistem AI custom instruction;
- pemasangan sebagai skill atau plugin Claude;
- integrasi melalui GPT Actions atau plugin ChatGPT.

## Lisensi

Proyek ini menggunakan **Academic Use License (AUL) 2.1.0**. Lisensi ini membatasi penggunaan untuk tujuan akademik, edukasi, riset, dan non-komersial.

Rincian lengkap tersedia pada berkas [`LICENSE`](LICENSE). Penggunaan komersial memerlukan izin tertulis terpisah dari pemilik hak cipta.

Versi manifest plugin saat ini adalah `2.2.0`; versi API dan lisensi dipertahankan terpisah
agar perubahan instruksi tidak salah disamakan dengan perubahan lisensi.

Arsitektur saat ini cukup modular untuk menambah skill baru. Sumber utama dan aturan
harus dipisahkan per skill, sedangkan manifest, validator, sinkronisasi, dan packaging
dapat diperluas sebagai standar bersama. Penambahan skill seperti Arabic Comprehension,
Grammar Analysis, atau Terminology Management sebaiknya memakai pola folder,
`SKILL.md`/`CHECK.md`, `Rules-*.yaml`, serta tes dan paket ZIP tersendiri.

## Catatan

Kedua skill Academic Translation dimaksudkan sebagai alat bantu penerjemahan dan pemeriksaan. Keduanya tidak menggantikan proses editorial, kajian kitab, tafsir, syarah, tarjih, fatwa, atau pertimbangan para ahli.
