# Metode cage, urutan lapisan, dan ARAP

Ditetapkan dari bukti 16 Des 2026. Di Roblox asli baju layered clothing auto fit karena itemnya membawa tulang, skin weight, dan cage. GLB dari getrbx3d adalah hasil beku satu pose tanpa tulang dan tanpa cage, jadi baju katalog jadi kulit kosong. Berkas mentah layered clothing yang terbuka, contoh jaket denim 8516609675 dengan 11 tulang dan cage asli, bisa di-fit ulang di luar Roblox. Item katalog baru seperti Lightning McQueen Top 140121548384048 berkas mentahnya terkunci, assetdelivery membalas 401, jadi metode ini hanya jalan untuk item yang berkas mentahnya terbuka.

## Bukti dasar cage auto-fit

Cage referensi jaket, 2.252 vertex, dipetakan ke permukaan badan target, lalu tiap vertex jaket dibawa deformasi cage dengan ketebalan baju dipertahankan. Fit dihitung ulang dari cage referensi untuk tiap badan, bukan hasil fit satu badan yang di-scale ke badan lain.

- Dua badan, lembar-cage-dua-badan.png: jaket yang sama di badan chibi pendek lebar dan badan tinggi CHAYANUII. Ukuran jaket di badan tinggi lebar 2,73 dan tinggi 2,05, di chibi lebar 3,33 dan tinggi 1,27. Waktu tangan naik lengan baju ikut naik dan menekuk di siku di dua badan.
- Badan Rereeeajaaa2, lembar-cage-rereee.png: jaket di-fit ke badan utuh Rereeeajaaa2-fixed, lebar 2,57, tinggi 1,78, kedalaman 0,98. Tidak ada palang torso putih, bahu dan siku nyambung, tangan naik lengan baju ikut.
- Skrip: render/cage-fit-dua.py, render/cage-fit-rereee.py, render/cage-dua-badan.html, render/cage-rereee.html.

## Metode 1: urutan lapisan

Rumusan Ariq 16 Des 2026: celana mengikuti mesh, baju mengikuti mesh plus celana.

Mesh bawaan avatar adalah dasar, bukan lapisan baju. Baju mengikuti bentuk mesh tapi berada di luar permukaannya sejauh ketebalan lapisan, seperti cat tebal di dinding. Kalau baju ditaruh persis di permukaan mesh yang sama, dua permukaan berimpit dan saling tembus. Tiap lapisan di-fit ke permukaan gabungan semua lapisan di bawahnya.

Bukti pertama, lembar-cage-rereee-layer.png: jaket denim di-fit ke permukaan gabungan badan plus top putih Rereee, diukur per ketinggian, ditambah offset lapisan 0,07. Top tidak dikecilkan lagi. Salib putih sempit di dada hilang, top terlihat sebagai top beneran di bukaan jaket lengkap dengan tali silang di perut, juga waktu tangan naik. Skrip: render/cage-fit-rereee-layer.py, render/cage-rereee-layer.html.

## Metode 2: ARAP, jaga bentuk kain

Deformasi cage mentah menarik vertex sejauh cage berubah, tekstur melar di lengan dan punggung. Obatnya as-rigid-as-possible: tiap potongan kecil kain berusaha tetap kaku seperti aslinya, hanya berputar dan bergeser mengikuti badan.

Cara terbukti, render/cage-arap-rereee.py: ARAP local-global dengan bobot cotangent, seam di-weld dulu, 952 vertex terpakai jadi 740 node, 392 di antaranya duplikat seam. Cage fit memperbesar jaket sekitar 2x luasnya, jadi rest garment diselaraskan dulu dengan satu skala seragam 1,35, baru ARAP melawan regangan lokal di sekitar ukuran itu. Anchor ke hasil cage: torso longgar 0,5, lengan ketat 5,0 supaya lengan jaket tidak menyusut menembus lengan baju di bawahnya. Anchor longgar merata dicoba dan ditolak karena bercak hitam besar muncul di lengan samping.

Angka distorsi per segitiga lawan mesh rest, sebelum ke sesudah, metrik lengkap di rig/denim-jacket/arap-metrics.json, lembar lembar-cage-rereee-arap.png:

- Keseluruhan: anisotropi median 1,50 ke 1,36, p90 2,61 ke 2,29. Log-strain median 0,430 ke 0,313, turun 27 persen. Rentang luas p10 sampai p90 menyempit dari 0,96-2,86 ke 1,20-2,56.
- Punggung: anisotropi median 1,33 ke 1,20, log-strain 0,380 ke 0,299, rentang luas 0,78-1,90 ke 1,04-1,75.
- Depan: anisotropi median 1,32 ke 1,21, log-strain 0,353 ke 0,220.
- Lengan: anisotropi median 2,01 ke 1,89, log-strain 0,550 ke 0,494. Lengan tetap wilayah paling melar karena anchor-nya sengaja diketatkan demi tidak nembus.
- Deviasi dari target cage RMS 0,057, maksimum 0,30 di bahu. Jaket bergeser sedikit dari permukaan badan demi menjaga bentuk kain.

Perbaikan visualnya halus, pola denim punggung masih terlihat melar walau angkanya turun, karena tekstur aslinya sendiri pola besar.

## Metode 3: urutan lapisan penuh

Urutan lengkapnya: mesh jadi dasar, celana mengikuti mesh, baju mengikuti mesh plus celana, jaket mengikuti mesh plus celana plus baju. Tiap lapisan dengan jarak ketebalannya sendiri.

Bukti, lembar-cage-rereee-layerorder.png, render/cage-rereee-layerorder.html:

1. Mesh Rereee jadi dasar: kepala, rambut, lengan dan tangan asli, top putih.
2. Celana mengikuti mesh: celana putih baggy dua kaki mengikuti sumbu kaki mesh, offset lapisan 1,05 dari sumbu tiap kaki. Celana kotak dan rok hitam bawaan dibuang dari render, dua kaki terpisah jelas, ada lipatan kain.
3. Baju mengikuti mesh plus celana: top putih diberi offset 1,03 di luar permukaan gabungan, pinggangnya bertemu pinggang celana tanpa celah.
4. Jaket mengikuti mesh plus celana plus baju: jaket denim hasil cage-layer dan ARAP dari metode 1 dan 2, lapisan terluar, bukaan depan mengikuti top putih, tangan naik lengan jaket ikut naik.

Manset hitam sisa lengan baju bawaan dibuang, tangan cakar asli utuh. Sambungan pinggang bersih dari samping dan belakang, hem jaket berhenti tepat di atas pinggang celana.

## Batas yang diketahui

- Solver resmi Roblox tidak diterbitkan. Metode ini meniru konsep WrapLayer, bukan solver resminya.
- Item katalog baru berkas mentahnya terkunci 401, contoh top McQueen. Untuk item itu jalannya avatar utuh yang memakainya.
- Tekstur denim masih melar, ARAP memperbaikinya secara angka, visualnya halus.
- Di bukti urutan penuh masih ada pita denim sempit antara top dan pinggang celana, bintik hitam kecil di lengan jaket dari samping, stance celana lebar bentuk A, sepatu tertutup ujung celana.

## Aturan pakai

- Fit ulang dari cage referensi untuk tiap badan, jangan scale hasil fit badan lain.
- Urutan lapisan selalu dari bawah: celana ke mesh, baju ke mesh plus celana, jaket ke mesh plus celana plus baju.
- ARAP sesudah cage-layer, anchor lengan ketat, torso longgar.
- Bukti sahnya gambar yang dilihat sendiri, depan samping belakang dan tangan naik, bukan angka saja.
