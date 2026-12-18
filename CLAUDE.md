# Right-Level Problem Solving · Bisa Academy

(Dulu bernama "Peta Level Masalah"; folder proyek masih memakai nama lama.)

Alat belajar interaktif untuk membedakan masalah operasional, manajerial, dan strategis. Akan di-deploy sebagai bagian dari Bisa Academy (bisa-academy.site.je).

## Asal-usul

Transkrip video sudah dicocokkan (Des 2026): pesan, contoh, dan ambang 20% pendapatan sejalan; pemetaan empat variabelnya ada di SKILL.md.


Berawal dari video Hasan Askari "Kenapa Banyak Direktur Di Indonesia Digaji Terlalu Mahal": banyak pemimpin puncak masih mengurus masalah level manajer. Video memberi daftar contoh per level dan empat variabel (dampak bisnis, luas dampak, implikasi jangka panjang, risiko strategis), tapi tanpa parameter yang bisa dipertanggungjawabkan secara teori. Proyek ini mengisi celah itu.

Pemilik proyek memegang tiga prinsip sintesis: less is more, Pareto, first principles. Tidak boleh oversimplifikasi, tapi parameter harus universal. Kerangka juga harus membantu mengembalikan orang ke jalurnya (bukan hanya klasifikasi).

## Kerangka

Lihat `.claude/skills/problem-level-mapping/SKILL.md`. Ringkasnya: tiga parameter (Horizon, Batas, Reversibilitas), level = skor tertinggi, filter sistem untuk masalah berulang, tindakan Delegasikan/Pegang/Eskalasikan dibandingkan level penanya, dan task-relevant maturity untuk seberapa lepas delegasinya.

## Struktur

- `data/cases.json`: 249 kasus. Field: `ind` industri, `size` (UMKM/Menengah/Korporasi), `asker`, `al` level penanya (0/1/2), `q` skenario, `h`/`b`/`r` skor 0-2, `rep` berulang (0/1), `trap`, `why`. `id`, `lvl`, `verdict` dihitung otomatis.
- `data/frameworks.json`: isi tab Framework. `levels` = pengantar tiap level. 5 pertanyaan (`sebab`, `prioritas`, `peran`, `putuskan`, `ukur`) × 3 level = 15 kartu, ditambah kartu delegasi Managerial "Orang tepat di kursi tepat (GWC)" (`deleg: true`, satu sel dengan RACI), plus 9 kartu topik khusus (semangat, nego, laba/Profit First + angka sederhana Crabtree, menentukan harga/patokan margin kotor 50% + kesediaan membayar, positioning, prosedur/Process EOS, ukuran kerja/leading indicators EOS (dicari dengan menelusuri mundur dari hasil: "apa yang menghasilkan ini?" sampai kegiatan paling dasar, lalu pilih langkah penentu dan cek korelasinya, sesuai kutipan buku yang dikirim pemilik), kultur ritual-makna-aturan, visi/V/TO EOS). Kartu topik punya `lvls` (tampil di tab tiap level itu) dan `cat` (kaki meja: operasional, sdm, keuangan, marketing, atau semua); di tab Framework kartu topik dikelompokkan per kaki meja di bawah lima pertanyaan umum, dan kelompok kosong ditampilkan sebagai celah. Tiap kartu: nama, ringkasan, `fit` (kenapa di level ini dan bukan level lain, sebut alat penggantinya di level lain), "pakai kalau", langkah, contoh yang menunjuk satu kasus (`case`), jebakan, dan jenis diagram (`diagram`, digambar oleh `fwSvg` di template).
- `src/template.html`: halaman (tab Kerangka, Latihan, Cek Diri, Framework, Rekap). Data disisipkan di placeholder `/*__DATA__*/[]` dan `/*__FW__*/{}`.
- `scripts/build.py`: hitung ulang id/lvl/verdict, cek setiap kartu framework menunjuk kasus yang ada, lalu tulis `dist/index.html`.
- `dist/index.html`: hasil build, satu file mandiri, siap deploy.
- `REVIEW.md`: catatan tinjauan kunci jawaban dan daftar kasus yang masih zona abu-abu.

