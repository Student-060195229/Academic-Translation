# Scripts

## Validasi struktur

Periksa file wajib, JSON, YAML, frontmatter, manifest, endpoint, dan isi arsip:

```bash
python scripts/validate_structure.py
```

Pemeriksaan bersifat read-only dan tidak menulis sumber utama atau paket.

## Sinkronisasi skill

`SKILL.md` adalah sumber utama instruksi skill. Jalankan skrip berikut setelah mengubah `SKILL.md`:

```bash
python scripts/sync_skill.py
```

Untuk pemeriksaan tanpa mengubah file:

```bash
python scripts/sync_skill.py --check
```

Jika `Program.py` tidak sama dengan hasil sinkronisasi, perintah pemeriksaan akan gagal.

Pemeriksaan `--check` juga memastikan isi inti paket
`arabic-translation/SKILL.md` dan `translation-checking/SKILL.md` tetap identik
dengan `SKILL.md` dan `CHECK.md`.

## Build paket skill

Bangun satu ZIP mandiri untuk masing-masing skill:

```bash
python scripts/package_skills.py
```

Hasil: `dist/arabic-translation.zip` dan `dist/translation-checking.zip`. Setiap
ZIP memakai nama folder induk yang sama dengan `name:` pada frontmatter dan tidak
memiliki folder pembungkus tambahan.

## Build paket ChatGPT

Paket integrasi hanya berisi sumber terbaru yang dibutuhkan API, bukan seluruh
repository atau arsip lama:

```bash
python scripts/package_chatgpt_plugin.py
```
