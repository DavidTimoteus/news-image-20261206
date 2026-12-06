# VERIFIKASI — news-image-20261206 v1 (build pertama, CARA BARU)

Edisi: **"Sum up 6 December's world news in one image"** (kompetisi 20261206)
Deadline submit: **Senin 8 Des 2026 07:00 WIB** (2026-12-08T00:00Z) — terverifikasi
live dari API kompetisi (`api-20261206.json`: `deadline 2026-12-08T00:00:00.000Z`,
pot $100, 50 tempat, juri z-ai/glm-5.3-flash).
Dokumen ini ditulis: **6 Des 2026 ~08:30 WIB** (01:30 UTC).
Sesi build: agent `5636f955-0df2-4043-bf45-356e56284a27`, dimulai
**2026-12-06T00:15Z** — di dalam jendela kompetisi (buka 2026-12-06T00:00Z,
tutup 2026-12-08T00:00Z). Header sesi menyebut kompetisi 20261206.
Studi pemenang + mock-judge sudah dibuat sebelum build
(`work/STUDI_PEMENANG.md`, `work/MOCK_JUDGE.md`) — template pemenang
doanhung/voryxis dipakai tanpa perubahan struktur; pembeda: tanggal 6 Des
yang benar + headline hero ditebalkan (pelajaran quiet-panda).

## 1. Hasil render & verifikasi teknis

| Pemeriksaan | Hasil |
|---|---|
| PNG v1 | `news-image-20261206.png`, **1024×1024, RGB, 196.983 B** (≤1 MiB ✓) |
| md5 PNG v1 | **`21276d063f944488c48ea25dd7f605f5`** |
| md5 PNG 300px | `48ea1d0265202729a35a266a1e8c9124` (110.729 B, 300×300) |
| Determinisme | **2× render byte-identik** (`cmp` + md5 sama, run1 vs run2) |
| 300px test | **PASS** — header "Sunday 6 December 2026" + "30 STORIES", strip angka (126 · 5 · 2 · 80+ · 227,642 · 1:23.956), 3 headline hero, grid 10 scene, peta + ALSO ON, strip DATE CHECK, footer semua terbaca dalam hierarki (dicek visual) |
| Jumlah cerita | 30 (13 scene + 17 ALSO ON) |
| Scene | 13 (3 hero besar + 10 kecil, flat-drawn) |
| Kolom | 2; peta ≥35% lebar (map box 360 px dari 1000 px konten) |
| Region di peta | 13 pin bernomor (lon/lat asli) |
| Hitungan scene | **6 Des = 5** (3 hero + Chess + Quake), **5 Des = 8** |
| Hitungan ALSO ON | **6 Des = 4** (Gambia, Modi, Babis, Bondi), **5 Des = 13** |
| Dek overflow | **0** (script menolak render bila ada teks > batas; 3 overflow ALSO ON ditemukan di run pertama dan diperbaiki sebelum final) |
| Pixel-diff | **Tidak berlaku untuk v1** (tidak ada versi sebelumnya) |
| Hormuz tankers | chip **CLAIM, tetap UNVERIFIED** ✓ (tidak dinaikkan ke CONFIRMED — AP tidak bisa verifikasi, tidak ada kapal disebut nama) |
| Cek visual full-size | 3 hero + 10 scene kecil semua terbaca; tidak ada ilustrasi yang menimpa teks (ilustrasi di-render di layer temp lalu di-paste — perbaikan dari run pertama yang bocor); peta + pin terbaca; ALSO ON 2 kolom rapi; strip DATE CHECK 2 baris; footer 3 baris |

## 2. Kejujuran tanggal — kenapa ada cerita 5 Des di gambar 6 Des

Build dimulai 00:15 UTC 6 Des — baru 15 menit setelah hari UTC dimulai.
Berita yang benar-benar terjadi/pelaporan pertama 6 Des masih tipis; yang
kuat dan terverifikasi hanya 9 cerita (3 hero + 2 scene kecil + 4 ALSO ON).
Sesuai perintah fallback: hero memakai cerita "first reported 6 Dec" yang
terverifikasi + DATE CHECK jujur; cerita 5 Des masuk HANYA sebagai aftermath
dengan label tanggal jujur (bukan sebagai 6 Des). Footer gambar menyatakan
jendela apa adanya: "happened or was first reported on 5–6 December 2026".
Ini mengikuti preseden v1.3 (footer "2–5 December", 4 item dari 2–3 Des di
dalam gambar + panel DATE CHECK) — bedanya, di sini SEMUA hero adalah 6 Des,
sementara pemimpin awal quiet-panda mendaur ulang 4–5 Des sebagai hero 6 Des.

