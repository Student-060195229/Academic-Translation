# Translation checking — Claude/Gemini Skill

Folder ini adalah paket `translation-checking` untuk Claude dan integrator yang
menggunakan format skill berbasis `SKILL.md`.

`SKILL.md` berisi frontmatter YAML `name: translation-checking` dan instruksi inti
yang identik dengan [`CHECK.md`](../CHECK.md). Aturan terstruktur tersedia pada
[`Rules-CHECK.yaml`](../Rules-CHECK.yaml).

## Instalasi Claude

Jalankan `python scripts/package_skills.py`, lalu unggah `dist/translation-checking.zip`
sebagai paket mandiri. Struktur ZIP wajib `translation-checking/SKILL.md` tanpa
folder pembungkus tambahan.

Untuk Claude Code, salin folder ini ke:

```text
.claude/skills/translation-checking/
~/.claude/skills/translation-checking/
```

Aktifkan skill saat perlu mengaudit dokumen Arab beserta hasil terjemahannya.
