---
title: Perintah untuk membuat buku
---

# Perintah untuk membuat buku tentang suatu tema

## 1. Memasang server MCP Wikipedia2Book

Dengan MCP, asisten AI dapat memakai Wikipedia2Book. Anda tidak perlu memasang apa pun di komputer, dan tidak perlu akun atau kunci. Alamat server:

```text
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, komputer, ponsel): buka pengaturan, lalu "Konektor", tambahkan konektor khusus dan tempelkan alamatnya.
- **Claude Code**: jalankan perintah ini.

```bash
claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp
```

- **Asisten lain**: tambahkan server MCP jarak jauh (jenis "Streamable HTTP") dengan alamat ini dan tanpa autentikasi.

Untuk memeriksa sambungan, tanyakan: "Versi Wikipedia2Book mana yang kamu pakai?"

[Panduan lengkap](../mcp.html?lang=id)

## 2. Menempelkan perintah

Ganti dua nilai di dalam kurung siku.

```text
Buat buku tentang tema: [TEMA], dalam [BAHASA], dengan Wikipedia2Book (MCP).

Isi
- Masukkan SEMUA artikel Wikipedia yang berkaitan dengan temanya: mulai dari
  artikel utama, lalu ikuti tautannya. Untuk spesies, tempat, atau benda,
  usahakan daftar yang selengkap mungkin.
- Singkirkan tanggal, negara, daftar, halaman disambiguasi, halaman pengenal, dan
  semua yang di luar tema. Pastikan setiap artikel ada dan tidak berulang.
- Jika buku melebihi batas jumlah artikel, bagilah menjadi beberapa jilid.

Penyajian
- Judul dan subjudul.
- Gunakan bab jika membantu menata buku (wilayah, keluarga, tema, atau yang
  terpenting lebih dahulu).
- Penulis: "Dibuat oleh Wikipedia2Book - MCP".
- Catatan di halaman pertama: beberapa kalimat tentang temanya dan apa yang
  membuatnya menarik.
- Pengantar: 300 sampai 350 kata, pada satu halaman saja, yang menjelaskan
  pemilihan artikel, susunan buku, batasannya, dan lisensinya. Tulis hanya yang
  benar untuk buku ini.
- Satu foto bagus tentang temanya di halaman pertama dan foto lain yang berbeda
  di halaman terakhir (alamat halaman berkasnya di Wikipedia).
- Sebagai penutup, TEKS puisi yang sudah ada tentang temanya, diambil dari
  Wikisource, dengan judul, penulis, dan alamat sumbernya. Jangan pernah menulis
  puisi sendiri, jangan memasukkannya sebagai artikel, dan pastikan halamannya
  benar-benar memuat larik puisi, bukan daftar versi. Jika tidak ada, katakan.

Hasil
- Beri saya tautan PDF setiap jilid dan tautan untuk membuka bukunya.
- Sertakan juga JSON dan YAML setiap buku.
- Buat PDF sedikitnya satu jilid untuk memastikan tidak ada kesalahan.
- Katakan dengan jujur apa yang kurang, apa yang belum diperiksa, dan batasannya.
```

## 3. Menambahkan buku ke perpustakaan ini

Dengan Claude Code, tambahkan:

```text
Simpan JSON dan YAML di docs/books pada repositori gmoulard/wikipedia2book,
tambahkan kartu di halaman temanya (bukan di README proyek): foto yang membuka
buku, tombol "Buka", dan tautan YAML, tanpa tautan unduhan langsung ke PDF,
lalu push ke main.
```

## Batasan

- Alat MCP umumnya tidak mengembalikan teks halaman Wikisource. Asisten memerlukan cara lain untuk membacanya (akses ke web); jika tidak, ia tidak dapat menyalin puisinya.
- Tidak ada perintah yang menjamin "semua artikel": mengikuti tautan melewatkan beberapa halaman dan membawa halaman lain yang di luar tema.