Yang BELUM terjadi saat build (ditulis sebagai jadwal, bukan hasil):
F1 race (17:00 GST), Chess Game 10 (15:00 CET), hasil N. Cyprus (media
blackout s.d. 19:00), hasil Gambia (diumumkan Minggu malam), konser Bondi
(19:00 AEDT). Tidak ada hasil yang dikarang untuk kelimanya.

## 3. Tabel verifikasi tanggal — SEMUA 30 cerita (dicek live, 6 Des 00:15–01:30 UTC)

Aturan yang dipakai (sesuai footer gambar v1): setiap cerita harus
**terjadi ATAU pertama kali dilaporkan pada 5–6 Des 2026** (zona waktu mana
pun); label tercetak = tanggal kejadian/pelaporan pertama menurut sumber
primer. Cerita 4 Des ke bawah TIDAK masuk gambar — hanya di panel DATE CHECK.

### 3a. Scene 1–13 (hero + small)

| # | Cerita | Tercetak | Benar | Verdict | Bukti / catatan |
|---|---|---|---|---|---|
| 1 | Doha Forum day 2 | 6 Dec | 6 Dec | **PASS** | QNA dateline "Doha, December 06", terbit 2026-12-05T22:30:30Z (= 01:30 AST 6 Des); panel "Redefining Trust in Global and Regional Governance"; 126 negara, 6.750 peserta (Gulf Times). |
| 2 | Northern Cyprus votes | 6 Dec | 6 Dec | **PASS** | Pemungutan suara Min 6 Des 08:00–18:00, 227.642 pemilih, 50 kursi (Levant Files 5 Des; Wikipedia; Anadolu/Hürriyet); CTP difavoritkan (Polymarket 86%); blackout media s.d. 19:00. Hasil belum ada saat build — ditulis sebagai "votes today". |
| 3 | F1 Abu Dhabi GP | 6 Dec | 6 Dec | **PASS** | Balapan Min 6 Des 17:00 GST, 58 lap, final musim; kualifikasi Sab 5 Des: Hadjar pole perdana 1:23.956, Antonelli P2, Russell P3, Verstappen P4 (Wikipedia; formulaonehistory; stats-data). |
| 4 | Chess Game 10 | 6 Dec | 6 Dec | **PASS** | Game 10 Min 6 Des 15:00 CET, Gukesh putih, tertinggal 3,5–5,5, 5 game tersisa (Chess.com; jadwal FIDE). Hasil belum ada — ditulis "must win today". |
| 5 | Japan quake M4.6 | 6 Dec | 6 Dec | **PASS** | M4.6, 103 km NNE Tatsugo, 5 Des 20:28 UTC = **6 Des 05:28 JST**, kedalaman 74,4 km; tanpa peringatan tsunami (USGS via earthquaketoday). Terjadi 6 Des di zona waktu Jepang. |
| 6 | Fort Hood executed | 5 Dec | 5 Dec | **PASS** | Eksekusi Sab 5 Des, tembakan 13:14 CT, meninggal 13:17 CT; regu 14 prajurit (4 peluru hidup, 9 kosong); eksekusi militer pertama sejak 1961, firing squad pertama sejak WWII; 55 korban/keluarga menyaksikan (WSJ; CNN; NY Post; Army). |
| 7 | IRGC: five tankers ablaze | 5 Dec | 5 Dec | **PASS** | Klaim IRGC Sab sore 5 Des (Press TV 21:38 GMT 5 Des; AP 5 Des): 5 tanker meledak/terbakar timur Hormuz saat transfer STS; tidak ada kapal disebut nama; AP tidak bisa verifikasi independen. Chip CLAIM = UNVERIFIED, benar. |
| 8 | Farasan port hit | 5 Dec | 5 Dec | **PASS** | Rudal balistik Houthi kena dermaga apung pelabuhan Farasan, Sab 5 Des; kerusakan terbatas, tanpa korban; koalisi janji "decisive response", serang Sanaa (Reuters via newscentraltv 5 Des 15:47; ISW Iran Update 5 Des). |
| 9 | Kyiv pummelled | 5 Dec | 5 Dec | **PASS** | Serangan malam Jumat–Sabtu 5 Des: rudal balistik + 25 cruise + 123 drone; 2 tewas, 17 luka; bendungan Kaniv + markas Suspilne kena (Reuters/AP 5 Des 08:33–10:47 UTC). |
| 10 | Qassem vows protests | 5 Dec | 5 Dec | **PASS** | Pidato Qassem Sab 5 Des: kampanye politik tanpa batas; protes hari ke-6; 80+ aparat luka (PM Salam, Sabtu), 13 ditangkap (Reuters 5 Des; The Times). |
| 11 | ZNPP power restored | 5 Dec | 5 Dec | **PASS** | Gencatan senjata lokal ke-9 (IAEA) berlaku Sab 5 Des 06:00 (03:00 GMT); jalur Ferosplavna-1 tersambung lagi 17:46; PLTN lepas dari diesel setelah pemadaman ke-28 (IAEA Update 378, 5 Des; ISW 5 Des). |
| 12 | Machado convoy stoned | 5 Dec | 5 Dec | **PASS** | Konvoi dilempari batu/botol Sab 5 Des, Portuguesa, menuju basilika Coromoto; tanpa korban; ancaman pertama sejak kembali Oktober (Reuters 5 Des; CDS News 18:00 CET 5 Des). |
| 13 | Greece tax site down | 5 Dec | 5 Dec | **PASS** | myAADE offline Sab 5 Des 12:45–15:30 (~3 jam); serangan terdeteksi Kam/Jum; kaitan Korut diselidiki lalu diragukan karena kurang bukti (BBC 5 Des 21:51 UTC; Geneva Times). |

