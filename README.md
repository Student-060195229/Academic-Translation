# Academic Translation

Skill AI untuk penerjemahan akademis dari bahasa Arab ke Bahasa Indonesia, khususnya teks kitab kuning dan literatur Islam klasik.

Proyek ini memprioritaskan:

- kesetiaan terhadap teks sumber;
- ketepatan makna dan struktur;
- konsistensi istilah syar'i;
- kelengkapan terjemahan; dan
- Bahasa Indonesia yang formal, edukatif, dan layak digunakan dalam kurikulum pesantren.

> **Aman Makna | Aman Teks | Aman Struktur | Aman Istilah | Layak Kurikulum**

## Ringkasan

Academic Translation bukan alat peringkas, penafsir, pensyarah, atau editor isi kitab. Skill ini berfungsi untuk memindahkan teks Arab yang diberikan pengguna ke Bahasa Indonesia tanpa menambah, mengurangi, menggeser, atau melampaui teks sumber.

Fitur utamanya meliputi:

- penerjemahan Arab–Indonesia dengan pendekatan **Literal–Kontekstual**;
- pemeliharaan urutan kalimat dan hubungan gramatikal;
- penjagaan negasi, pengecualian, penegasan, subjek, objek, dan rujukan dhamir;
- konsistensi istilah teknis Islam;
- penanganan ayat dan hadis tanpa menambah dalil, takhrij, status hadis, atau tafsir;
- dukungan input teks dan gambar;
- mode validasi terjemahan, penjelasan, dan perbandingan.

## Dukungan Platform

Repository ini menyediakan spesifikasi umum sekaligus paket siap digunakan untuk Claude:

- `SKILL.md` adalah sumber utama instruksi untuk integrasi umum;
- `claude-skill/` adalah paket skill yang dapat diunggah ke Claude atau dipasang di Claude Code;
- `.claude-plugin/` memuat manifest plugin dan marketplace untuk integrasi Claude;
- `chatgpt-plugin/` menyediakan API FastAPI, OpenAPI/GPT Actions, dan manifest plugin ChatGPT;
- `Program.py` menyediakan akses spesifikasi melalui Python;
- `Rules.yaml` memuat metadata dan aturan terstruktur.

## Struktur Repository

```text
Academic-Translation/
├── .claude-plugin/
│   ├── marketplace.json       # Registrasi paket pada Claude marketplace
│   └── plugin.json            # Metadata plugin Claude
├── .github/
│   └── workflows/
│       └── quality.yml        # Pemeriksaan sinkronisasi dan pengujian otomatis
├── claude-skill/
│   ├── README.md             # Petunjuk instalasi paket Claude
│   └── SKILL.md              # Instruksi skill khusus Claude
├── chatgpt-plugin/
│   ├── app/main.py           # API FastAPI baca-saja
│   ├── openapi.yaml          # Spesifikasi untuk GPT Actions
│   ├── ai-plugin.json.template
│   ├── Dockerfile
│   └── README.md             # Petunjuk integrasi ChatGPT
├── dist/
│   └── Academic-Translation-ChatGPT-Plugin.zip
├── scripts/
│   ├── sync_skill.py         # Sinkronisasi pemeriksaan Program.py
│   └── README.md
├── tests/
│   └── test_project.py       # Pengujian kualitas proyek
├── HISTORI.md                # Sejarah latar belakang dan perkembangan proyek
├── LICENSE                   # Lisensi Academic Use License (AUL) 1.0
├── Program.py                # Pemuat spesifikasi skill
├── README.md                 # Dokumentasi proyek
├── Rules.yaml                # Metadata dan aturan terstruktur
├── SKILL.md                  # Sumber utama instruksi skill
└── .gitignore
```

## Berkas Utama

### `SKILL.md`

Sumber utama yang memuat identitas, ruang lingkup, prinsip penerjemahan, hierarki prioritas, larangan, mode output, dan standar kualitas skill.

### `Rules.yaml`

Metadata terstruktur yang mendokumentasikan nama skill, domain, metode, kebijakan sumber, aturan tata bahasa, istilah syar'i, pola input gambar, mode kerja, dan pemeriksaan kualitas.

### `claude-skill/`

Paket skill Claude yang berisi `SKILL.md` beserta petunjuk penggunaannya. Paket ini dapat diunggah sebagai ZIP atau dipasang secara lokal pada Claude Code.

### `.claude-plugin/`

Berisi manifest integrasi Claude:

- `plugin.json` mendeskripsikan nama, versi, pemilik, lisensi, dan lokasi skill plugin;
- `marketplace.json` mendaftarkan plugin dengan nama `academic-translation` sebagai satu skill yang menyediakan terjemahan, validasi, penjelasan, dan perbandingan.

### `chatgpt-plugin/`

Menyediakan integrasi ChatGPT melalui API baca-saja:

- endpoint `/skill` dan `/rules` mengembalikan isi `SKILL.md` dan `Rules.yaml` secara utuh;
- `/openapi.yaml` digunakan sebagai spesifikasi GPT Actions;
- `/.well-known/ai-plugin.json` menyediakan manifest plugin ChatGPT lama;
- `Dockerfile` dan dokumentasi menyediakan alur menjalankan serta deploy API;
- arsip `dist/Academic-Translation-ChatGPT-Plugin.zip` dapat digunakan pada alur Plugin Archive.

