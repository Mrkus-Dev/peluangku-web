# PeluangKu

Website panduan pendidikan, keterampilan, dan usaha kecil. Dikelola Kusnadi Ya. Domain: https://peluangku.web.id/. Repository ini terpisah dari MrKarir AI.

## Isi yang tersedia

- Enam panduan praktis orisinal dengan kategori pendidikan, keterampilan, dan usaha.
- Pencarian dan filter lokal, simpan bacaan di localStorage, layout mobile.
- Halaman Tentang, Kontak, Privasi, Ketentuan dan Kebijakan Editorial.
- Sitemap, canonical, RSS, indeks JSON, 404 dan security headers.
- Hugo 0.172.3 dipin, diunduh dari rilis resmi dan diperiksa SHA-256; tanpa dependensi frontend atau font eksternal.

## Menjalankan

Linux amd64/arm64, Python 3, Bash, akses jaringan ke rilis resmi Hugo:

```bash
bash build.sh
.tools/hugo server --bind 127.0.0.1 --port 1313
```

Build menghasilkan `public/`. Jangan commit direktori itu atau file rahasia. Jangan menjalankan server preview dengan akses admin/secrets di jaringan publik.

## Cloudflare Pages

- Repository: `Mrkus-Dev/peluangku-web`; branch: `main`.
- Framework preset: None; build command: `bash build.sh`.
- Build output: `public`; root directory: repository root.
- Tambahkan domain melalui proyek Pages → Custom domains, setelah deployment berhasil.
- Cloudflare Git integration melakukan build ulang saat main berubah. Preview memakai URL preview sendiri; production memakai canonical domain peluangku.web.id.

## Batas versi awal

Ini situs konten statis yang berfungsi, bukan platform seluruh peluang live. Tidak ada lowongan/program rekaan, login pengunjung, pembayaran, AI backend, atau API ingestion. n8n/Hermes/STB belum dihubungkan. Tidak ada AdSense, affiliate, analytics atau pendapatan yang diaktifkan. Integrasi tersebut memerlukan endpoint, scope, secrets, anggaran dan pengujian terpisah.

Tautan bantuan mengarah ke GitHub Issues. Pencarian dan simpan bacaan diproses lokal. Pastikan dokumen privasi diperbarui sebelum memasang layanan pelacakan atau iklan.

## Rencana integrasi

STB menjadi pemroses kandidat; n8n mengirim notifikasi; Hermes membantu draft dan usulan perbaikan. Satu controller tervalidasi menerbitkan perubahan melalui Git. Halaman publik tidak memerlukan STB tetap hidup. Jangan memberi agent umum hak mengubah DNS, secrets, tagihan atau menerbitkan fakta tanpa validasi.

## Hak cipta

© 2026 Kusnadi Ya. Belum ada lisensi open source yang diberikan untuk konten/source asli repository ini. Hugo menggunakan lisensinya sendiri dan tidak dibundel ke Git.