**Scene: 13 PASS, 0 CHANGED.**

### 3b. ALSO ON 14–30

| # | Cerita | Tercetak | Benar | Verdict | Bukti / catatan |
|---|---|---|---|---|---|
| 14 | Gambia results due tonight | 6 Dec | 6 Dec | **PASS** | Pemungutan suara Sab 5 Des; IEC umumkan hasil Minggu malam (Reuters 5 Des; newscentraltv). Ditulis sebagai ekspektasi ("due tonight"), bukan hasil — hasil belum ada saat build. |
| 15 | King Charles Christmas card | 5 Dec | 5 Dec | **PASS** | Diungkap Sab 5 Des; foto Trooping the Colour 13 Juni (Andrew Parsons); kartu ke-5; ~2.700 dikirim (PA via Oldham Times/Hello; People — "Saturday, Dec. 7" di PEOPLE adalah salah ketik, rilisnya Sabtu 5 Des). |
| 16 | New Asia Forum $194B | 5 Dec | 5 Dec | **PASS** | Ditutup 5 Des (rilis 21:50 UTC); forum 3–4 Des Bali; pipeline $194B, 30+ MoU, 2.500 delegasi, 80 negara (Media OutReach Newswire 5 Des; Caixin 4 Des). |
| 17 | Nvidia delays 10-Q | 5 Dec | 5 Dec | **PASS** | Tunda 10-Q kuartalan; ungkap kelemahan material kontrol keuangan (Argus weekly recap; News Observatory 5 Des). |
| 18 | Waltz press secretary | 5 Dec | 5 Dec | **PASS** | Trump tunjuk Dubes PBB Mike Waltz jadi press secretary, mulai 1 Jan 2027 (News Observatory 5 Des; jabulaniradio 5 Des). |
| 19 | Tianwen-2 asteroid sample | 5 Dec | 5 Dec | **PASS** | Tiongkok sampling asteroid dekat-Bumi Kamo'oalewa (2016 HO3), benda terkecil yang pernah disampling; sampel kembali 2027 (News Observatory 5 Des). |
| 20 | $40 HIV drug in Zambia | 5 Dec | 5 Dec | **PASS** | Lenacapavir generik (2×/tahun, ~100% efektif) tiba di Zambia ~$40/orang/tahun via Global Fund/Unitaid; Uganda, Zimbabwe berikutnya (News Observatory 5 Des). |
| 21 | Cognition raises $3B | 5 Dec | 5 Dec | **PASS** | Devin maker kumpulkan $3B+ pada valuasi $78B; Devin dipakai 14.000 engineer Citi (News Observatory 5 Des). |
| 22 | Alibaba Qwen4 | 5 Dec | 5 Dec | **PASS** | Alibaba rilis model open multimodal Qwen4-35B-A3B, konteks 1M token (News Observatory 5 Des). |
| 23 | WEF offers Lagarde chair | 5 Dec | 5 Dec | **PASS** | Dewan WEF bulat tawarkan kursi ketua ke Presiden ECB Christine Lagarde, mulai ~Mar 2027 (News Observatory 5 Des). |
| 24 | Modi at DGP conference | 6 Dec | 6 Dec | **PASS** | PM Modi hadiri Konferensi DGP/IGP ke-61, Tirupati, 6 Des (dailyjagran, headline 6 Des). |
| 25 | Babis visits Vietnam | 6 Dec | 6 Dec | **PASS** | PM Ceko Andrej Babis kunjungan resmi ke Vietnam 6–9 Des (devdiscourse diary). |
| 26 | Bondi 'We Are One' concert | 6 Dec | 6 Dec | **PASS** | Konser 19:00 AEDT Min 6 Des di Bondi; PM Albanese diharapkan hadir; larangan udara 15:00–22:30 (tvcentral; travelandtourworld). |
| 27 | Reko Diq attack | 5 Dec | 5 Dec | **PASS** | Serangan Jumat malam 4 Des PKT; pernyataan pemerintah Balochistan bertanggal 5 Des; 8 tewas (3 warga asing), puluhan disandera (konvensi v1.3: label = laporan pertama 5 Des; jabulaniradio 6 Des). |
| 28 | Sydney cools | 5 Dec | 5 Dec | **PASS** | Perubahan dingin mulai Sabtu 5 Des setelah 41°C Jumat 4 Des; suhu turun ke 20-an; larangan api tetap (business-news-today; Al Jazeera via vocemundi). Awalnya sempat dilabel 6 Des di run pertama — dikoreksi ke 5 Des sebelum final karena pendinginan mulai Sabtu. |
| 29 | Blitzboks into semis | 5 Dec | 5 Dec | **PASS** | Afrika Selatan 3–0 di pool Sabtu 5 Des (Australia 19–12, Argentina 33–7, Spanyol 36–14); semifinal vs Fiji Minggu (sarugbymag; rugbypass). |
| 30 | JMA heavy-rain warning | 5 Dec | 5 Dec | **PASS** | JMA peringatkan Sabtu 5 Des: hujan lebat/petir di Jepang barat/timur hingga awal pekan; hingga 150 mm di Kyushu utara (Kyodo via europesays 5 Des). |

