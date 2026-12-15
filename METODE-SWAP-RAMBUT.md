# Metode pemasangan berbagai rambut ke karakter Rereeeajaaa2

Terbukti jalan 15 Des 2026. Enam rambut UGC terpasang bergantian ke karakter yang sama, render Three.js satu frame tiap rambut, hasil di `lembar-swap-rambut-rereeeajaaa2.png`. Metode baju/outfit belum termasuk, menyusul.

## Bahan

- Karakter: `candidates/3-blackhair-widepants-Rereeeajaaa2.glb`, avatar utuh ditarik lewat 3DRBXMT `getrbx3d.qzz.io/api/v2/avatar?user=<username>&format=gltf` (ZIP OBJ+MTL+tekstur, konversi ke GLB biner pakai `render/obj2glb.py`), tanpa cookie.
- Rambut: enam GLB di `hair/`, ditarik dari katalog lewat endpoint browse dan edge 3DRBXMT format gltf, konversi sama, koordinat dipusatkan.
- Render: `render/swap.html` plus `render/shoot-swap.mjs`, Three.js lokal di `render/three.module.js`, chrome-headless-shell.

## Kunci metode

1. GLB avatar utuh bukan satu mesh yang tidak bisa diapa-apakan. Isinya 10 primitive terpisah, GLTFLoader membuat satu Mesh per primitive sesuai urutan primitive. Rambut asli karakter ini primitive 5. Sembunyikan mesh itu saja (`hide=5`), kepala botak bersih, wajah, baju, dan choker tetap utuh.
2. Tekstur wajah adalah decal transparan: pink blush jenuh tapi alpha tipis. Render yang mengabaikan alpha bikin lingkaran merah solid. Komposit semua tekstur di atas putih sebelum render, persis cara Roblox menampilkannya, blush kembali lembut bergradasi. Exposure 1,0.
3. Arah depan beda sumbu: depan rambut katalog menghadap -X, depan karakter menghadap -Z. Rambut diputar `ry=-90` derajat supaya sejajar. Pengecualian terbukti: braided arah depannya beda dari lima lainnya, render pertama terbalik menutup wajah, perlu rotasi berbeda.
4. Penempatan rambut: bungkus rambut dalam Group, putar dan skala dulu, hitung bounding box, lalu geser supaya pusat bbox rambut di pusat kepala (x=0, z=-0,12) dan puncak bbox di `top=105,1` (puncak kepala karakter 104,777, kaki sekitar 100,06). Parameter `dx`, `dz`, `s`, `top`, `ry` di query string `swap.html` untuk koreksi per rambut.
5. Kamera dan lampu sama untuk semua swap supaya perbandingan adil: vertikal 540x960, latar gradasi gelap, alas lingkaran, warm key dan cool fill, sudut kamera parameter `a`, close-up kepala parameter `close=1`.

## Hasil per rambut (15 Des 2026)

1. Twin tails: nempel bersih, ujung side-lock menyentuh bahu, dari samping tails sedikit menembus lengan.
2. Long wavy: paling sekelas rambut asli, poni rendah menutup sebagian mata, untaian menimpa torso sampai tangan.
3. Ponytail: dari depan paling bersih, ekor sembunyi di belakang badan.
4. Bob: nempel paling rapi, tanpa clipping berarti.
5. Hime cut: poni paling rendah, mata hampir tertutup, untaian menimpa rok dan celana.
6. Braided: kepang jatuh di depan bahu, terbaca jelas, perlu rotasi berbeda (lihat kunci 3).

## Batas

- Pose statis bawaan GLB, tanpa fisika, jadi rambut panjang bisa menembus bahu, lengan, dan torso.
- Badan belum dipecah dan di-rig per anggota badan untuk animasi. Yang terbukti baru primitive rambut bisa disembunyikan dan diganti.
- Swap outfit (baju, celana, sepatu) belum terbukti semudah rambut: itemnya layered clothing berbentuk badan kosong. GLB outfit sudah ditarik di `outfit/`, pemasangannya menyusul.
