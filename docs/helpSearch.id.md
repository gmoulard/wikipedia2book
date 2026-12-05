# Bantuan: apa yang dapat dimasukkan ke kolom “Susun buku”?

<!-- {% raw %} -->

Kolom pada tahap pertama menerima jauh lebih banyak daripada judul artikel: alamat, seluruh buku, daftar halaman, atau teks halaman buku. Ketik atau tempel apa yang ingin Anda tambahkan, lalu klik “Tambah”. Halaman yang Anda tambahkan muncul di bawah kolom; Anda akan menyusunnya pada tahap berikutnya.

## Sekilas

| Anda ingin menambahkan… | Masukkan… | Contoh |
|---|---|---|
| artikel yang judulnya Anda ketahui | judulnya | `Montagne Pelée` |
| halaman tertentu | alamatnya | `https://fr.wikipedia.org/wiki/Épaves_de_la_rade_de_Saint-Pierre` |
| artikel dalam bahasa lain | kode bahasa, titik dua, judul | `nl:Rotterdam` |
| halaman dari proyek Wikimedia lain | awalan proyek, lalu judul | `voy:en:Lyon` |
| gambar, PDF, atau halaman web dari situs lain, atau berkas Wikimedia Commons | alamatnya: menjadi dokumen buku, ditandai “URL Internet” | `https://commons.wikimedia.org/wiki/File:Montagne_Pelée_1902.jpg` |
| seluruh buku | alamat halaman isi atau halaman bukunya | `https://fr.wikibooks.org/wiki/Cosmologie` |
| beberapa halaman sekaligus | satu halaman per baris | lihat “Beberapa halaman sekaligus” |
| buku yang disiapkan di halaman “Buku:” | teks halaman tersebut | lihat “Menempelkan teks halaman buku” |

## Mencari artikel

- Ketik beberapa huruf: saran muncul di bawah kolom.
- Daftar di samping kolom memilih bahasa Wikipedia yang dicari. Dengan “Semua”, judul dicari di setiap bahasa dalam daftar dan setiap hasil menunjukkan bahasanya.
- Jika judul persis sama dengan sebuah artikel, artikel itu langsung ditambahkan. Judul yang dialihkan ke artikel lain menambahkan artikel tujuannya: `Napoléon Bonaparte` menambahkan “Napoléon Ier”.
- Jika tidak, hasil pencarian muncul di bawah kolom: klik yang Anda inginkan.
- Untuk artikel pertama yang Anda tambahkan, pendahuluannya dan pembuat halamannya disarankan sebagai pendahuluan dan penulis buku, pada tahap Penyuntingan. Anda dapat mengubahnya.

## Halaman dalam bahasa lain atau dari proyek lain

Alamat lengkap selalu berfungsi, misalnya `https://fr.wikivoyage.org/wiki/Lyon`. Dengan judul, tambahkan awalan bahasa, awalan proyek, atau keduanya di depannya:

| Proyek | Awalan | Contoh |
|---|---|---|
| Wikipedia dalam bahasa lain | kode bahasa | `nl:Rotterdam` |
| Wikisumber | `s:` | `s:Les Misérables` |
| Wikibuku | `b:` | `b:Cosmologie` |
| Wikiwisata | `voy:` | `voy:en:Lyon` |
| Wikiversity | `v:` | `v:Python` |
| Wikikutip | `q:` | `q:Victor Hugo` |
| Wikikamus | `wikt:` | `fr:wikt:chat` |
| Wikinews | `n:` | `n:Accueil` |

Tanpa kode bahasa, bahasa yang dipilih di samping kolom yang dipakai. Urutan awalan tidak berpengaruh. Setiap halaman menampilkan nama proyek dan bahasanya pada kartunya.

## Seluruh buku

- **Halaman buku Wikipedia**: masukkan alamat atau namanya, misalnya `Utilisateur:Alexbzh972/Livres/Martinique`. Semua artikelnya ditambahkan sesuai urutan halaman, dengan bab, judul, dan subjudulnya.
- **Kompilasi Wikibuku**: masukkan alamat kompilasi, misalnya `https://fr.wikibooks.org/wiki/Wikilivres:Compilations/Programmation_C`. Halaman-halamannya ditambahkan sesuai urutan daftar, seperti halaman buku Wikipedia.
- **Buku Wikibuku atau karya Wikisumber**: masukkan alamat atau judul halaman isinya, misalnya `https://fr.wikibooks.org/wiki/Cosmologie` atau `s:Les Misérables`. Sebuah jendela menanyakan apa yang Anda inginkan:
  - “Seluruh buku”: semua halamannya, disusun dalam bab;
  - “Seluruh buku dan daftar isinya”: sama, dengan halaman isi di depan;
  - “Hanya halaman ini”: halaman isi saja;
  - “Batal”: tidak ada yang ditambahkan.