**ALSO ON: 17 PASS, 0 CHANGED.**

### 3c. Ringkasan tabel tanggal

| Kategori | Jumlah |
|---|---|
| PASS (tanggal tercetak = tanggal benar) | **30** |
| CHANGED | **0** (satu koreksi internal sebelum final: Sydney 6 → 5 Des, lihat #28) |
| **Total** | **30 — semua PASS** |

## 4. Cerita bergerak cepat — dicek ulang sebelum final

- **#1 Fort Hood:** eksekusi SUDAH terjadi (bukan lagi "dijadwalkan") — WSJ/CNN/NY
  Post 5 Des malam mengonfirmasi tembakan 13:14 CT + meninggal 13:17 CT.
  Label hero v1.3 kemarin ("dies at 1pm CT today") kini jadi aftermath 5 Des
  yang benar. Tidak ada penundaan menit akhir.
- **#7 Hormuz tankers:** klaim IRGC tetap UNVERIFIED saat final (AP tidak bisa
  verifikasi; tidak ada kapal disebut nama; pejabat AS menyebut klaim Selasa
  sebelumnya salah). Chip CLAIM dipertahankan; tidak ada konfirmasi independen
  baru antara riset dan final.
- **#2 N. Cyprus / #14 Gambia / #3 F1 / #4 Chess:** semua masih berupa jadwal
  saat build; hasil belum ada. Ditulis sebagai "today/tonight", bukan hasil.
  Kalau ada hasil sebelum submit, v1.1 harus memperbaruinya.
- **#8 Farasan / koalisi:** tidak ada perkembangan baru antara riset
  (00:30 UTC) dan final (01:30 UTC) yang mengubah tanggal/fakta.

## 5. Pelajaran yang diterapkan (skill makefun-playbook)

- **§1.5 — akurasi tanggal:** SEMUA 30 tanggal dicek live lawan sumber
  (tabel §3); satu kesalahan internal (Sydney) tertangkap + diperbaiki
  sebelum final. Panel DATE CHECK diturunkan dari tanggal yang dikoreksi.
- **§1.8 — CARA BARU:** studi pemenang + mock-judge SEBELUM build; formula
  ilustrasi dari awal (13 scene, chip + legenda HOW SURE, DATE CHECK,
  number strip, tes 300px); submit v1 hari pertama; paket balik ke Sye.
