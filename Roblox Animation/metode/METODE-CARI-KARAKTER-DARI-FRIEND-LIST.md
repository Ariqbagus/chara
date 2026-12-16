# Metode Cari Karakter dari Friend List

Ditetapkan Ariq pada 16 Desember 2026, sesudah mencari karakter dari friend
list Verara. Kata Ariq: ia suka metode mencari begini, daripada menunggu Muse
mencari sendiri yang lama sekali. Metode ini adalah bawaan untuk pencarian
karakter berikutnya.

Inti metodenya: Ariq yang menentukan lingkaran referensinya, Muse yang
menyaringnya dengan cepat, Ariq yang memilih, baru Muse menarik yang dipilih.
Muse tidak mencari sendiri secara massal tanpa referensi dari Ariq.

## 1. Urutan kerja wajib

1. Ariq memberi akun atau grup referensi, misalnya tautan profil, username,
   tautan grup, atau screenshot akun yang gayanya ia mau.
2. Muse membuka friend list akun itu, atau daftar member grup itu.
3. Muse mengunjungi tiap akun satu persatu lewat thumbnail avatarnya.
4. Muse mengklasifikasikan tiap thumbnail: mesh cocok, dekat, atau bukan.
5. Muse menyerahkan lembar bernomor ke Ariq.
6. Ariq memilih nomornya.
7. Muse menarik GLB avatar utuh hanya untuk nomor pilihan Ariq.
8. Muse memanggang tekstur wajah jadi opak, merender, dan melihat sendiri
   hasilnya sebelum melapor.
9. Muse tidak commit apa pun sebelum Ariq memerintahkan commit.

Urutan ini tidak boleh dibalik. Menarik GLB sebelum Ariq memilih adalah
pemborosan dan membuat tumpukan berkas yang tidak ia minta. Memilihkan untuk
Ariq juga dilarang: selera karakter adalah keputusan Ariq, bukan Muse.

## 2. Membuka friend list atau daftar member

- Friend list dan daftar member grup tidak terbuka dari API publik Roblox
  tanpa login. API publik hanya memberi jumlah teman, jumlah member, dan
  pemilik grup.
- Bila daftarnya terkunci, buka profilnya di browser HP Ariq, tempat ia
  login sebagai dirinya sendiri. Ini sesuai aturan browser akun: yang
  menyentuh akun Ariq memakai browser HP-nya, bukan browser cloud.
- Bila browser HP belum login di web Roblox, berhenti dan minta Ariq login,
  misalnya lewat Log In Cepat dari aplikasi Roblox. Jangan meminta password,
  cookie, atau kode loginnya untuk diketik ke chat.
- Pekerjaan ini baca saja. Jangan mengirim permintaan teman, jangan mengikuti
  akun, jangan bergabung ke grup, dan jangan mengubah apa pun di akun Ariq.
- Catat daftarnya lengkap dengan nomor urut, nama tampilan, dan username.
  Nomor urut ini yang dipakai Ariq untuk memilih, jadi nomornya tidak boleh
  berubah di tengah jalan.

Contoh terbukti 16 Desember 2026: grup Copy Paste milik morycin, nama
tampilan Verara, 622 member. Friend list Verara berisi 70 orang dan baru
terbuka sesudah Ariq login di browser HP-nya lewat Log In Cepat.

## 3. Visit satu persatu lewat thumbnail

- Kunjungi tiap akun lewat thumbnail avatar publiknya. Thumbnail tidak butuh
  login dan jauh lebih cepat daripada menarik GLB.
- Ambil thumbnail semuanya, jangan menyampel sebagian lalu mengklaim sudah
  memeriksa semua. Jumlah yang berhasil diambil dilaporkan apa adanya,
  misalnya 70 dari 70.
- Susun thumbnail jadi lembar kontak bernomor sesuai nomor urut daftar.
  Satu lembar sekitar 20 akun supaya tiap avatar masih terbaca.
- Lihat sendiri semua lembarnya. Klasifikasi tidak boleh dibuat dari nama
  akun, nama tampilan, atau tebakan tanpa melihat gambarnya.
- Kandidat yang cocok dibuatkan lembar zoom tersendiri supaya bentuk torso
  dan kakinya terbaca jelas sebelum Ariq memilih.

Cara ini menggantikan pindai massal ribuan akun yang pernah makan dua jam
untuk delapan potongan badan pada 16 Desember 2026 dini hari. Saring visual
dari thumbnail dulu, tarik hanya yang perlu.

## 4. Klasifikasi mesh

Kriteria mesh yang dicari harus dinyatakan sebelum menyaring, bukan sesudah
melihat hasilnya. Kriteria acuan dari pencarian Verara: torso cewek
hourglass dengan pinggang ramping, kaki kotak lebar raksasa gaya Diva atau
Fashion Doll, seperti Rereee, Dark001S, dan mesh Avatar Copy.

