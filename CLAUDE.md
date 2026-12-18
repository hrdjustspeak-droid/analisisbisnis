# Peta Level Masalah · Bisa Academy

Alat belajar interaktif untuk membedakan masalah operasional, manajerial, dan strategis. Akan di-deploy sebagai bagian dari Bisa Academy (bisa-academy.site.je).

## Asal-usul

Berawal dari video Hasan Askari "Kenapa Banyak Direktur Di Indonesia Digaji Terlalu Mahal": banyak pemimpin puncak masih mengurus masalah level manajer. Video memberi daftar contoh per level dan empat variabel (dampak bisnis, luas dampak, implikasi jangka panjang, risiko strategis), tapi tanpa parameter yang bisa dipertanggungjawabkan secara teori. Proyek ini mengisi celah itu.

Pemilik proyek memegang tiga prinsip sintesis: less is more, Pareto, first principles. Tidak boleh oversimplifikasi, tapi parameter harus universal. Kerangka juga harus membantu mengembalikan orang ke jalurnya (bukan hanya klasifikasi).

## Kerangka

Lihat `.claude/skills/problem-level-mapping/SKILL.md`. Ringkasnya: tiga parameter (Horizon, Batas, Reversibilitas), level = skor tertinggi, filter sistem untuk masalah berulang, tindakan Delegasikan/Pegang/Eskalasikan dibandingkan level penanya, dan task-relevant maturity untuk seberapa lepas delegasinya.

## Struktur

- `data/cases.json`: 200 kasus. Field: `ind` industri, `size` (UMKM/Menengah/Korporasi), `asker`, `al` level penanya (0/1/2), `q` skenario, `h`/`b`/`r` skor 0-2, `rep` berulang (0/1), `trap`, `why`. `id`, `lvl`, `verdict` dihitung otomatis.
- `src/template.html`: halaman (tab Kerangka, Latihan, Rekap). Data disisipkan di placeholder `/*__DATA__*/[]`.
- `scripts/build.py`: hitung ulang id/lvl/verdict, lalu tulis `dist/index.html`.
- `dist/index.html`: hasil build, satu file mandiri, siap deploy.

Jalankan `python3 scripts/build.py` setiap kali data atau template berubah.

## Catatan

- Kunci jawaban ditulis oleh Claude; beberapa kasus di zona abu-abu (misalnya #146 wedding organizer 15%, #122 transparansi gaji) perlu ditinjau pemilik.
- Distribusi saat ini: 91 strategis, 68 manajerial, 41 operasional; tindakan 81 Delegasikan, 77 Eskalasikan, 42 Pegang.
- Warna belum mengikuti brand Bisa Academy; atur di variabel CSS `--brand`, `--op`, `--man`, `--str` di atas template.
- Riwayat latihan disimpan di localStorage browser peserta; belum ada akun atau leaderboard.
- Bahasa konten: Indonesia.

## Ide lanjutan

- Sesuaikan tampilan dengan brand Bisa Academy.
- Tinjau kunci jawaban kasus ambigu; tambah kasus dari pengalaman nyata.
- Mode audit diri: peserta memasukkan masalahnya sendiri dan menilai dengan tiga parameter.
- Simpan progres per akun jika Bisa Academy punya backend.
