{
  "title": "Meringkas transaksi per kategori dengan SQLite",
  "description": "Mulai dengan dataset kecil agar logika pengelompokan dan total mudah dicocokkan.",
  "date": "2026-12-15T00:00:00+07:00",
  "guide": true,
  "categoryLabel": "Keterampilan",
  "image": "/images/editorial/computer-1.webp",
  "imageAlt": "Laptop, tetikus, dan ponsel di atas meja",
  "photo": {
    "src": "/images/editorial/computer-1.webp",
    "alt": "Laptop, tetikus, dan ponsel di atas meja",
    "caption": "Laptop, tetikus, dan ponsel di atas meja.",
    "file": "Computer mouse laptop and phone on a desk.jpg",
    "width": 840,
    "height": 473,
    "creator": "Enoch Leung",
    "license": "CC BY-SA 2.0",
    "licenseurl": "https://creativecommons.org/licenses/by-sa/2.0",
    "source": "https://commons.wikimedia.org/wiki/File:Computer_mouse_laptop_and_phone_on_a_desk.jpg",
    "dateoriginal": "2017-12-05 11:18",
    "modified": "Ukuran diubah dan disimpan sebagai WebP."
  },
  "assisted": true
}

Siapkan tabel percobaan dengan kategori, tanggal, dan nilai rupiah sebagai bilangan bulat. Gunakan klausa GROUP BY untuk membentuk kelompok dan SUM untuk menghitung total. Tentukan bagaimana baris dengan kategori kosong ingin ditampilkan.

Saat memakai batas tanggal, pilih periode yang jelas dan sertakan contoh di awal serta akhir periode. Hitung jumlah manual dari sumber untuk dibandingkan dengan total query. Simpan SQL bersama penjelasan asumsi satuan.

## Coba sekarang

Buat lima transaksi, termasuk satu pembatalan. Jalankan ringkasan dan bandingkan hasil per kategori dengan hitungan tangan.

## Rujukan

- [Dokumentasi SQLite, fungsi agregat](https://www.sqlite.org/lang_aggfunc.html)