- **Versi cetak Wikibuku**: masukkan alamat halaman “versi cetak” buku, misalnya `https://fr.wikibooks.org/wiki/Programmation_C/Version_imprimable`. Jika halaman itu ditulis secara manual, halaman-halamannya ditambahkan dengan satu bab per judul; jika dibuat dari halaman isi, jendela pilihan buku terbuka.
- **Templat navigasi**: masukkan nama atau alamat templat, misalnya `Modèle:Palette …` (atau `en:Template:…` dalam bahasa Inggris); tautan kecil di bagian atas templat («l», «lihat») mengarah ke halaman itu. Semua artikelnya ditambahkan sesuai urutan templat, dan kelompoknya menjadi bab. Nama templat hanya menjadi judul buku jika buku masih kosong.

## Beberapa halaman sekaligus

Tempel daftar, satu halaman per baris (untuk memulai baris baru saat mengetik, gunakan Shift+Enter). Setiap baris dapat berupa judul, alamat, atau halaman berawalan, dan juga dapat ditulis sebagai tautan wiki, tautan Markdown, atau butir daftar bernomor atau berbutir:

```
[[Brest]]
[[nl:Amsterdam]]
[Suchet](https://fr.wikipedia.org/wiki/Suchet_(navire))
1. Lorient
* Concarneau
[[voy:en:Lyon]]
fr:wikt:chat
```

Di akhir, sebuah pesan memberi tahu berapa halaman yang ditambahkan, berapa yang sudah ada di buku, dan berapa yang tidak ditemukan. Baris yang tidak ditemukan tetap di kolom agar dapat Anda perbaiki. Halaman isi buku dalam daftar membuka jendela pilihan yang dijelaskan di atas.

## Menempelkan teks halaman buku

Anda dapat menempelkan isi halaman “Buku:” Wikipedia: `== … ==` memberi judul, `=== … ===` subjudul, setiap baris `;` memulai bab, dan setiap tautan `[[…]]` menambahkan artikel.

```
== Ports bretons ==
=== Guide des ports ===
:[[Brest]]
;Finistère
:[[Concarneau]]
:[[Douarnenez]]
;Morbihan
:[[Lorient]]
```

Teks versi cetak Wikibuku, yang terdiri dari transklusi `{{:…}}`, diterima dengan cara yang sama: setiap judul `= … =` menjadi bab.

## Membuka buku yang disimpan atau dibagikan

- Tombol “Simpan” mengunduh buku Anda ke sebuah berkas; tombol “Buka” memuatnya lagi nanti. Tidak ada yang disimpan di server: berkas ini satu-satunya cadangan Anda.
- Tautan berbentuk `https://wikipedia2book.toolforge.org/?json=https://…` membuka buku yang disimpan secara daring (hanya alamat `https://`).
- Tautan berbentuk `https://wikipedia2book.toolforge.org/?source=…` menambahkan sumbernya seolah-olah Anda mengetiknya: praktis untuk membagikan pilihan halaman.

## Apa yang ditolak kolom ini

- halaman yang bukan halaman isi (halaman pembicaraan, bantuan, atau komunitas);
- halaman yang tidak ada.

Pesan galat menjelaskan apa yang salah. Pesan itu berasal dari server dan tetap dalam bahasa Prancis, apa pun bahasa antarmukanya.

## Lalu apa?

- **Susunan**: urutkan halaman, buat bab, tambahkan gambar atau PDF Anda sendiri, bagi buku menjadi beberapa jilid. Di atas 300 artikel, buku dibagi menjadi jilid secara otomatis.
- **Penyuntingan**: judul, sampul, gambar latar, daftar isi, format halaman, dan margin.
- **Buat PDF**: setiap artikel diambil sebagaimana Wikipedia mencetaknya, dan semuanya membentuk satu buku yang siap dicetak.

<!-- {% endraw %} -->