API ini hanya menyajikan materi sumber dan tidak melakukan penerjemahan. Instruksi `SKILL.md` tetap harus dimasukkan ke GPT untuk mempertahankan perilaku skill.

### `Program.py`

Memuat teks `SKILL.md` melalui fungsi `get_skill()` dan variabel `SKILL` untuk kompatibilitas integrasi lama.

### `scripts/sync_skill.py`

Memastikan konfigurasi `Program.py` tetap sinkron dengan struktur skill saat repo diperbarui.

### `tests/test_project.py`

Memeriksa ketersediaan `SKILL.md`, kesesuaian pemuatan skill oleh `Program.py`, dan keberadaan bagian penting pada `Rules.yaml`.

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

### Validasi

Gunakan perintah seperti:

- `Periksa terjemahan ini.`
- `Validasi terjemahan.`
- `Cek terjemahan.`

Mode validasi memeriksa makna, kelengkapan, penambahan atau penghilangan unsur, dhamir, subjek, objek, negasi, pengecualian, penegasan, istilah, dan struktur.

### Penjelasan

Jika pengguna meminta penjelasan, terjemahan dipisahkan dari penjelasan agar komentar tidak tercampur ke dalam teks terjemahan.

### Perbandingan

Jika beberapa versi terjemahan diberikan, setiap versi dinilai terutama berdasarkan ketepatan makna, kesetiaan struktur, ketepatan istilah, kelengkapan, dan keterbacaan.

## Instalasi Claude

### Claude.ai atau Claude Desktop

1. Unduh repository sebagai ZIP atau lakukan clone.
2. Buat ZIP yang berisi folder `claude-skill`, dengan `claude-skill/SKILL.md` di dalamnya.
3. Buka **Customize > Skills** pada akun Claude, lalu unggah ZIP paket skill.
4. Aktifkan skill dan uji dengan perintah: “Terjemahkan teks Arab ini ke Bahasa Indonesia secara setia.”

Detail lengkap tersedia pada [`claude-skill/README.md`](claude-skill/README.md).

### Claude Code

Salin folder `claude-skill` ke salah satu lokasi berikut:

```text
.claude/skills/academic-translation/
~/.claude/skills/academic-translation/
```

Pastikan `SKILL.md` berada di dalam folder `academic-translation`.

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

Kemudian impor `https://<host-deployment>/openapi.yaml` sebagai Action pada konfigurasi GPT, dan tempelkan isi `SKILL.md` asli ke instruksi GPT.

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
   name: academic-translation
   description: Menerjemahkan teks Arab klasik ke Bahasa Indonesia secara setia.
   ---
   ```

4. Di Gemini, buka **Skills > Create > Upload**, pilih folder atau ZIP skill, tinjau isinya, lalu klik **Create**.

```text
Buat skill bernama Academic Translation untuk menerjemahkan teks Arab,
terutama kitab kuning dan literatur Islam klasik, ke Bahasa Indonesia akademis.
Gunakan sebagai sumber utama:
https://github.com/Student-060195229/Academic-Translation.git

Ikuti SKILL.md dan Rules.yaml. Prioritaskan kesetiaan makna dan struktur,
kelengkapan, konsistensi istilah syar'i, serta keterbacaan formal. Jangan
menambah dalil, tafsir, hadis, syarah, atau informasi lain yang tidak terdapat
pada teks sumber.
```

### Ringkas untuk GPT atau ChatGPT

```text
Anda adalah Academic Translation, skill penerjemahan teks Arab, kitab kuning,
dan literatur Islam klasik ke dalam Bahasa Indonesia.

Gunakan repository berikut sebagai sumber utama:
https://github.com/Student-060195229/Academic-Translation

Prioritaskan kesetiaan teks, ketepatan makna, struktur, istilah syar'i,
kelengkapan, konsistensi, keterbacaan, dan gaya bahasa. Jangan menambah atau
mengurangi teks yang tidak diberikan pengguna.
```

### Ringkas untuk Claude

Untuk integrasi Claude, gunakan paket [`claude-skill`](claude-skill/) atau manifest dalam [`.claude-plugin`](.claude-plugin/) daripada menyalin instruksi singkat secara terpisah. Paket tersebut memuat instruksi lengkap dan konsisten dengan `SKILL.md`.

## Kegunaan

Repository ini dapat digunakan untuk:

- pengembangan skill AI penerjemah Arab–Indonesia;
- penyusunan bahan ajar kitab kuning;
- validasi terjemahan akademik;
- dukungan pengajaran dan kurikulum pesantren;
- pengembangan integrasi Python atau sistem AI custom instruction;
- pemasangan sebagai skill atau plugin Claude;
- integrasi melalui GPT Actions atau plugin ChatGPT.

## Lisensi

Proyek ini menggunakan **Academic Use License (AUL) 2.1.0**. Lisensi ini membatasi penggunaan untuk tujuan akademik, edukasi, riset, dan non-komersial.

Rincian lengkap tersedia pada berkas [`LICENSE`](LICENSE). Penggunaan komersial memerlukan izin tertulis terpisah dari pemilik hak cipta.

## Catatan

Academic Translation dimaksudkan sebagai alat bantu penerjemahan. Skill ini tidak menggantikan proses editorial, kajian kitab, tafsir, syarah, tarjih, fatwa, atau pertimbangan para ahli.
