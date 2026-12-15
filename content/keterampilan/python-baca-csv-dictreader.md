{
  "title": "Membaca CSV dengan DictReader pada proyek Python",
  "description": "Gunakan nama kolom dan contoh baris rusak untuk membangun pengolahan yang dapat diandalkan.",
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

Buka berkas menggunakan modul csv bawaan dan periksa nama kolom. Gunakan DictReader bila baris pertama berisi tajuk. Ubah hanya kolom yang memang harus berupa angka dan tampilkan baris yang gagal jika konversi tidak bisa dilakukan.

Buat salinan data latihan dengan tanda kutip, pemisah dalam nama, dan nilai kosong. Cocokkan jumlah baris yang berhasil dibaca dengan yang kamu harapkan. Simpan keluaran dalam file terpisah sehingga file sumber tersedia untuk dipakai ulang.

## Coba sekarang

Buat tiga baris CSV dengan salah satunya memuat koma di dalam tanda kutip. Jalankan pembaca dan cek isi setiap kolom.

## Rujukan

- [Dokumentasi Python, modul csv](https://docs.python.org/3/library/csv.html)
