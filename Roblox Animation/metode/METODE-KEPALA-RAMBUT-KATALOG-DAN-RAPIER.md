# Metode Kepala Rambut Katalog dan Rambut Rapier

Ditetapkan 16 Desember 2026 atas perintah Ariq sesudah tiga kegagalan nyata:
kepala katalog terbang di atas kerah, kepala kasar mesh-mesh berfaset, dan
kaki kebalik pantat di depan. Dokumen ini patokan wajib supaya tidak terulang.
Koreksi tanda lututnya ada di `METODE-SET-JALAN-KOTA-DAN-RIG-JALAN.md`.

## 1. Kepala plus rambut, bukan rambut saja

- Rambut katalog saja belum tentu fit di kepala karakter kita. Ukuran kepala,
  lebar wajah, dan poni bawaan beda-beda. Bukti: rambut emo katalog di Dark
  hasilnya poni menutup wajah dan belakang kepala botak.
- Ambil kepala plus rambut utuh dari sumber yang sama. Pasangan itu sudah
  dipahat mengikuti bentuk kepalanya.
- Kepalanya pun harus sekelas model kita: ukuran kepala, lebar wajah, tinggi
  leher mirip, supaya nyambung ke badan tanpa celah dan tidak kegedean.
  Bukti: kepala Rereee ke badan Dark berhasil skala 0,986.
- Item katalog head+hair yang terbukti: nomor 3 Moon Clips ID 101853462345863
  dan nomor 10 Wavy Half Up Pigtails ID 90233082744501, satu primitive satu
  tekstur opak, wajah menyatu di tekstur, tidak perlu bake wajah.

## 2. Fit kepala katalog ke badan, anti terbang

Urutan wajib:

1. Lepas kepala, rambut, dan leher silinder asli badan tujuan. Leher silinder
   yang tertinggal bikin kepala katalog kelihatan melayang.
2. Putar kepala katalog -90 derajat sumbu Y. Orientasi ekspor katalog wajahnya
   menghadap +X, avatar kita menghadap -Z. Tanpa putaran wajahnya menyamping.
   Rumus vertex dan normal sama: `(x, y, z) -> (-z, y, x)`.
3. Skala dari lebar rambut, bukan tebakan. Acuan terbukti lebar akhir 2,45
   satuan, skala sekitar 0,85 untuk Moon dan 0,841 untuk Wavy. Skala 0,63 dari
   hitungan bbox awal terbukti kekecilan, wajah mungil dan leher kelihatan.
   Wajah kepala katalog memang kecil dibanding rambutnya, jadi rambut harus
   lebih lebar dari bahu supaya wajah sekelas badan. Itu kompromi mesh-nya,
   dinyatakan jujur, bukan disembunyikan.
4. Turunkan kepala 0,72 satuan dari pusat kepala asli, sampai dagu nempel dan
   tumpang tindih kerah baju. Turun 0,35 terbukti masih terbang, dagu melayang
   di atas kerah dan leher putih nongol, Ariq yang melihatnya: "terbang semua".
5. Verifikasi zoom leher depan, samping, belakang sebelum melapor. Dagu duduk
   di kerah, tidak ada celah, rambut belakang menutup sambungan leher penuh.
   Tanpa bukti zoom ini jangan menyatakan kepala sudah fit.

Cacat bawaan mesh katalog yang tetap ada dan harus dinyatakan: ujung rambut
bawah rata terpotong dan bisa menembus bahu dada, dagu rata lebar, bercak
hitam di rambut Moon belakang.

Bukti acuan: `avatar/cewek/fit-head-hair/lembar-fit-head-hair-2x2.png` dan
`lembar-fit-head-hair-zoomleher.png`, skrip `fit-head-hair.py` di folder sama.

## 3. Kepala halus, jangan buang normal asli

