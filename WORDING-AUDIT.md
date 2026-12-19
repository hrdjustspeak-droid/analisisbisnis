# Pola bahasa "AI" yang terasa janggal

> Status (Des 2026): bagian B, C, dan D sudah diperbaiki. Bagian A dibiarkan atas keputusan pemilik: tidak masalah selama terjemahannya natural.

Daftar ini untuk kamu ganti sendiri. Lokasi ditulis sebagai tab + bagian, atau nama field di `data/frameworks.json` / `data/cases.json`. Angka dalam kurung = berapa kali pola itu muncul.

Yang dibaca: semua teks di tab Kerangka, Latihan, Cek Diri, Rekap; 16 kartu + 21 topik Framework; 249 kasus (skenario, Jebakan, Kenapa); kalimat yang dibuat kode (saran Cek Diri, Rekap).

---

## A. Paling sering dan paling kerasa "AI"

### 1. "…, bukan X." / "bukan X, tapi Y" (± 35 kali, hampir semua di Framework)
Kontras yang dipakai terus-menerus jadi refleks gaya, bukan isi. Satu kartu bisa punya 2–3.
- "sebab aslinya, bukan gejalanya" lalu langsung "Perbaiki sebab itu, bukan cuma gejalanya." (5 Whys, `when` + `steps[4]`)
- "Diagram ini daftar dugaan, bukan jawaban." (Tulang ikan, `trap`)
- "itu slogan, bukan arah." (Diagnosis → Arah → Aksi)
- "Garis barumu harus terlihat beda, bukan sekadar lebih murah." (Strategy Canvas)
- "Itu yang harus dikejar, bukan cuma harga." (JTBD, `example`)
- "Pelanggan peduli masalahnya, bukan sejarahmu." (StoryBrand)
- "Itu soal kemudahan, bukan harga." (Retensi, `example`) dan "…kemudahan dan pemicu, bukan motivasi." (Retensi, `steps[4]`): dua kali dalam satu kartu
- "Papannya cuma jadi daftar panjang, bukan alat untuk menyelesaikan." (Kanban)

Arah: pertahankan di tempat yang memang inti pesannya (sebab vs gejala, perilaku vs sifat). Sisanya cukup tulis yang positif saja.

