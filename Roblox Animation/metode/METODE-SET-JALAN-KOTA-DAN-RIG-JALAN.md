# Metode Set Jalan Kota dan Rig Jalan

Ditetapkan dari hasil yang disetujui Ariq pada 16 Desember 2026: frame set jalan
kota dan video karakter Dark kepala Rereee berjalan 10 detik. Dokumen ini adalah
patokan wajib untuk video berikutnya. Tujuannya supaya kegagalan video 1 menit
sebelumnya tidak terulang: karakter kaku, badan dilompat-lompatkan, background
asal, rumah kotak, dan awan telur.

## 1. Urutan kerja wajib

1. Bangun dan nilai satu frame diam set-nya dulu sebelum render video.
2. Rig satu karakter sampai benar-benar melangkah sebelum menambah karakter.
3. Render video pendek sebagai bukti, lihat frame awal, tengah, dan akhir sendiri.
4. Verifikasi berkas dengan ffprobe: resolusi, fps, jumlah frame, dan durasi.
5. Laporkan waktu render terpisah dari durasi video.
6. Jangan commit sebelum Ariq memerintahkan commit.

Satu frame yang bagus belum membuktikan animasi bagus. Video hanya boleh
dilanjutkan bila kaki melangkah, background terbaca, dan kamera tidak menembus
benda.

## 2. Set jalan kota

Sumber acuan:

- `set-jalan-kota/index.html` dan `set-jalan-kota/frame.png`
- `video-jalan-kota/index.html`
- `video-jalan-kota/video-jalan-kota-10s-360x640-24fps.mp4`
- `video-jalan-orbit/index.html` untuk bukti rig dan kamera orbit

### Proporsi

- Skala semua benda dihitung dari tinggi karakter, bukan ditebak per benda.
- Pintu, lantai toko, jendela, tiang lampu, pohon, dan lebar jalan harus masuk
  akal terhadap badan karakter.
- Set acuan memakai jalan aspal bergaris, zebra cross, trotoar berubin dan curb
  di dua sisi, toko dua sampai tiga lantai, etalase, pintu, awning, papan nama,
  tiang lampu berderet, pohon di lubang trotoar, planter, bangku, peti, rambu
  penyeberangan, dan gedung penutup di ujung jalan.
- Vista tidak boleh kosong. Ujung jalan ditutup gedung atau skyline supaya
  horizon tidak terbuka tanpa alasan.
- Benda foreground, karakter, dan background harus berlapis. Benda jauh lebih
  kecil dan lebih pudar oleh kabut.

### Cahaya, bayangan, dan material

- Satu matahari hangat sebagai cahaya utama. Pada sumber acuan:
  `DirectionalLight 0xffe3b8`, intensitas `2.9`.
- Hemisphere light `0xcfe4ff / 0x8a7a63`, intensitas `0.95`, untuk ambient langit
  dan pantulan tanah.
- Fill dingin `0xbcd4f2`, intensitas `0.55`, hanya mengangkat sisi gelap. Fill
  tidak boleh membuat cahaya terasa datang dari semua arah.
- Bayangan memakai `PCFSoftShadowMap`, shadow map `2048 x 2048`, bias
  `-0.0004`, normal bias `0.03`.
- Arah bayangan karakter, pohon, lampu, dan bangunan harus konsisten. Pada
  video berjalan, matahari dan fill mengikuti karakter dengan arah relatif yang
  sama seperti frame acuan.
- Material lingkungan matte: roughness sekitar `0.92` sampai `0.97`, metalness
  `0`. Aspal `0.97`, trotoar `0.95`, fasad `0.94`.
- Material karakter roughness `0.9`, metalness `0`, opak, depthWrite aktif.
- Langit gradasi dan fog `0xc7d9ea` dari jarak `62` sampai `185` memberi
  kedalaman. Fog tidak boleh menelan karakter atau toko dekat.

Gaya hasil acuan adalah stylized low-poly yang proporsi, cahaya, dan
kedalamannya benar. Jangan mengklaimnya fotorealistik.

## 3. Rig jalan