Penyebab kepala kasar mesh-mesh: kode memanggil `computeVertexNormals()` tiap
frame, membuang normal halus bawaan mesh. Vertex Roblox terpisah di seam UV,
jadi hasilnya faset kasar terutama di rambut dan wajah.

Aturan wajib:

- Pertahankan normal asli mesh. Putar normal mengikuti matriks bagian tubuhnya
  dengan normal matrix, blend dengan bobot skinning yang sama, normalisasi.
- DILARANG `computeVertexNormals()` pada mesh karakter sesudah skinning.
- `flatShading` mati untuk karakter, anisotropi tekstur 8.
- Kepala plus rambut tidak melempar dan tidak menerima bayangan diri. Pita
  abu di wajah bawah adalah bayangan rambut sendiri ke wajah, hilang dengan
  aturan ini. Bayangan karakter ke tanah tetap dari badan.

Bukti acuan: `avatar/cewek/rapier-hair-kota/lembar-zoom-kaki-kepala.png`.

## 4. Rambut fisika Rapier

Rapier membuat helai panjang tidak menembus badan dan bergoyang mengikuti
gerakan, tapi hanya helai yang memang terpisah sebagai komponen.

Cara terbukti pada Valent57 plus Moon Clips:

1. Pecah mesh head+hair menurut connected component sesudah vertex di-weld.
   Moon ketemu 53 komponen. Komponen terbesar 3.258 vertex adalah kepala plus
   cap rambut utama menyatu, statis nempel kepala. Kalau ikut disimulasikan
   wajahnya robek, sudah dicoba dan hasilnya jelek.
2. Simulasikan helai panjang yang turun sampai dada atau bahu. Acuan 16 helai
   jadi 54 segmen bola Rapier berantai spring joint, akar dan bentuk dipegang
   spring lemah ke badan, gravitasi -9.
3. Badan dikasih collider kinematik mengikuti gerakan: balok torso, bola bahu,
   dada, kepala, pinggul. Tanpa collider badan, Rapier tidak menahan rambut
   dari menembus badan.
4. Simulasi mengikuti gerak jalan: bob, sway, yaw, roll badan atas, drag udara
   ke belakang. Paket `@dimforge/rapier3d-compat` 0.21.0 lewat npm standar.
5. Bukti angka wajib: pusat segmen rambut yang masuk kotak torso 0 dari 54 di
   semua frame. Acuan jalan kota 241 frame metrik, displacement maksimum
   0,224 satuan.

Batas jujur yang wajib dinyatakan: cap atas dan fringe tetap kaku karena
menyatu dengan kepala, goyangan masih halus bukan mengalir deras, kulit helai
masih bisa sedikit tumpang tindih permukaan badan walau pusat segmen tidak
pernah masuk torso, ujung rambut rata katalog tetap ada.

Bukti acuan: `avatar/cewek/rapier-hair-kota/` video v2 kaki benar
`valent57-moon-jalan-kota-v2-kaki-benar.mp4` 360x640, 24 fps, 240 frame,
10,000 detik, lembar kota dan lembar zoom kaki kepala di folder sama.
Nama berkas video hasil perbaikan wajib baru, jangan menimpa nama lama, supaya
aplikasi Ariq tidak memutar salinan lama yang masih kebalik.

## 5. Kegagalan yang dilarang

- Pasang rambut saja lalu menyatakan fit tanpa coba per kepala.
- Kepala diturunkan kurang dari tumpang tindih kerah, lalu dilapor tidak
  terbang tanpa zoom leher.
- `computeVertexNormals()` pada karakter, kepala berfaset, pita bayangan di
  wajah.
- Rapier tanpa collider badan, atau mensimulasikan cap yang menyatu dengan
  kepala sampai wajah robek.
- Sudut lutut positif pada karakter menghadap -Z, kaki kebalik pantat di depan.
- Mengirim video perbaikan dengan nama berkas yang sama seperti video salah.
- Commit atau push tanpa perintah Ariq.
