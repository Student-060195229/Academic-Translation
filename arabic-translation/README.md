# Arabic Translation — Claude/Gemini Skill

Folder ini adalah paket `arabic-translation`. File `SKILL.md` berisi frontmatter YAML
`name: arabic-translation` dan instruksi inti yang disinkronkan dengan root `SKILL.md`.

## Claude.ai / Claude Desktop

1. Jalankan `python scripts/package_skills.py`.
2. Unggah `dist/arabic-translation.zip`; ZIP ini harus diekstrak atau dibaca dengan
   struktur `arabic-translation/SKILL.md` dan tidak boleh dibungkus folder tambahan.
3. Di Claude, buka **Customize > Skills**, tambahkan atau unggah paket, lalu aktifkan skill.
4. Coba minta: “Terjemahkan teks Arab ini ke Bahasa Indonesia secara setia.”

Jika unggahan masih gagal, periksa pesan error dan pastikan ZIP tidak memiliki folder induk tambahan di atas folder skill. Pada sebagian akun, fitur Skills perlu diaktifkan terlebih dahulu.

## Claude Code

Salin folder ini ke `.claude/skills/arabic-translation/` dalam proyek, atau ke
`~/.claude/skills/arabic-translation/` untuk penggunaan global.