### 2. Kalimat aforisme / motto penutup
Kalimat pendek yang "terdengar bijak", biasanya di akhir Jebakan. Satu-dua oke, tapi di sini jadi pola.
- "Kalau semuanya prioritas, tidak ada yang prioritas." (Rocks)
- "Kalau dua orang menanggung, tidak ada yang menanggung." (RACI)
- "Kalau belum ada siapa dan kapan, belum ada keputusan." (IDS)
- "Angka yang tidak ada yang pegang tidak akan berubah." (Scorecard)
- "Target bukan strategi." (Diagnosis → Arah → Aksi)
- "Komplain adalah informasi gratis." (Komplain)
- "Tanpa ritual dan aturan yang ditegakkan, nilai cuma hiasan dinding." (Kultur)
- "Tanpa langkah rawat dan biasakan, 5S cuma kerja bakti." (5S)
- "Satu jawaban Strategist, masalahnya Strategist." (Kerangka langkah 2)
- "Urusan Strategist tidak selalu besar." (kasus #101, Kenapa)

### 3. Rumus tetap di field `fit` ("Kenapa di level ini?")
Hampir semua kartu pakai cetakan yang sama: "[X] adalah urusan/kerja manajer… Untuk [level lain] ini terlalu berat/pendek… cukup [alat] (Level)." Dibaca berurutan, kerasa seperti diisi mesin.
- "…adalah urusan/kerja/tugas…" (10 di Framework, 9 di Kenapa kasus)
- "cukup …" (19 di Framework)
- "Untuk kerjaan harian ini terlalu panjang, dan untuk arah usaha ini terlalu pendek." (Rocks)
- "Untuk masalah satu tim ini terlalu berat, 5 Whys cukup." (Tulang ikan)

Arah: variasikan pembuka; tidak semua `fit` perlu menyebut kedua level lain.

### 4. "X, jadi terasa Y" di Jebakan kasus (67 kali "terasa" di field `trap`)
Hampir semua Jebakan berbentuk "[ciri permukaan], jadi terasa/kelihatannya urusan [level salah]."
- "Rugi terus terasa seperti urusan besar." (#1)
- "Bentuknya keluhan pelanggan, jadi terasa urusan CS." (#3)
- "Nilainya kecil, jadi terasa tidak perlu CEO." (#101)
- "Tanda tangan terasa wajib demi kontrol." (#104)
- Kembaran: "Kelihatannya urusan …" dan "Ceritanya sama dengan kasus …" juga berulang.
- "Tidak ada jebakan. Berani putuskan sendiri?" / "Tidak ada jebakan. Kenali levelnya." (± 13 kasus)

Arah: tulis Jebakan sebagai pikiran orang yang salah ("Ah, ini kan cuma komplain, CS aja.") supaya tidak semuanya pakai "terasa".

### 5. Titik dua di tengah kalimat (± 170 kali)
"Situasi: isi." dipakai di mana-mana, termasuk di contoh yang mestinya cerita biasa.
- "Mesin espresso rusak pagi ini: penting dan mendesak, langsung pakai mesin cadangan." (Eisenhower, `example`)
- "Kepala QC dan kepala produksi saling menyalahkan soal produk cacat: A untuk angka cacat dipegang…" (RACI, `example`)
- "Mau maklon dulu, nego pelanggan, atau kirim suku cadang lewat udara: direksi yang putuskan." (#6, Kenapa)
- "Menurutmu levelnya: Managerial · posisi Staf AR: Technical" (Latihan): dua titik dua dalam satu baris
- "Kamu di kasus ini sebagai: Staf AR (posisi technical)" (Latihan)

Untuk label langkah ("Kenali:", "Coba:") titik dua wajar. Yang janggal yang di dalam contoh dan kalimat biasa.

### 6. Pola tiga ("A, B, dan C") (± 40 kali)
Daftar tiga hal muncul terus, sering dengan isi yang dipaksakan genap tiga.
- "cepat, konkret, dan bisa dijalankan sendiri tanpa rapat" (pengantar Technical)
- "siapa pegang apa, mana yang didahulukan, dan bagaimana cara cek/kontrolnya" (pengantar Managerial)
- "Tulis kesepakatan mutu, waktu, dan apa yang terjadi kalau…" (Make-or-buy)
- "harga, rasa, lokasi, layanan, dan seterusnya" (Strategy Canvas)

---

## B. Terjemahan kaku (kerasa diterjemahkan dari buku Inggris)

| Teks | Lokasi | Kenapa janggal |
|---|---|---|
| "Kasih waktu terbaikmu." | Kerangka langkah 3, saran Cek Diri | calque "give it your best time" |
| "Empati taktis + pertanyaan terbuka" | topik Nego, `tool` | "tactical empathy" mentah |
| "kemajuan apa yang mereka cari dengan produkmu?" | JTBD `steps[0]` | "progress" versi JTBD; orang awam bingung |
| "Lihat pesaing tersembunyi" | JTBD `steps[2]` | |
| "Jadikan pelanggan tokoh utamanya" / "Posisikan usahamu sebagai pemandu" | StoryBrand | istilah "hero/guide" diterjemahkan langsung |
| "menyentuh perasaan, dan ada ceritanya" | StoryBrand `steps[4]` | |
| "hadiah 'kalau-maka'" | Semangat `steps[4]` | "if-then rewards" |
| "tambah nilai seumur pelanggan" / "minta rujukan dengan sengaja" | 1-Page Marketing `steps[2]` | "lifetime value", "deliberately" |
| "orang asing jadi calon pembeli… pembeli jadi penggemar" | 1-Page Marketing | |
| "uji coba itu cuma membeli pembeli sekali jalan" | 1-Page Marketing `example` | susunan kata terbalik |
| "Manfaatkan: … Selaraskan: …" | Theory of Constraints | "exploit/subordinate" |
| "Komit:" / "Dijalankan semua (FBA)" | Process `steps` | "Commit", "Followed By All" |
| "Menolak tanpa bilang tidak: 'Bagaimana saya bisa melakukan itu?'" | Nego `steps[3]` | "How am I supposed to do that?" |
| "Pintu satu arah vs dua arah" | Strategist, putuskan | metafora Inggris |
| "Pilih cara menyebut usahamu…" | Positioning `steps[4]` | |
| "direktur jadi kemacetan" | #243 Kenapa | "bottleneck" |
| "Minta ikut waktu keputusannya diambil. Bagus buat belajar." | saran Cek Diri | |
| "Tanya diri: kenapa aku peduli?" | saran Cek Diri (Lepaskan) | "aku" padahal di tempat lain "kamu" |

## C. Kalimat yang strukturnya janggal

- "Nilai tiap nilai: selalu, kadang, atau jarang." (GWC `steps[0]`): "nilai" dua kali, arti beda
- "Orang tepat dan GWC ya semua: delegasikan. Sesuaikan lepasnya dengan kesiapan" (GWC `steps[2]`)
- "Punya waktu baru sebagian dari 'Mampu'." (GWC `trap`)
- "Orang tepat di kursi tepat (GWC) + your call" (GWC `name`): tanda "+" di judul
- "Hub yang menyumbang 30% komplain. Hasilnya: paket sampai tepat waktu." (Leading indicators `example`): kalimat pertama tidak lengkap
- "Satu jam yang hilang di titik macet hilang untuk seluruh usaha" (ToC `trap`)
- "Di level usaha yang diatur adalah struktur keseluruhan" (RACI `fit`): subjek kabur
- "Sumbu atas = yang lebih tinggi dari pertanyaan 1 dan 3." (Kerangka langkah 2): tanda "=" di kalimat
- "Itu masalah yang sebenarnya. Menyiapkan orang itu adalah tugasmu." / "Masalah sebenarnya: …" (#102): nada dramatis "yang sebenarnya"
- "Pintasan: tombol 1–3 mengisi baris pertama yang belum dijawab" (Latihan): sejak Latihan jadi satu pertanyaan per langkah, sudah tidak ada "baris"

## D. Istilah tidak konsisten antar-tab

- Kerangka sekarang pakai **Mingguan / Bulanan / Tahunan** dan **Satu tim / Antarbagian / Grup & pasar** dan **Gampang / Repot / Susah**. Latihan dan Cek Diri masih **Hari–minggu / Beberapa bulan / Bertahun-tahun**, **Beberapa bagian**, **Gampang dibalikin / Lumayan susah / Susah dibalikin**.
- "Seluruh grup, pasar, mitra, kelangsungan usaha" (tombol Latihan + Cek Diri, 4 kali): "kelangsungan" masuk daftar jargon yang dihindari; di Kerangka sudah jadi "nasib usaha".
- Judul pertanyaan beda-beda: "Dampaknya terasa sampai kapan?" (Kerangka), chip "Lama dampak" (Latihan), "Kalau keputusannya salah, bisa dibalikin?" (Latihan) vs "Kalau salah, bisa dibalikin?" (Kerangka).
- Campur bahasa: "posisi technical" (huruf kecil di kalimat Indonesia), "your call", "head of accounts", "Revenue director". Mungkin sengaja, tapi cek apakah konsisten.
- Sapaan: "kamu" di hampir semua tempat, "Anda" di contoh nego (wajar karena ke klien), "aku" di "Tanya diri: kenapa aku peduli?".

## E. Yang sudah oke (tidak perlu diubah)

- Skenario kasus (`q`) umumnya bersih: kalimat pendek, angka konkret, tanpa pola di atas.
- Label langkah dengan titik dua ("Kenali:", "Coba:") wajar untuk daftar langkah.
- Tidak ada em-dash (—), tidak ada kata "krusial", "esensial", "holistik", "sinergi".