Tiga kelas:

- **Cocok**: bentuk torso dan kaki sesuai kriteria, mesh-nya sama atau
  keluarga yang sama dengan yang dicari.
- **Dekat**: sebagian ciri sesuai tapi tidak persis, misalnya kaki lebar
  tapi torso balok, atau pinggang ramping tapi kaki lebih ramping.
- **Bukan**: di luar kriteria, misalnya cowok, chibi, robot, hewan,
  snowman, militer, atau cewek kaki ramping biasa.

Untuk tiap yang cocok, tulis satu baris alasan visualnya: nomor, username,
nama tampilan, dan ciri yang terlihat. Untuk yang dekat, tulis apa yang
kurang. Yang bukan cukup disebut nomornya.

Kejujuran metode: thumbnail adalah pose avatar saat ini, jadi kelas cocok
adalah dugaan visual kuat dari bentuk torso dan kaki, bukan bukti item
mesh-nya identik persis. Bukti pasti baru ada sesudah GLB atau daftar item
akun itu ditarik. Sampaikan batas ini ke Ariq, jangan mengklaim pasti.

## 5. Ariq memilih nomor

- Serahkan lembar bernomor dan daftar klasifikasinya ke Ariq.
- Ariq membalas dengan nomor pilihan, misalnya deretan nomor saja.
- Nomor pilihan Ariq tidak harus yang kelas cocok. Ia boleh memilih yang
  dekat atau yang bukan, karena ia melihat gayanya, bukan cuma mesh-nya.
  Muse menarik persis nomor yang ia sebut, tanpa menambah atau mengurangi.
- Bila nomornya meragukan atau tidak ada di daftar, tanya satu pertanyaan
  pendek sebelum menarik apa pun.

Contoh terbukti 16 Desember 2026: dari 70 teman Verara, 9 diklasifikasikan
cocok, 19 dekat, 42 bukan. Ariq memilih 15 nomor campuran dari ketiganya.

## 6. Tarik GLB hanya pilihan Ariq

- Tarik avatar utuh tiap pilihan lewat endpoint avatar 3DRBXMT dengan
  username-nya, tanpa cookie. Jangan pernah meminta cookie atau password
  Roblox Ariq, dan jangan memberikannya ke alat pihak ketiga mana pun.
- Konversi hasil unduhan jadi GLB.
- Panggang tekstur wajah jadi opak di dalam GLB: komposit tekstur wajah di
  atas putih, material wajah opak. Tekstur wajah Roblox adalah decal
  transparan; dirender apa adanya hasilnya lingkaran merah atau pink solid.
  Hanya tekstur wajah yang dikomposit, tekstur lain jangan, karena baju
  hitam akan tembus pandang.
- Hati-hati: tekstur wajah bukan selalu berkas tekstur pertama. Cari tekstur
  material wajahnya, jangan mengasumsikan urutan berkas.
- Render tiap karakter depan, samping, belakang, dan 45 derajat, lalu lembar
  gabungan bernomor sesuai nomor pilihan Ariq.
- Lihat sendiri semua lembarnya sebelum melapor. Sebut cacatnya apa adanya,
  misalnya tekstur hilang dari zip sumber, kaki polos menyatu lantai, atau
  leher terbaca silinder terpisah.
- Berkas masuk folder avatar sesuai jenis kelamin karakternya di struktur
  `Roblox Animation/avatar/cewek/` atau `Roblox Animation/avatar/cowok/`.

## 7. Commit hanya atas perintah

- Hasil tarikan, lembar, dan klasifikasinya dibiarkan belum ter-commit
  sampai Ariq bilang commit.
- Ariq boleh memerintahkan commit sebagian saja, misalnya dua dari empat
  karakter. Yang di-commit persis yang ia sebut, sisanya tetap untracked,
  tidak ikut dan tidak dihapus.
- Zip mentah, GLB belum dipanggang wajahnya, dan frame per sudut tidak ikut
  commit kecuali Ariq memintanya. Yang di-commit GLB wajah opak dan lembar
  rendernya.
- Repo tetap lokal, tidak di-push, kecuali Ariq memerintahkan push.

## 8. Yang dilarang

- Mencari karakter sendiri secara massal tanpa akun atau grup referensi dari
  Ariq, lalu membuat Ariq menunggu lama.
- Menarik GLB semua akun di daftar sebelum Ariq memilih nomor.
- Mengklasifikasikan tanpa melihat thumbnail-nya sendiri.
- Mengklaim mesh pasti sama hanya dari thumbnail.
- Memilihkan karakter untuk Ariq atau membuang pilihannya karena kelasnya
  bukan cocok.
- Mengirim permintaan teman, mengikuti akun, atau bergabung ke grup dari
  akun Ariq.
- Meminta cookie, password, atau kode login Roblox Ariq.
- Commit atau push tanpa perintah Ariq.
