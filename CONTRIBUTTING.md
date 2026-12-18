# Panduan Kontribusi

Terima kasih telah berkontribusi pada **Academic Translation**. Panduan ini menjaga agar kedua skill, aturan, dokumentasi, dan integrasi platform tetap konsisten dan mudah dirawat.

## Prinsip Utama
- **Jaga kualitas akademik:** Setiap perubahan pada instruksi terjemahan atau audit wajib mempertahankan prinsip *Aman Makna, Aman Teks, Aman Struktur, Aman Istilah, dan Layak Kurikulum*.
- **Satu sumber kebenaran:**
  - **Arabic Translation:** sumber utama ada di `SKILL.md` dan `Rules-SKILL.yaml`.
  - **Translation checking:** sumber utama ada di `CHECK.md` dan `Rules-CHECK.yaml`.
- **Jangan menulis ulang tanpa alasan jelas:** Hindari perubahan besar pada aturan inti yang sudah berjalan; jelaskan alasan teknis atau linguistik pada setiap Pull Request (PR).
- **Hindari menambahkan frontmatter YAML pada `SKILL.md` root** karena file tersebut dipakai langsung oleh `Program.py` dan endpoint API ChatGPT.

## Alur Kontribusi
1. *Fork* repositori ini dan buat branch baru dari branch utama (misalnya `fix/perbaikan-aturan` atau `docs/update-readme`).
2. Lakukan perubahan sesuai cakupan tugas. Jika mengubah instruksi utama, pastikan paket distribusinya (`claude-skill/SKILL.md` atau `translation-checking/SKILL.md`) ikut selaras.
3. Jika mengubah konfigurasi, path folder, atau nama file, perbarui seluruh referensi terkait (`.claude-plugin/`, `chatgpt-plugin/`, `tests/`, dan `README.md`).
4. Jalankan pemeriksaan wajib sebelum membuat PR:
   ```bash
   python scripts/sync_skill.py --check
   python -m unittest discover -s tests -v
