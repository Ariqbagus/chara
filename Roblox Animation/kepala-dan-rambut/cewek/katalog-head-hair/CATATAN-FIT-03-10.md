# Catatan fit head+hair katalog pilihan Ariq (3 dan 10)

Ditarik 16 Des 2026 lewat 3DRBXMT `api/v2/item?id=<id>&format=gltf`, tanpa cookie.
Pilihan Ariq dari lembar katalog head+hair: nomor 3 dan 10, commit atas perintahnya.

## 3. Cute Anime Girl Hair w/ Moon Clips (White&Black) - ID 101853462345863

- Berkas: `03-moon-clips/03-moon-clips-fixed.glb` (598.948 byte), lembar `lembar-03-moon-clips.png`.
- Satu primitive, satu tekstur 1024x1024, alpha tekstur penuh 255: wajah sudah menyatu
  di tekstur dan opak, tidak ada material wajah terpisah, tidak perlu bake wajah.
- Kepala, wajah anime mata besar, dan rambut putih panjang bergelombang jadi satu mesh,
  ada jepit bulan di sisi kepala. Rambut turun jauh melewati dagu, bawahnya rata terpotong,
  leher tidak kelihatan tertutup rambut.
- Ukuran bbox: 2,162 x 3,585 x 2,884.

## 10. Wavy Half Up Pigtails Girl Hair & Cute Blush Face - ID 90233082744501

- Berkas: `10-wavy-half-up-pigtails/10-wavy-half-up-pigtails-fixed.glb` (350.344 byte),
  lembar `lembar-10-wavy-half-up-pigtails.png`.
- Satu primitive, satu tekstur 1024x1024, alpha tekstur penuh 255: wajah mata merem
  senyum plus blush sudah menyatu di tekstur dan opak, tidak perlu bake wajah.
- Kepala, wajah, rambut coklat muda panjang, dan pita besar di belakang jadi satu mesh.
  Rambut turun jauh melewati dagu, bawahnya rata terpotong, leher tidak kelihatan.
- Ukuran bbox: 2,246 x 3,408 x 2,912.

## Catatan fit ke karakter kita

- Orientasi ekspor katalog beda dari avatar utuh: wajah kedua item menghadap +X,
  sedangkan avatar kita menghadap -Z. Saat dipasang wajib diputar -90 derajat di sumbu Y
  dulu, kalau tidak wajahnya menyamping. Terbukti di render: sudut 90 yang menampilkan wajah.
- Ukuran mentahnya jauh lebih besar dari kepala+rambut Rereeeajaaa2
  (kepala 1,19 x 1,20 x 1,20; rambut 1,82 x 2,02 x 1,93).
  Sesudah diputar, lebar kedua item sekitar 2,9 melawan lebar rambut Rereee 1,82,
  jadi skala awal yang masuk akal sekitar 0,63 supaya lebarnya sekelas;
  tingginya lalu sekitar 2,2, dekat tinggi rambut Rereee 2,02.
- Karena kepala dan rambut satu mesh, tidak bisa ganti rambut saja atau kepala saja;
  pasangan ini dipasang utuh, sesuai rumus kepala plus rambut dari sumber yang sama.
- Belum dicoba pasang ke badan mana pun; angka skala di atas hitungan bbox,
  bukti fit baru sesudah render di badan pilihan Ariq.