Rig acuan adalah skinning halus per vertex pada GLB utuh, bukan menggerakkan
seluruh badan sebagai satu benda kaku.

### Koordinat dan pivot karakter acuan

Untuk `Dark001S-rereee-head-no-tail.glb`:

- Koordinat GLB: kaki sekitar `y=-3.20`, rambut sampai `y=3.07`, pusat `z`
  sekitar `-0.88`, wajah menghadap `-Z`.
- Geser vertex dengan `YS=3.20` dan `ZS=0.88` supaya kaki di `y=0` dan pusat
  badan di `z=0`.
- Pivot sesudah digeser:
  - badan atas `(0, 2.45, 0)`
  - lengan kiri `(-0.72, 4.05, 0)`, kanan `(0.72, 4.05, 0)`
  - pinggul kaki kiri `(-0.42, 2.35, 0)`, kanan `(0.42, 2.35, 0)`
  - lutut kiri `(-0.42, 1.15, 0)`, kanan `(0.42, 1.15, 0)`
- Bobot vertex di-blend halus di sekitar pinggul, lutut, bahu, dan lengan.
  Jangan memakai potongan keras yang membuat mesh robek atau lipatan tajam.

Untuk karakter lain, ukur ulang bbox, arah depan, pinggul, lutut, dan bahu.
Jangan menyalin pivot Dark membabi buta.

### Rumus langkah anti-meluncur

Parameter acuan:

- amplitudo ayun pinggul `A = 0.28` radian
- periode satu siklus penuh `T = 1.0` detik
- panjang kaki efektif `LEG = 2.35`
- panjang satu langkah `2 * LEG * sin(A)`
- dua langkah per siklus, jadi kecepatan badan:

```text
SPEED = (2 * (2 * LEG * sin(A))) / T = 2.60 satuan/detik
```

Fase satu kaki `p` dalam siklus:

```text
stance, p < 0.5:
  hipAngle = A * (1 - 4p)
  kneeAngle = -0.06

swing, p >= 0.5, s = (p - 0.5) * 2:
  hipAngle = -A * cos(pi * s)
  kneeAngle = -(0.06 + 0.85 * sin(pi * s))
```

### Koreksi tanda lutut, wajib, 16 Desember 2026

Karakter kita menghadap `-Z`, pantat di `+Z`. Sudut lutut positif pada sumbu X
menendang betis ke depan `-Z`: lutut menekuk terbalik seperti burung, telapak
menghadap kamera, dan badan bawah terbaca pantat di depan. Itu yang Ariq lihat
dan tolak: "kakinya kebalik, pantatnya di depan".

Lutut manusia melipat betis ke belakang `+Z`, tumit menuju pantat. Karena itu
untuk karakter menghadap `-Z` sudut lutut WAJIB negatif seperti rumus di atas:
stance `-0.06`, swing `-(0.06 + 0.85 * sin(pi * s))`. Versi awal dokumen ini
menulis positif dan itu salah, termasuk video Dark sebelumnya yang memakainya.

Verifikasi wajib sebelum melapor:

1. Render profil samping. Dada dan wajah di sisi arah jalan, pantat dan rambut
   panjang di belakang, betis ayun melipat ke belakang, kaki tumpu tegak.
2. Dari depan betis ayun tersembunyi di belakang paha, bukan menendang kamera.
3. Bila telapak kaki menghadap kamera atau pantat terbaca di depan, tanda
   lututnya salah, jangan dilapor sebagai selesai.

Mesh kaki avatar utuh sendiri tidak terbalik; yang salah tanda sudutnya. Jangan
memutar mesh kaki untuk menambal tanda yang salah.

Kaki lain memakai fase `p + 0.5`.

Alasan tidak meluncur: selama stance, sudut pinggul bergerak linear dari depan
ke belakang. Kecepatan kaki terhadap badan dibuat sama besar dan berlawanan arah
dengan kecepatan badan terhadap tanah. Selama swing, kaki kembali ke depan
dengan tekuk lutut supaya tidak menyeret tanah.

Gerak pendukung acuan:

