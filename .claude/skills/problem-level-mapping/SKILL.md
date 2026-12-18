---
name: problem-level-mapping
description: Petakan masalah ke level yang tepat (operasional, manajerial, strategis) dan audit apakah seorang pemimpin bekerja di levelnya. Pakai saat delegasi, eskalasi, review alokasi waktu, atau saat menulis/menilai kasus latihan di proyek ini.
---

# Problem Level Mapping

Kerangka untuk menentukan di level mana sebuah masalah harus diselesaikan, dan untuk mengembalikan orang ke jalurnya ketika mereka sibuk di level yang salah. Disintesis dari Elliott Jaques (Requisite Organization), Igor Ansoff (Corporate Strategy), Herbert Simon (programmed vs non-programmed decisions), dan Andy Grove (High Output Management). Melengkapi E-Myth (Technician, Manager, Entrepreneur) dan Leadership Pipeline (Ram Charan): kerangka itu menjawab *siapa*, kerangka ini menjawab *masalah yang mana*.

## Prinsip Inti

**Sebuah masalah diselesaikan oleh level terendah yang bisa melihat seluruh konsekuensinya dan sanggup menanggung akibatnya.** (Subsidiaritas; Grove: *lowest competent level*.)

Level ditentukan oleh **sifat** masalah, bukan **topiknya**.

## Tiga Parameter (skor 0/1/2)

| Parameter | Pertanyaan | 0 Operasional | 1 Manajerial | 2 Strategis | Dasar |
|---|---|---|---|---|---|
| **Horizon (h)** | Berapa lama sampai dampaknya terasa penuh? | Hari sampai minggu | Bulan sampai ±1 tahun | Bertahun-tahun | Jaques |
| **Batas (b)** | Batas apa yang dilintasi? | Di dalam satu tim | Lintas fungsi/departemen | Seluruh grup (beberapa unit bisnis/anak perusahaan), atau posisi perusahaan terhadap pasar, mitra kunci, pemodal, atau keberlangsungan | Ansoff |
| **Reversibilitas (r)** | Seberapa mahal kalau salah, bisa dibatalkan? | Murah, mudah diulang | Biaya sedang / preseden kecil | Mahal, sulit ditarik, preseden besar | Grove |

**Level = skor tertinggi**, bukan rata-rata. Ambang relatif terhadap ukuran perusahaan; parameternya universal.

**Patokan ketergantungan (dari Hasan Askari):** bergantung pada satu pelanggan, mitra, atau orang yang membawa lebih dari 20% pendapatan = Batas 2. Semua kasus di proyek ini konsisten dengan patokan itu.

## Hubungan dengan empat variabel Hasan Askari

Video asal proyek memakai empat variabel yang "ditimbang-timbang". Kerangka ini meringkasnya jadi tiga parameter dengan aturan skor tertinggi:

| Hasan Askari | Di kerangka ini |
|---|---|
| Scope of impact (satu divisi → lintas departemen → beberapa unit bisnis) | Batas (b) |
| Long-term implication (musiman vs jangka panjang) | Horizon (h) |
| Strategic risk (bisa meruntuhkan perusahaan, orang kunci resign) | Reversibilitas (r) dan Batas 2 |
| Business impact (omzet, laba, keberlangsungan; "kalau dibiarkan, bisnis terdampak?") | Tersebar di ketiganya; di Cek Diri jadi saringan pertama. Kalau dibiarkan usaha tidak kena → **Lepaskan** (tidak usah dipikirkan) |

Perbedaan yang disengaja: Hasan menimbang keempatnya ("kalau kuat banget dari empat dimensi"), kerangka ini cukup satu yang tinggi. Contohnya sendiri (GM andalan resign = strategis karena risikonya) sejalan dengan aturan skor tertinggi.

Istilah Hasan untuk delegasi penuh: **"your call"**, yaitu biarkan bawahan memutuskan dan jadikan kesalahannya bahan belajar. Dipakai untuk TRM sedang (keputusan reversibel) dan tinggi.

## Filter Sistem

Masalah berulang dengan penyebab internal dan terstruktur → buat sistemnya sekali, lalu turunkan. Masalah berulang dengan penyebab eksternal di pasar → sinyal strategis; sistem internal tidak cukup.

## Tindakan

Bandingkan level masalah dengan level penanya: lebih rendah → **Delegasikan**; sama → **Pegang**; lebih tinggi → **Eskalasikan**.

## Task-Relevant Maturity (Grove)

| TRM | Gaya | "Your call"? |
|---|---|---|
| Rendah | Arahan jelas, checkpoint rapat | Belum. Putuskan bersama |
| Sedang | Dia mengusulkan, atasan menguji | Ya, untuk keputusan reversibel |
| Tinggi | Lepas, pantau hasil | Ya, kecuali tidak reversibel atau preseden |

## Audit Diri

1. Daftar 5–10 masalah yang paling menyita waktu minggu ini.
2. Skor h/b/r, ambil tertinggi.
3. Tandai yang berulang.
4. Bandingkan dengan level jabatan: di bawah → delegasikan atau buat sistem; sesuai → lindungi waktunya; di atas → eskalasikan atau jadikan bahan pengembangan.
5. Hitung proporsi waktu per level.
6. Tetapkan maksimal tiga tindakan.

## Menulis Kasus Latihan (proyek ini)

Kasus yang baik bersifat **ambigu**: topiknya menyesatkan ke level lain. Aturan:
- Isi `trap` dengan alasan kenapa kasus *terlihat* berada di level lain.
- Usahakan berpasangan: fakta sama, ukuran/konteks beda, level beda.
- Sertakan angka (persentase pendapatan, margin, durasi kontrak) supaya skor bisa dipertanggungjawabkan.
- Konsisten dengan definisi Batas level 2: hanya kalau posisi perusahaan terhadap pasar/mitra kunci/pemodal atau keberlangsungan berubah. Sekadar "menyentuh pesaing" belum tentu 2.
- Jangan isi `lvl`/`verdict` manual; dihitung oleh `scripts/build.py`.
- Tulis `q`, `trap`, dan `why` dengan bahasa sehari-hari: kalimat pendek, tanpa istilah teori (horizon, reversibilitas, preseden, keberlangsungan, lintas fungsi) dan tanpa jargon bisnis yang tidak umum (ARR, churn, MOQ, LTV/CAC). `trap` satu kalimat; `why` satu sampai tiga kalimat yang menyebut angka kuncinya dan siapa yang harus memegang.

## Rujukan

Jaques, *Requisite Organization* (1989) · Ansoff, *Corporate Strategy* (1965) · Anthony, *Planning and Control Systems* (1965) · Simon, *The New Science of Management Decision* (1960) · Gorry & Scott Morton, *Sloan Management Review* (1971) · Grove, *High Output Management* (1983) · Charan dkk., *The Leadership Pipeline* · Gerber, *The E-Myth Revisited* · Rumelt, *Good Strategy Bad Strategy* (2011). Ambang horizon Jaques adalah heuristik; bukti empirisnya masih diperdebatkan.
