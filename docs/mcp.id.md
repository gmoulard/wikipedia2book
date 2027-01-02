# Wikipedia2Book di asisten AI (MCP)

Claude, atau asisten lain yang mendukung MCP, dapat mencari halaman, menyusun buku, dan memberi Anda tautan ke PDF. MCP (Model Context Protocol) adalah standar terbuka yang memungkinkan asisten AI memakai layanan luar.

## Menghubungkan

Berikan alamat ini kepada asisten Anda. Tidak ada yang perlu dipasang, dan tidak perlu akun atau kunci.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, komputer, ponsel): buka pengaturan, lalu "Konektor", tambahkan konektor khusus dan tempelkan alamatnya.
- **Claude Code**: jalankan `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Asisten lain**: tambahkan server MCP jarak jauh (jenis "Streamable HTTP") dengan alamat ini dan tanpa autentikasi.

## Contoh permintaan

- "Buat buku A5 tentang gunung berapi di Karibia, dengan satu bab per pulau."
- "Buat PDF dari halaman buku Wikipedia ini: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Tambahkan halaman yang ditautkan dari artikel Gunung berapi ke buku saya, lalu beri saya tautannya lagi."

## Perlu diketahui

- Asisten memberi Anda sebuah tautan. PDF dibuat ketika Anda membuka tautan itu, dan untuk buku besar ini bisa memakan waktu beberapa menit.
- Sampul dan halaman terakhir memakai dua gambar pertama dari artikel pertama. Anda dapat meminta asisten memakai gambar lain, atau tanpa gambar. Gambar yang kurang diambil dari artikel berikutnya.
- Tautan memuat seluruh buku: halaman, bab, teks, sampul, dan formatnya. Server tidak menyimpan salinan. Siapa pun yang memiliki tautan dapat membuat buku yang sama.
- Satu tautan memuat sekitar 250 artikel beserta babnya. Teks yang panjang mengurangi jumlah ini.
- Gambar dan dokumen harus memiliki alamat internet. Untuk menambahkan berkas dari komputer Anda, gunakan [situs web](https://wikipedia2book.toolforge.org/app).
- Batas situs web juga berlaku di sini: satu PDF memuat paling banyak 300 artikel, dan buku yang lebih besar dibuat dalam beberapa jilid. [Kebijakan privasi](privacy.md) (dalam bahasa Inggris) berlaku.