- bob badan `0.045 * abs(sin(2*pi*phase))`
- sway `0.04 * sin(2*pi*phase)`
- yaw `0.07 * sin(2*pi*phase)`
- lengan berayun berlawanan dengan kaki sesisi, amplitudo sekitar
  `-0.55 * hipAngle` sesisi
- paha ikut sebagian bob, betis adalah matriks paha dikali rotasi lutut

Jangan mengubah kecepatan badan tanpa menghitung ulang dari panjang langkah.
Jangan mempercepat video dengan menggeser root saja, karena itu membuat kaki
meluncur.

## 4. Kamera

### Video jalan kota

- Kamera tracking mundur di depan karakter sambil arc dari depan-kiri ke
  depan-kanan.
- Sudut arc acuan `-0.30` sampai `+0.30` radian dengan easing halus.
- Jarak dolly-in pelan dari `14.0` ke `12.6`.
- Tinggi kamera turun pelan dari `5.2` ke `4.6`.
- Kamera menatap sekitar `y=3.05` pada karakter.
- Jalur kamera tetap di atas jalan dan bebas dari bangunan, pohon, dan tiang
  lampu. Periksa frame awal, tengah, dan akhir untuk tabrakan dan potongan badan.

### Video orbit

- Satu orbit penuh 360 derajat dalam 10 detik.
- Jarak acuan `12.6`, tinggi `4.0`, tatapan `y=2.95` pada karakter.
- Orbit hanya dipakai bila karakter dan tanah tetap terbaca dari semua sisi.
  Punggung ke kamera bukan pengganti animasi jalan.

## 5. Render dan verifikasi

- Bukti acuan: `360x640`, `24 fps`, `240 frame`, durasi `10.000 detik`.
- Frame set acuan: `720x1280`.
- Render frame demi frame dengan waktu eksplisit `setTime(i / 24)`, jangan
  bergantung pada jam dinding browser.
- Encode H.264 dan verifikasi dengan ffprobe.
- Sebutkan waktu render dan encode terpisah dari durasi hasil.
- Lihat contact sheet atau frame pilihan sendiri sebelum melapor. Nama cacat
  yang terlihat, jangan menyatakan bagus hanya karena proses selesai.

## 6. Kegagalan yang dilarang

- Badan kaku digeser, diputar, atau dilompat-lompatkan sebagai pengganti jalan.
- Kaki tidak melangkah, lutut tidak menekuk, atau kaki meluncur di tanah.
- Sudut lutut positif pada karakter menghadap `-Z` sehingga kaki kebalik dan
  pantat terbaca di depan.
- Kepala melayang di atas kerah, atau kepala kasar berfaset karena normal
  halus dibuang. Lihat `METODE-KEPALA-RAMBUT-KATALOG-DAN-RAPIER.md`.
- Tiga karakter sekaligus sebelum satu karakter terbukti bisa jalan.
- Background asal: rumah kotak tanpa proporsi, awan telur, horizon kosong,
  benda raksasa, cahaya rata, dan bayangan tidak konsisten.
- Kamera menembus dinding, pohon, atau tiang; karakter kepotong tanpa alasan.
- Mengklaim realistis atau fotorealistik untuk hasil low-poly.
- Melapor selesai tanpa melihat frame dan tanpa verifikasi ffprobe.
- Commit atau push tanpa perintah Ariq.

## 7. Struktur folder

```text
Roblox Animation/
├── avatar/
│   ├── cewek/
│   └── cowok/
├── kepala-dan-rambut/
│   ├── cewek/
│   └── cowok/
└── metode/
    ├── METODE-SET-JALAN-KOTA-DAN-RIG-JALAN.md
    ├── set-jalan-kota/
    ├── video-jalan-kota/
    ├── video-jalan-orbit/
    └── render/
```

Avatar utuh masuk `avatar`, kepala dan rambut saja masuk `kepala-dan-rambut`,
dokumen, scene, skrip, dan bukti metode masuk `metode`. Karakter cewek dan
cowok dipisah di folder avatar serta kepala-dan-rambut.
