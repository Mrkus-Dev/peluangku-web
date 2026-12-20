{
  "title": "Menghitung jumlah pesanan per produk dengan SUMIF",
  "description": "Coba rekap pesanan pastel dan risoles di Google Sheets. Unduh data latihan, hitung kebutuhan dapur, lalu uji satu pesanan tambahan.",
  "date": "2026-12-21T02:00:00+07:00",
  "guide": true,
  "categoryLabel": "Usaha",
  "image": "/images/editorial/market-2.webp",
  "imageAlt": "Kegiatan jual beli di pasar tradisional",
  "photo": {
    "src": "/images/editorial/market-2.webp",
    "alt": "Kegiatan jual beli di pasar tradisional",
    "caption": "Kegiatan jual beli di pasar tradisional.",
    "file": "Pasar Tradisional.jpg",
    "width": 840,
    "height": 560,
    "creator": "Agustinusraharjo",
    "license": "CC BY-SA 4.0",
    "licenseurl": "https://creativecommons.org/licenses/by-sa/4.0",
    "source": "https://commons.wikimedia.org/wiki/File:Pasar_Tradisional.jpg",
    "dateoriginal": "2016-03-22 18:13:30",
    "modified": "Ukuran diubah dan disimpan sebagai WebP."
  },
  "assisted": true
}

Sebuah dapur rumahan menerima empat pesanan untuk Sabtu. Tiga orang memesan pastel, satu orang memesan risoles. Berapa pastel yang harus disiapkan? Menghitung nama pemesan memberi angka tiga, padahal tiap orang memesan jumlah yang berbeda.

## Susun satu baris untuk setiap jenis produk dalam pesanan

Buka [contoh pesanan CSV](/latihan/rekap-dapur.csv) di Google Sheets. Kolom A berisi kode pesanan, B berisi nama produk, dan C berisi jumlah dalam satuan buah. Kita memakai kode latihan agar nama dan nomor telepon pembeli tidak perlu dimasukkan.

- P01 memesan 12 pastel.
- P02 memesan 8 risoles.
- P03 memesan 6 pastel.
- P04 memesan 10 pastel.

Ketik **Pastel** di E2 dan **Risoles** di E3. Sisakan kolom D sebagai pemisah antara pesanan dan ringkasan.

## Jumlahkan isi kolom C berdasarkan nama produk

Masukkan rumus ini di F2, kemudian salin ke F3.

`=SUMIF($B$2:$B$5;E2;$C$2:$C$5)`

Google Sheets mencocokkan isi kolom B dengan nama di E2. Untuk setiap baris yang cocok, jumlah di kolom C ikut dijumlahkan. Jika pengaturan lembar menggunakan koma untuk memisahkan argumen, gunakan koma sebagai pengganti titik koma.

Hasilnya **28 pastel dan 8 risoles**. Sebagai pemeriksaan, 28 ditambah 8 sama dengan 36 buah dari empat pesanan. Bila jumlahnya berbeda, cek ejaan nama, satuan, dan apakah kedua rentang dimulai serta berakhir pada baris yang sama.

## Coba sekarang

Tambahkan P05 dengan 4 risoles di baris 6. Jika angka risoles masih 8, lihat batas akhir rumus. Ubah kedua rentang hingga baris 6 pada F2 dan F3. Hasil yang diharapkan sekarang 28 pastel dan 12 risoles.

Sebelum mulai memasak, [konfirmasikan kembali pesanan](/usaha/pesan-konfirmasi-pesanan/). Pisahkan daftar untuk hari pengambilan yang berbeda agar satu pesanan tidak ikut disiapkan terlalu awal.

## Rujukan

[Bantuan Google Sheets tentang SUMIF](https://support.google.com/docs/answer/3093583?hl=id) menjelaskan fungsi setiap rentang dan penggunaan satu kriteria. Data pesanan merupakan contoh buatan redaksi untuk latihan.