Jalankan `python3 scripts/build.py` setiap kali data atau template berubah. Kasus baru ditambahkan di akhir daftar supaya ID lama (dan riwayat latihan peserta) tidak bergeser.

## Catatan

- Kunci jawaban ditulis oleh Claude dan sudah ditinjau ulang sekali (lihat `REVIEW.md`); kasus zona abu-abu yang tersisa (#75, #96, #122, #140) perlu keputusan pemilik.
- Distribusi saat ini: 112 strategis, 85 manajerial, 52 operasional; tindakan 91 Delegasikan, 88 Eskalasikan, 70 Pegang. Ukuran: 180 Menengah, 37 UMKM, 32 Korporasi.
- Tampilan mengikuti bisa-academy.site.je (dibaca Desember 2026): font Montserrat (Google Fonts), navy `#1b3a70`, header gradien gelap `--glow`, logo wordmark BISA, latar `#f4f6fa`, tombol radius 12px. Warna level memakai skala navy (makin gelap makin tinggi) seperti "Jalur naik level" di situs; benar/salah memakai `--ok`/`--no` (hijau/merah) supaya tidak tertukar dengan level. Semua token ada di blok `:root` paling atas template. Situs Bisa Academy sendiri tidak diubah.
- Riwayat latihan (`plm-history-v1`) dan data audit diri (`plm-audit-v1`) disimpan di localStorage browser peserta; belum ada akun atau leaderboard.
- Cek Diri (dulu: Audit Diri): peserta memilih posisinya, memasukkan masalah + jam per minggu, menjawab saringan "Kalau dibiarkan, usaha kena?" (Tidak → tindakan Lepaskan, disimpan sebagai `imp: 0`, tidak masuk peta dan hitungan level), menilai h/b/r, menandai berulang (internal/eksternal) dan kematangan penerima delegasi. Halaman menghitung level, tindakan, saran (filter sistem + TRM), proporsi waktu di bawah/sesuai/di atas level, dan maksimal tiga tindakan. Bisa disalin sebagai teks atau dicetak.
- Bahasa konten: Indonesia sehari-hari, gaya situs Bisa Academy ("kamu", kalimat pendek). Di halaman, ketiga parameter ditulis sebagai pertanyaan: "Berapa lama dampaknya?" (h), "Siapa yang kena?" (b; level tertinggi: "Seluruh grup, pasar, mitra, nasib usaha"), "Kalau salah, bisa dibalikin?" (r). Level tampil dengan nama yang sama dengan situs: Technical / Managerial / Strategist (di data tetap angka 0/1/2); di legenda Kerangka dan pilihan posisi ditambah padanan video: operasional / manajerial / strategis. Tindakan tampil sebagai Delegasikan / Selesaikan sendiri / Eskalasi; nilai di data tetap Delegasikan / Pegang / Eskalasikan supaya riwayat lama tetap cocok.
- Matriks level 2 sumbu (dulu disebut "peta"), digambar sebagai SVG (fungsi `mapSVG` di template): X = siapa yang kena (b), Y = seberapa berat = max(h, r). Karena level = skor tertinggi, penggabungan ini tidak mengubah hasil level. Zona Technical/Managerial/Strategist berbentuk L bertingkat dari titik asal, sumbu berpanah, label sumbu pendek (Satu tim / Antarbagian / Pasar & mitra; Mingguan / Bulanan / Tahunan). Kerangka menampilkan panah putus-putus A→B ("mulai viral") untuk menunjukkan masalah bisa pindah level; Cek Diri menampilkan tiap masalah sebagai titik bernomor (ukuran sesuai jam) dan zona level peserta bergaris putus-putus. Versi kotak 3×3 sebelumnya dinilai susah dibaca.
- Nama Hasan Askari tidak ditampilkan di halaman (keputusan pemilik, Des 2026); asal-usul dan pemetaan variabelnya cukup dicatat di dokumen internal ini dan SKILL.md.
- Hindari istilah teori dan jargon di teks yang dibaca peserta (horizon, reversibilitas, preseden, keberlangsungan, lintas fungsi, ARR, churn, MOQ, dst.). Istilah teori cukup ada di SKILL.md.
- Audit UI (Des 2026) memakai skill `apple-design` (HIG) dan `apple-motion`. Yang dijaga sejak itu: mode terang/gelap ikut perangkat lewat `light-dark()` (semua token di `:root`, `data-theme` dari viewer juga dihormati); semua kontrol minimal 44px; fokus keyboard terlihat (`--focus`); tab pakai role tab + panah kiri/kanan; tombol pilihan pakai `aria-pressed` dan grup berlabel; benar/salah ditandai ✓/✗, bukan warna saja; tidak ada UI yang hilang sendiri karena waktu (hapus satu item pakai Urungkan, hapus semua pakai Batal); gerak hanya tekan tombol (scale .97, 100ms) dan munculnya hasil (220ms), dengan versi tanpa gerak untuk `prefers-reduced-motion`; ukuran huruf dalam `rem`; di layar < 520px pilihan panjang tampil sebagai daftar tegak.

- Tab Framework (Des 2026): dua fungsi halaman jadi lengkap, yaitu diagnosis level (Kerangka, Latihan, Cek Diri) dan alat berpikir sesuai level. Latihan menyarankan satu kartu setelah jawaban dicek (berulang → "Kenapa ini terjadi?", selain itu → "Mau putuskan apa?" di level masalahnya). Cek Diri menyarankan kartu untuk masalah yang diselesaikan sendiri, dan kartu delegasi di level peserta untuk masalah yang didelegasikan (Managerial: GWC; level lain: kartu "Siapa pegang apa?"). Tombol "Lihat kasus #…" membuka kasus itu di Latihan. Pilihan level disimpan di `plm-fw-lvl`.
- Sumber acuan kartu Managerial dan Strategist: repo github.com/wondelai/skills (MIT), terutama traction-eos, high-output-management, good-strategy-bad-strategy, blue-ocean-strategy, jobs-to-be-done, drive-motivation, negotiation, monetizing-innovation, obviously-awesome. Teksnya tidak disalin; kartu ditulis ulang dalam bahasa sehari-hari, diagram dibuat sendiri, dan nama penulis atau judul buku tidak ditampilkan. Alat level Technical (5 Whys, Eisenhower, checklist, PDCA, After Action Review) adalah alat umum. Kartu Process mengikuti diagram resmi yang dikirim pemilik: Commit → 3-Step Process Documenter (Identify, Document and Simplify, Package) → siklus FBA (Train, Measure, Manage, Update); diagramnya digambar ulang dengan gaya sendiri, bukan disalin (buku *Process!* seri EOS, dicek lewat eosworldwide.com). Patokan margin kotor ≥ 50% adalah rumusan pemilik; tidak ditemukan di Profit First maupun Simple Numbers (Des 2026), jadi di kartu ditulis sebagai patokan dengan catatan usaha dagang volume besar. Kartu kultur memakai rumusan pemilik (ritual, makna, aturan); dari Bernays (*Propaganda*, 1928) hanya ide menyampaikan makna lewat simbol dan tokoh yang dihormati serta menciptakan kebiasaan, sedangkan bagian aturan/penegakan adalah tambahan dari praktik manajemen kultur. Kartu ini sengaja ditulis untuk dipakai terbuka, bukan menggiring diam-diam.

## Ide lanjutan

- Tahap 2 tab Framework: lembar kerja interaktif (isi 5 Whys, RACI, Scorecard langsung di halaman lalu salin).

- Putuskan kasus zona abu-abu di `REVIEW.md`; tambah kasus dari pengalaman nyata.
- Simpan progres per akun jika Bisa Academy punya backend.
