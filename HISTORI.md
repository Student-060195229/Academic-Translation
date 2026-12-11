# Sejarah Academic Translation

## Latar Belakang

Academic Translation bermula dari permintaan Pondok Pesantren Darul
Ihsan Madiun untuk menerjemahkan modul kurikulum berbahasa Arab yang akan
diterapkan di lingkungan pesantren dalam rangka memenuhi kebutuhan
program Muadalah.

Pada tahap awal, penerjemahan dilakukan menggunakan percakapan biasa di
ChatGPT. Dalam proses tersebut ditemukan sejumlah kekurangan: hasil
terjemahan tidak selalu lengkap, beberapa bagian teks terlewat, dan
terkadang AI menambahkan penjelasan yang tidak terdapat dalam teks
sumber. Hasil penerjemahan versi pertama akhirnya tidak digunakan karena
masih memiliki banyak kekurangan.

Pengalaman tersebut menjadi titik awal untuk memikirkan pendekatan
penerjemahan yang lebih terstruktur dan dapat menjaga kesetiaan terhadap
teks sumber.

## Awal Pengembangan Metode

Pengembangan tidak dimulai dengan langsung menyusun instruksi untuk AI.
Langkah awalnya adalah menganalisis bahasa Arab agar proses penerjemahan
didasarkan pada pemahaman terhadap kaidah bahasa Arab Fusha.

Analisis dimulai dari makna suatu kata, kemudian berkembang ke
pembahasan nahwu dan sharaf, pemahaman konteks, serta kaidah kebahasaan
lain yang diperlukan. Dari pendekatan tersebut, proses penerjemahan
diarahkan agar berlangsung secara bertahap: memahami unsur bahasa dan
susunan kalimat terlebih dahulu, kemudian menyusun terjemahan.

Prinsip dasarnya adalah bahwa AI harus mengikuti kaidah untuk memahami
bahasa Arab sebelum mulai menerjemahkannya. Pendekatan ini dirangkum
dalam gagasan: **memahami sebelum menerjemahkan**.

## Penyusunan Struktur Academic Translation

Setelah versi penerjemahan pertama tidak digunakan, pengembangan
struktur proyek dimulai kembali dari awal. Dalam proses awal penyusunan
struktur, `Rules.yaml` menjadi salah satu berkas yang mulai dikerjakan.
Urutan lengkap pembentukan struktur awal tidak seluruhnya dapat
dipastikan kembali.

Pengembangan dilakukan dengan memanfaatkan rekomendasi dari tema dan AI.
Rekomendasi tersebut tidak diterima secara otomatis. Setiap gagasan
perlu dipahami terlebih dahulu, dinilai kepantasan dan kebutuhannya,
lalu dipertimbangkan sebelum dimasukkan ke dalam proyek.

Seiring perkembangan, Academic Translation memiliki sumber instruksi
utama `SKILL.md`, aturan terstruktur `Rules.yaml`, serta komponen dan
dokumentasi pendukung untuk penggunaan dan integrasi pada berbagai
platform.

## Perluasan Penggunaan

Academic Translation kemudian dikembangkan agar dapat digunakan pada
lebih dari satu platform AI, termasuk ChatGPT, Gemini, dan Claude.
Perluasan ini dimaksudkan agar metode dan manfaat proyek dapat dijangkau
secara lebih luas, terutama oleh pesantren dan lembaga pendidikan
lainnya.

Proyek ini tidak dimaksudkan hanya sebagai solusi untuk kebutuhan awal
Pondok Pesantren Darul Ihsan. Harapannya, lembaga pendidikan lain juga
dapat memanfaatkan pendekatan dan perangkat penerjemahan yang
dikembangkan.

## Prinsip dan Arah Proyek

Academic Translation berpegang pada prinsip-prinsip yang tercantum dalam
spesifikasi proyek:

-   Kesetiaan terhadap teks sumber.
-   Ketepatan makna dan struktur.
-   Konsistensi istilah syar'i.
-   Kelengkapan terjemahan.
-   Penggunaan Bahasa Indonesia yang formal, edukatif, dan layak untuk
    kebutuhan kurikulum pesantren.

Academic Translation bukan alat untuk meringkas, menafsirkan, memberi
syarah, atau menambahkan isi di luar teks yang diberikan. Tujuannya
adalah memindahkan isi teks sumber ke bahasa tujuan tanpa menambah,
mengurangi, menggeser, atau melampaui sumber.

Proyek ini diarahkan agar dapat digunakan secara gratis dan terbuka
sehingga pesantren serta lembaga pendidikan lain dapat memperoleh
manfaatnya. Repository saat ini mencantumkan **Academic Use License
(AUL) 1.0**, yang membatasi penggunaan komersial dan mensyaratkan izin
tertulis terpisah untuk penggunaan komersial.

## Visi Jangka Panjang

Visi jangka panjang Academic Translation adalah mengembangkan AI yang
mampu memahami bahasa-bahasa sumber keilmuan Islam dan membantu
menerjemahkan kandungan keilmuannya ke berbagai bahasa di dunia.
Pengembangan ke bahasa-bahasa lain merupakan arah jangka panjang yang
dapat dilakukan apabila kebutuhan muncul; fokus pengembangan saat ini
tetap pada penerjemahan bahasa Arab.

Dalam arah teknologinya, Academic Translation diharapkan berkembang
melalui tiga jalur yang saling melengkapi:

1.  Skill yang dapat digunakan pada berbagai platform AI.
2.  Sistem penerjemahan mandiri dengan metode dan aturan analisis yang
    terus dikembangkan.
3.  Fondasi teknologi yang dapat diintegrasikan ke berbagai AI dan
    aplikasi pendidikan.

## Tahap dan Keberhasilan

Metode penerjemahan Academic Translation telah dapat digunakan, tetapi
proyek ini masih memiliki banyak hal yang perlu diperbaiki dan
dikembangkan. Metode yang dapat diterapkan belum berarti sistem telah
sempurna atau seluruh kekurangannya telah terselesaikan.

Keberhasilan pertama yang diharapkan adalah ketika metode Academic
Translation benar-benar digunakan dan hasilnya turut digunakan serta
memberi manfaat. Keberhasilan tersebut tetap menjadi awal dari proses
evaluasi, perbaikan, dan pengembangan berkelanjutan.

## Catatan Kronologi

Dokumen ini disusun berdasarkan keterangan pengembang dalam wawancara
sejarah proyek dan informasi pada dokumentasi repository. Tanggal
pendirian, tanggal setiap tonggak pengembangan, urutan lengkap
penyusunan struktur awal, serta urutan pertama integrasi Gemini dan
Claude belum dipastikan. Karena itu, dokumen ini tidak menetapkan
tanggal atau urutan yang belum terkonfirmasi.