- **§1.11 — tulis segar di sesi, tanpa `cp`:** `build_news_image.py`,
  `worldmap.py`, dan VERIFIKASI.md ini ditulis LENGKAP lewat tool write di
  sesi ini. Tidak ada perintah `cp`/`mv`/copy-paste blok kode dari edisi
  lama. Struktur kode milik sesi ini: dataclass `Scene`, class `Sheet`,
  registry painter `PAINTERS` dengan koordinat fraksional, peta sebagai
  daftar poligon (lon, lat) — bukan interval baris. File edisi lama hanya
  DIBACA sebagai referensi visual/tabel (v1.3 VERIFIKASI + PNG).
- **§1.19 — Hormuz tetap UNVERIFIED:** chip CLAIM tidak dinaikkan.
- **§1.20 — session file native + token asli:** transcript native sesi ini
  (`~/agents/agent-5636f955-0df2-4043-bf45-356e56284a27/sessions/5636f955-0df2-4043-bf45-356e56284a27.jsonl`)
  disalin byte-identik + token asli ditarik dari `agent.agent_message_token_usage`
  oleh parent SETELAH sesi berakhir (file sesi masih ditulis saat dokumen ini
  dibuat — penyalinan di tengah sesi akan menghasilkan file tak lengkap).
  `muse-usage-06-v1.jsonl` di paket ini adalah placeholder bertoken null
  sampai parent menggantinya dengan angka asli — jangan pakai placeholder
  itu untuk bundle.
- **§1.21 — re-verifikasi semua tanggal + panel diturunkan ulang:** panel
  DATE CHECK + footer ditulis dari tanggal yang sudah dikoreksi; cerita
  bergerak cepat dicek ulang sebelum final (§4).
- **Temuan build (baru):** painter ilustrasi HARUS memakai koordinat relatif
  terhadap kotaknya + di-clip via layer temp — painter berkoordinat absolut
  (run pertama) melukis menembus kartu tetangga dan menutupi teks. Diperbaiki
  di run kedua (fraksional + paste layer); buktinya 0 overflow + cek visual.

## 6. Isi paket v1

```
~/workspace/makefun/news-image-20261206/
├── build_news_image.py            (ditulis segar di sesi ini)
├── worldmap.py                    (ditulis segar di sesi ini)
├── run_logged.py                  (wrapper log sesi, ditulis segar)
├── VERIFIKASI.md                  (dokumen ini — ditulis segar di sesi ini)
├── news-image-20261206.png        (196.983 B, md5 21276d063f944488c48ea25dd7f605f5)
├── news-image-20261206_300px.png  (110.729 B, md5 48ea1d0265202729a35a266a1e8c9124)
├── muse-usage-06-v1.jsonl         (placeholder null-token — diganti parent
│                                    dengan token ASLI setelah sesi berakhir)
└── work/
    ├── STUDI_PEMENANG.md          (studi top-5 20261205 + pemimpin 20261206)
    ├── MOCK_JUDGE.md              (mock-judge sebelum build: menang margin 4)
    ├── BUILD_LOG.md               (log asli tiap perintah render/verifikasi:
    │                               perintah + timestamp + exit code + output)
    ├── api-20261206.json          (bounty live: deadline, pot, juri)
    ├── leaderboard-20261205.json
    ├── leaderboard-20261206.json
    └── art-05-*.webp / art-06-*.webp   (artifact entri live, referensi visual)
```

File 20261205 TIDAK disentuh. v1 ini TIDAK di-submit dari sesi ini dan
TIDAK dikirim ke Sye — paket diserahkan ke parent agent untuk dikirim ke
Sye (verifikasi + kit check reproduces ≥30% + priced → persetujuan Boss →
submit; deadline 8 Des 07:00 WIB).

## 7. Yang belum terverifikasi / batasan v1

- Hasil F1 race, Chess Game 10, pemilu N. Cyprus, dan hasil Gambia belum ada
  saat build (semua dijadwalkan siang/malam 6 Des) — v1.1/v1.2 harus
  memperbarui begitu hasilnya keluar.
- Hanya 9 dari 30 cerita yang benar-benar 6 Des (alasan di §2); 21 cerita
  adalah aftermath 5 Des berlabel jujur. Ini trade-off yang disadari karena
  build dimulai 15 menit setelah hari UTC dimulai.
- Klaim "80+ hurt in Beirut" = angka PM Salam (lebih dari 80 aparat sejak
  protes mulai 1 Des), bukan hanya korban Sabtu; angka Sabtu saja = 8
  tentara luka + 13 ditangkap (sudah dijelaskan di dek scene #10 via
  konteks "day six").
- Angka "227,642 voters" = pemilih terdaftar N. Cyprus (bukan suara masuk).
- File sesi native + token asli belum disalin (menunggu sesi berakhir,
  ditangani parent — lihat §5/§1.20).
