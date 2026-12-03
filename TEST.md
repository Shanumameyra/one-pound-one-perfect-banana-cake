# TEST — u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5

Entry: resep lengkap banana cake klasik 1 pon tiap bahan (995 karakter).

Tes lokal (3 Des 2026 ~11:15 WIB, python3 main.py, 3 run):
- Output: /output/entry.txt, 995 karakter / 995 byte (gate: 1–1000) — LOLOS
- Bukan hanya spasi; UTF-8, ASCII murni — LOLOS
- Deterministik: run 1 == run 2 == run 3 byte-identik
  (sha256 f09ef42d488139974bd95bf8ace808a0155d55f9853f6081a41657584b4ccee3) — LOLOS
- Offline: tanpa input, network, atau randomness — LOLOS
- Kelengkapan (kriteria judge #1): 1 lb (454 g) tiap bahan — flour, soft butter,
  caster sugar, eggs, very ripe bananas — semua dalam pon DAN gram — LOLOS
- Kejelasan pemula (kriteria #2): 5 langkah bernomor, suhu oven 170 C (325 F),
  loyang 23 cm (9 in), waktu 5 min / 60-70 min / 10 min, tanda matang skewer — LOLOS
- Kelezatan (kriteria #3): "Golden and caramel-scented, tender crumb,
  crackled sugar top" — LOLOS
- Variasi (kriteria #4): chocolate swirl vs spiced walnut — 2 ide, genuinely
  berbeda — LOLOS
- Tips (kriteria #5): moist crumb (pisang kulit hitam), even rise (kocok 5 min
  penuh, udara terperangkap), banana flavour (lumatkan hampir cair) — LOLOS
- Tidak ada local grade dari kit (scorer tetap di server; RULES.txt: "There is no
  local grade of this competition: the server grades every entry").

- Re-verifikasi resume 3 Des 2026 ~11:55 WIB (sesi builder pengganti
  3522d44c): main.py ditulis ulang dari brief via write-tool (2 pesan)
  di sesi ini; 3 run python3 main.py → /output/entry.txt 995 karakter /
  995 byte, sha256 f09ef42d488139974bd95bf8ace808a0155d55f9853f6081a41657584b4ccee3
  identik di semua run — LOLOS.
