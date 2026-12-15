# Metode kerangka outfit

Ide Ariq, 16 Des 2026: outfit tidak ditimpa ke badan avatar, karena badan di bawah baju jadi sumber tembus. Susunannya kerangka tulang saja, baju celana sepatu sebagai kulitnya, kepala dan rambut di atasnya.

## Susunan

- Kerangka R15 dari proporsi avatar sumber. Contoh terbukti dari Rereeeajaaa2: kaki y -2,44, puncak kepala 2,28, depan -Z. Tulang: hips, spine, chest, head, shoulder/elbow/wrist kiri-kanan, hip/knee/ankle kiri-kanan. Posisi sendi persisnya ada di render/kerangka-outfit.html, daftar BONES.
- Badan avatar dibuang semua. Yang dipertahankan hanya kepala, rambut, dan aksesori leher dari berkas avatar utuh yang wajahnya sudah dipanggang opak, contoh candidates/Rereeeajaaa2-fixed.glb.
- Item baju, celana, sepatu dipasang ke kerangka dan di-skinning per wilayah ke tulang: torso ke spine/chest, lengan ke shoulder/elbow/wrist dengan bobot halus smoothstep, celana ke hip/knee/ankle, sepatu ke ankle. Rumus bobotnya ada di fungsi weightsFor pada skrip yang sama.
- Pengisi kecil hanya di sambungan yang terlihat: leher, pergelangan, tangan di ujung manset. Pinggang tidak perlu pengisi bila baju dan celana tumpang tindih.

## Hasil terbukti

Render lima pose di lembar-kerangka-outfit.png: depan, samping, belakang bersih tanpa badan tembus, tangan naik sleeve mengikuti tanpa celah bahu, pose jalan mengikuti tulang.

## Batas yang diketahui

- Lubang bawah celana terlihat kosong saat pose jalan karena tidak ada kaki di dalamnya. Pengisi kaki pernah dicoba dan menembus celana dari belakang, jadi dicabut. Perlu pengisi kaki yang lebih ramping dari celana.
- Tangan masih bola polos, sebagian tertelan manset balon.
- Leher pengisi tampil sebagai silinder putih.
- Kombinasi item pada bukti pertama dinilai Ariq tidak cocok: baju crop, celana kepanjangan, sepatu tidak cocok. Metodenya yang disimpan, kombinasinya bukan patokan.

## Aturan pakai

- Item outfit dipasang ke kerangka, bukan ditimpa ke badan utuh.
- Kepala dan rambut dari avatar utuh, wajah dipanggang opak di berkas lebih dulu supaya renderer mana pun benar.
- Bukti sahnya pose bergerak, bukan satu frame istirahat.
