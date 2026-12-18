# Peta Level Masalah · Bisa Academy

Alat belajar interaktif untuk membedakan masalah operasional, manajerial, dan strategis. Akan di-deploy sebagai bagian dari Bisa Academy (bisa-academy.site.je).

## Asal-usul

Berawal dari video Hasan Askari "Kenapa Banyak Direktur Di Indonesia Digaji Terlalu Mahal": banyak pemimpin puncak masih mengurus masalah level manajer. Video memberi daftar contoh per level dan empat variabel (dampak bisnis, luas dampak, implikasi jangka panjang, risiko strategis), tapi tanpa parameter yang bisa dipertanggungjawabkan secara teori. Proyek ini mengisi celah itu.

Pemilik proyek memegang tiga prinsip sintesis: less is more, Pareto, first principles. Tidak boleh oversimplifikasi, tapi parameter harus universal. Kerangka juga harus membantu mengembalikan orang ke jalurnya (bukan hanya klasifikasi).

## Kerangka

Lihat `.claude/skills/problem-level-mapping/SKILL.md`. Ringkasnya: tiga parameter (Horizon, Batas, Reversibilitas), level = skor tertinggi, filter sistem untuk masalah berulang, tindakan Delegasikan/Pegang/Eskalasikan dibandingkan level penanya, dan task-relevant maturity untuk seberapa lepas delegasinya.

## Struktur

- `data/cases.json`: 242 kasus. Field: `ind` industri, `size` (UMKM/Menengah/Korporasi), `asker`, `al` level penanya (0/1/2), `q` skenario, `h`/`b`/`r` skor 0-2, `rep` berulang (0/1), `trap`, `why`. `id`, `lvl`, `verdict` dihitung otomatis.
- `src/template.html`: halaman (tab Kerangka, Latihan, Audit Diri, Rekap). Data disisipkan di placeholder `/*__DATA__*/[]`.
- `scripts/build.py`: hitung ulang id/lvl/verdict, lalu tulis `dist/index.html`.
- `dist/index.html`: hasil build, satu file mandiri, siap deploy.

- `REVIEW.md`: catatan tinjauan kunci jawaban dan daftar kasus yang masih zona abu-abu.

Jalankan `python3 scripts/build.py` setiap kali data atau template berubah. Kasus baru ditambahkan di akhir daftar supaya ID lama (dan riwayat latihan peserta) tidak bergeser.

## Catatan

- Kunci jawaban ditulis oleh Claude dan sudah ditinjau ulang sekali (lihat `REVIEW.md`); kasus zona abu-abu yang tersisa (#75, #96, #122, #140) perlu keputusan pemilik.
- Distribusi saat ini: 108 strategis, 84 manajerial, 50 operasional; tindakan 89 Delegasikan, 86 Eskalasikan, 67 Pegang. Ukuran: 174 Menengah, 36 UMKM, 32 Korporasi.
- Semua warna ada di blok `:root` paling atas template (`--brand`, `--brand-soft`, `--on-brand`, `--op`, `--man`, `--str`, dan varian `-soft`/`-ink`). Tidak ada warna hard-coded di luar blok itu, kecuali teks putih di dalam batang ringkasan audit.
- Riwayat latihan (`plm-history-v1`) dan data audit diri (`plm-audit-v1`) disimpan di localStorage browser peserta; belum ada akun atau leaderboard.
- Audit Diri: peserta memilih levelnya, memasukkan masalah + jam per minggu, menilai h/b/r, menandai berulang (internal/eksternal) dan kematangan penerima delegasi. Halaman menghitung level, tindakan, saran (filter sistem + TRM), proporsi waktu di bawah/sesuai/di atas level, dan maksimal tiga tindakan. Bisa disalin sebagai teks atau dicetak.
- Bahasa konten: Indonesia.

## Ide lanjutan

- Isi warna brand Bisa Academy yang sebenarnya di blok `:root`.
- Putuskan kasus zona abu-abu di `REVIEW.md`; tambah kasus dari pengalaman nyata.
- Simpan progres per akun jika Bisa Academy punya backend.
