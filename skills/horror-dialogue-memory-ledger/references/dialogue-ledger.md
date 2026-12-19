# DIALOGUE MEMORY LEDGER — *DESA JAGAD LIYA* (1996)

> **Last Synced:** 2026-12-19 (Studio Place `113292621701485`, `Edit` DataModel)
> **Story Master Canon:** [docs/story-master.md](../../../../docs/story-master.md) (`v2.7`)
> **Live `DialogueData` Sequences:** `85` total (`Prolog`: LIVE `[VO]` · `Act 1A`: LIVE `[VO]` · `Act 1B`: LIVE `[VO — ACT1B_VOICE_ATLAS rbxassetid://105225148785186]` + 7 afternoon ambient village greetings (text) · `Act 1C–4B`: Upcoming / Legacy placeholders flagged in §5)
> **Rule:** Every time ANY dialogue changes in Studio or `story-master.md`, update this ledger in the same turn.

---

## 1. Character Meeting & Identity Matrix (Live In-Game State)

Tracks **exactly** who has met Raka, who has introduced themselves, and whether Raka gave his own name/profession by the end of each live beat.

| Character (`SpeakerKey`) | First Met (Live Beat) | NPC Introduced Self? | Raka Gave Name `"Raka"`? | Raka Gave Profession `"Wartawan"`? | Current Relationship / Continuity Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Mbah Ningsih** (`MbahNingsih`) | Prolog (`M1_B01`) | **YES** (`"Panggil saja Mbah Ningsih, Nak."`) | No (called `"Nak"`) | No | Warm but guarded; gave `1 Bandage` after `SQ-01`; warned about Beringin Utara & warga menghilang. |
| **Pak Karno** (`PakKarno`) | Prolog (`M1_B01`) | **YES** (`"Kenalkan, saya Karno, warga dusun seberang..."`) | No (called `"Mas"`) | No | Friendly coffee regular at Mbah Ningsih's warung; pointed Raka to Gubuk bensin; warned warga lembah tertutup sama orang kota. |
| **Pak Warsito** (`PakWarsito`) | Prolog (`M1_B02`) | **YES** (`"Saya Warsito, penjaga pos jalur hutan sini."`) | **YES** (`"Saya Raka..."`) | **YES** (`"Saya wartawan..."`) | Road foreman at Pos Pantau; allowed fuel pickup; warned lights fail in tunnel + gamelan sound + never stop inside tunnel. |
| **Mas Darma** (`KangDarma`) | Act 1A (`B18`) | **YES** (`"Kenalkan, saya Darma, tukang bengkel deket gerbang sana."`) | **YES (Act 1B Walk)** (`"Siap, Mas Darma. Panggil Raka aja."`) | **YES (Act 1A)** (`"sebenarnya saya wartawan dari kota..."`) | Saved Raka at tunnel exit; walked Raka `B18→B17`; handed over Flashlight & HT (Ch 3, since valley has no phone lines); teased broken workshop fuse (`SQ-04`); pointed Raka to `B01` Bu Lastri after `DOC-01`. |
| **Pak Gito** (`PakGito`) | Act 1B (Ambient) | **YES** (`"Iya, saya Gito, baru balik dari petak selatan."`) | **YES** (`"Saya Raka, baru mampir dari kota."`) | No | Unhurried greeting; notes paddy never fails unlike neighboring villages, warns everyone must leave fields once dusk kentongan sounds. |
| **Mbok Tini** (`MbokTini`) | Act 1B (Ambient) | **YES** (`"Saya Mbok Tini dari RT sebelah, Mas."`) | **YES** (`"Iya, Bu, saya Raka."`) | No | Unhurried afternoon greeting at `B04`; hurrying to shop before lock-up; subtly mentions village mood is heavy and pities Bu Lastri (hushed, does not loudly blab in street). |
| **Mas Bagus** (`MasBagus`) | Act 1B (Ambient) | **YES** (`"Bukan, saya Bagus, sopir narik kayu dari kecamatan."`) | **YES** (`"Iya, Mas, saya Raka, baru masuk kemarin sore."`) | No | Natural stranger greeting (NOT sok kenal) → mutually discovers both are stuck by `L09` landslide; uneasy locals looked away when asked about boarded-up `B15` school. |
| **Bu Lastri** (`BuLastri`) | *Act 1C (`B01`)* | Not yet in live flow | No | No | Mentioned by Mas Darma in Act 1A as `"Bu Lastri"` (mother of the missing child). **Child's name `"Laras"` is NOT yet revealed!** |
| **Bu Sari** (`BuSari`) | *Act 1D (`B04`)* | Not yet in live flow | No | No | Name/location mentioned in Drone Shot 2 (`"warung Bu Sari"`). |
| **Pak Slamet** (`PenjagaRonda`) | *Act 1D (`B05`)* | Not yet in live flow | No | No | Name/location mentioned in Drone Shot 2 (`"pos ronda Pak Slamet"`). |
| **Pak Lurah Suroto** (`PakLurah`) | *Act 1D (`B16`)* | Not yet in live flow | No | No | Name/location mentioned in Drone Shot 2 (`"Balai Desa Pak Lurah Suroto"`). |
| **Mbah Wiro** (`MbahWiro`) | *Act 1D (`B07`)* | Not yet in live flow | No | No | Not yet mentioned aloud in Prolog or Act 1A–1B. |
| **Ratna** (`Ratna`) | *Foreshadowed in Act 1A* | **LOCKED** | — | — | Only seen as an old yellowed 1980s photo in `B18` with initial **`'R.'`** (`Act1_Inspect_FotoRatna`). Name/identity LOCKED until Act 2C/Act 4. |
| **Laras** (`Laras`) | *Act 4* | **LOCKED** | — | — | Name `"Laras"` LOCKED until **Act 1C** (`B01` Bu Lastri). Before Act 1C, refer ONLY to `"anak kecil yang hilang"` / `"anaknya Bu Lastri"`. |

---

## 2. Chronological Live Dialogue & Narration Ledger

### MILESTONE 1 — PROLOG (*Senja di Jalan Hutan* · Jumat, 18 Okt 1996 · 17.44–18.05) `[LIVE]`

#### P0. Intro Blackscreen (`PrologueCutsceneController` L4219–4260)
- Beat 1: `"Namaku Raka Pratama, umur 26 tahun. Aku bekerja sebagai wartawan di sebuah koran lokal."`
- Beat 2: `"Beberapa hari lalu, seorang anak kecil hilang begitu saja di Desa Jagad Liya. Tanpa jejak, tanpa kabar... seolah ditelan malam."`
- Beat 3: `"Sore ini hujan turun makin deras di sepanjang jalan hutan menuju desa itu. Entah kenapa perasaanku tidak enak... tapi aku harus melihat sendiri apa yang sebenarnya terjadi di sana."`

#### P1. Driving Cruise & Fuel Stall (`PrologueCutsceneController` + `DialogueData`)
- Cruise lines (`PrologueCutsceneController`):
  - `"Hujan sore-sore gini... dingin banget rasanya."` *(Car: `"...kaca depan makin buram, dingin banget udaranya."`)*
  - `"Hutannya terasa agak serem ya... sepi banget, kabutnya juga makin turun."`
  - `"Firasatku kurang enak... semoga kita sebentar lagi sampai di Desa Jagad Liya."`
  - `"Lho... kenapa brebet-brebet?"` / `"Aduh, bensinnya habis... untung di depan ada warung."` *(plus `_Car` variants)*
- Vehicle helper thoughts (`DialogueData`): `Prolog_MotorKedip` (`_Car`), `Moto_DriveNoEngine` (`_Car`), `Moto_StarterNoFuel` (`_Car`), `Moto_HeadlightAtNight`, `Moto_RideInRain`, `Moto_RideInStorm`.

#### P2. Warung Mbah Ningsih & `SQ-01` (`DialogueData` — All `[VO]`)
- **`NPC_MbahNingsih`** (`_Car`) & **`NPC_MbahNingsih_KnownKarno`** (`_Car`) & **`Ambient_PakKarno`** (`_Car`):
  - Pak Karno introduces himself (`"Kenalkan, saya Karno, warga dusun seberang yang mampir ngopi."`), confirms Desa Jagad Liya is right past the west tunnel, warns `"jangan keluyuran setelah maghrib ya. Warga di lembah sana agak tertutup sama orang kota."`
  - Mbah Ningsih introduces herself (`"Panggil saja Mbah Ningsih, Nak."`), asks Raka to sweep wet leaves on the porch (`SapuLidi`) and tidy firewood (`SQ-01`).
- During-task / Re-talk: `NPC_MbahNingsih_DuringTask`, `Ambient_PakKarno_DuringTask` (`_Car`), `Ambient_PakKarno_Known`.
- **`NPC_MbahNingsih_AfterTask`** (`_Car`):
  - Raka reports finishing chores AND finding **kliping koran lama tahun 1978 tentang bendungan Desa Jagad Liya** (`Note01_Kliping1978`) under the bench.
  - Mbah Ningsih warns: `"Kalau sudah lewat terowongan barat dan malam turun, jangan sekali-kali ke arah beringin utara."` & `"Kalau warga di sana mendadak hilang dari jalanan, cepat kunci pintu dan tunggu sampai pagi."` Gives **`1 Bandage`**.
  - Pak Karno points Raka to the old roadside hut (`M1_B03_GubukJalan`) where the road foreman keeps spare fuel.
  - Raka thought: `"Dua orang itu sama-sama mewanti-wanti soal desa di balik terowongan... ada apa sebenarnya di Desa Jagad Liya?"`
- Repeat: `NPC_MbahNingsih_Repeat` (`_Car`).

#### P3. Gubuk Note & Pos Pantau Pak Warsito (`DialogueData` — `[VO]` + `PrologueCutsceneController`)
- **`Prolog_ReadGubukNote`**: `"Catatan dari Penjaga Pos Warsito... kunci gubuk ditaruh di Pos Pantau ujung barat. Aku cek ke sana dulu."`
- Pos Pantau scare (`PrologueCutsceneController` L870–886): `"Eh... apaan itu?"` → `"Lah, kok lampunya mati...?"`
- **`Prolog_MandorWarsito_Intro`** (`_Car`) `(cutscene, lock)`:
  - Pak Warsito startled back (was relieving himself in the bushes; old pos lamp wiring flickers).
  - Raka introduces himself: **`"Saya Raka, motor saya mogok kehabisan bensin di depan warung Mbah Ningsih."`** & **`"Saya mau ke Desa Jagad Liya, Pak. Saya wartawan, mau cari tahu soal kabar anak kecil yang hilang di sana."`**
  - Pak Warsito introduces himself (`"Saya Warsito, penjaga pos jalur hutan sini."`), grants key/fuel, warns: atmosphere strange for last 3 days, villager sped out 2 days ago refusing to stop, west tunnel lights die on their own, shift workers refuse night watch, faint gamelan heard from tunnel mouth last night, **`"jangan sekali-kali berhenti di tengah."`**
  - Raka thought: `"Mbah Ningsih, Pak Karno, sekarang Pak Warsito... semuanya memperingatkan hal yang sama tentang Desa Jagad Liya."`
- Repeat: `NPC_PakWarsito_Repeat`.

#### P4. Engine Start & Act 6 Tunnel Fake-Out (`DialogueData` + `PrologueCutsceneController`)
- **`Prolog_EngineStarted`** (`_Car`): `"Akhirnya nyala juga... cepat masuk ke terowongan sebelum kabutnya makin tebal."`
- Act 6 Corridor (`PrologueCutsceneController` L3705–3753):
  - Whisper: `"…Rakaaa…"`
  - Raka: `"Siapa itu…?"` → `"AAAAHHH!! Apa itu?!"` → `"Jangan mogok dulu! Ayo jalan!"` → `"A-ayo nyala… jangan mati sekarang, kumohon!!"`
- **End-of-Prolog Knowledge Snapshot:**
  - **KNOWN:** Raka (26, journalist) is heading to Desa Jagad Liya for an unnamed missing child; read 1978 dam newspaper clipping (`Note01`); warned by Mbah Ningsih, Pak Karno, & Pak Warsito about Beringin Utara, disappearing villagers at night, failing tunnel lights, and faint gamelan; experienced terrifying silhouette/voice calling `"Rakaaa"` in the 1978 tunnel before blacking out.
  - **LOCKED:** Everything inside the village, Mas Darma, Bu Lastri, `"Laras"`, `"Ratna"`, `"1981"`, ritual lore.

---

### MILESTONE 2 — ACT 1A (*Bangun di `B18` & Drone View* · Sabtu, 19 Okt 1996 · 15.30–15.45) `[LIVE]`

#### 1A-1. Wake-Up & 4 Room Inspectables (`DialogueData` — All `[VO]`)
- **`Act1_WakeUp_Monologue`** `(lock)`:
  1. `"Ugh... kepalaku berat banget... Aku... di mana ini?"`
  2. `"Bukannya tadi aku masih di dalem terowongan ya? Kayak ada sesuatu yang ngejar di belakang..."`
  3. `"Bentar... rasanya asing sekali. Coba aku lihat sekeliling dulu."`
- **`Act1_DoorLocked_BeforeInspect`**: `"Pintunya nggak bisa dibuka... coba aku periksa dulu sekeliling kamar ini."`
- **`Act1_Inspect_TehMinyak`**: `"Ada segelas teh masih hangat sama botol minyak kayu putih... berarti ada yang bawa dan merawatku ke sini."`
- **`Act1_Inspect_JamDinding`**: `"Jam setengah empat sore...? Tunggu, kemarin waktu masuk terowongan sudah hampir maghrib. Berarti aku nggak sadar dari kemarin sore sampai sore ini..."`
- **`Act1_Inspect_FotoRatna`**: `"Foto lama yang sudah menguning... kelihatannya potret tahun delapan puluhan. Di pojoknya cuma ada inisial 'R.'"`
- **`Act1_Inspect_JendelaKamar`**: `"Di luar udah terang, tanahnya basah bekas hujan... aku udah keluar dari terowongan. Tapi ini rumah siapa?"`

#### 1A-2. Doorway Meeting with Mas Darma (`Act1_KangDarma_Intro` — `cutscene, lock`, All `[VO]`)
1. *(KangDarma)* `"Eh... udah bangun toh, Mas?"`
2. *(KangDarma)* `"Pelan-pelan aja, jangan buru-buru gerak dulu. Dari semalam sampai siang tadi badan Mas panas dingin banget."`
3. *(Raka)* `"Maaf, Mas... saya di mana ini? Bukannya terakhir saya masih di dalem terowongan ya?"`
4. *(KangDarma [REVEALS:KangDarma])* `"Tenang dulu, Mas. Kenalkan, saya Darma, tukang bengkel deket gerbang sana."`
5. *(KangDarma)* `"Kemarin menjelang maghrib saya nemuin Mas pingsan di mulut keluar goa, jadi langsung saya bawa ke sini. Sekarang sudah besok sorenya, hampir seharian penuh Mas nggak sadar."`
6. *(Raka)* `"Seharian penuh...? Tunggu, Mas, kendaraan saya gimana?! Terus di dalem terowongan kemarin lampunya mati semua, kayak ada sosok di belakang..."`
7. *(KangDarma)* `"...Terowongan buatan tujuh delapan itu emang pengap, Mas. Kalau kabut udah turun, orang baru sering linglung sendiri."`
8. *(KangDarma)* `"Kendaraan Mas aman, udah saya dorong ke bengkel depan. Cuma semalam kehujanan berat jadi businya kemasukan air, ditambah tebing terowongan longsor ketutup total."`
9. *(KangDarma)* `"Yaudah, nggak usah dipikirin berat dulu. Biar saya ceritain sekilas tentang Desa Jagad Liya ini sebelum kita keluar ke bengkel."`

#### 1A-3. 5-Shot Village Aerial Drone Narration (`Act1IntroController` L818–860 — Speaker: `MAS DARMA`, `[VO]`)
1. `"Desa Jagad Liya ini tersembunyi di dasar lembah. Satu-satunya jalan keluar masuk cuma lewat terowongan barat yang semalam tertutup longsor."`
2. `"Di tengah desa ada warung Bu Sari, pos ronda Pak Slamet, pendopo, sampai Balai Desa Pak Lurah Suroto. Kalau sore desa masih ramai dan tenang."`
3. `"Di selatan terhampar sawah yang nggak pernah gagal panen. Tapi di sisi timur, jembatan beton menuju seberang sungai selalu dirantai menjelang malam."`
4. `"Satu pesan saya, Mas... jangan melewati Beringin Utara atau keluyuran lewat jam enam sore. Kalau dengar ada yang memanggil dari kabut, jangan menoleh."`
5. `"Sementara Mas tenangin pikiran dulu selagi terang. Abis ini kita keluar cek kendaraan Mas di bengkel depan."`

#### 1A-4. Bedroom Doorway Continuation (`Act1_KangDarma_AfterDrone` — `cutscene, lock`, All `[VO]`)
1. *(KangDarma)* `"Nah, kurang lebih begitu keadaan desa kami, Mas. Tenang kalau sore begini..."`
2. *(Raka)* `"Makasih banyak udah nolongin saya, Mas Darma. Saya mau cek kendaraan saya dulu, sekaligus sebenarnya saya wartawan dari kota yang mau cari tahu soal kabar anak kecil yang hilang di desa ini."`
3. *(KangDarma)* `"...Anak kecil yang hilang? Maksud Mas, anaknya Bu Lastri? Ssst, jangan disebut keras-keras di luar nanti, Mas."`
4. *(KangDarma)* `"Ayo keluar ikut saya ke bengkel depan sekarang, biar Mas lihat sendiri kendaraannya. Sekalian saya pinjemin senter sama HT sebelum Mas ketemu Bu Lastri."`

#### End-of-Act-1A Knowledge Snapshot *(CRITICAL GATE FOR ACT 1B!)*
- **ALREADY ESTABLISHED (NEVER REPEAT AS NEW INFO IN ACT 1B):**
  - Mas Darma already introduced himself (`"saya Darma, tukang bengkel deket gerbang sana"`) and Raka already addresses him as `"Mas Darma"`.
  - Raka already told Mas Darma he is a journalist from the city investigating the missing child.
  - Mas Darma already told Raka: found unconscious near tunnel exit yesterday before maghrib, fever overnight, now next afternoon (`15.30`), vehicle pushed to `B17_BengkelMotor`, spark plug got waterlogged in heavy rain, west tunnel (`L09`) completely blocked by landslide.
  - Mas Darma already explained village layout (Warung Bu Sari, Pos Ronda Pak Slamet, Pendopo, Balai Desa Pak Lurah Suroto, Sawah Selatan never fails harvest, East Concrete Bridge chained before night, Beringin Utara taboo, 18.00 curfew, don't look back if called from fog).
  - Mas Darma already warned not to talk loudly outside about Bu Lastri's missing child, and already offered to lend Flashlight & HT at `B17` before Raka visits Bu Lastri.
  - Raka already saw the yellowed 1980s photo in `B18` with initial `'R.'` (does NOT know who `'R.'` is).
- **STILL LOCKED (STRICTLY FORBIDDEN IN ACT 1B):**
  - Missing child's name **`"Laras"`** (unlocked ONLY when meeting Bu Lastri in **Act 1C**!).
  - **`"Ratna"`**, **`"1981"`**, Darma's dead sister backstory (foreshadowed silently through hesitation only; unlocked in **Act 1E / Act 2C / Act 4**).
  - **`"Perjanjian Sela"`**, **`"Ritual Sedekah Batas"`**, **`"Pinilih"`**, **`"1951 / 1966"`** cycle, **`"Jagad Liya"`** as a spirit realm, **`"Penari Merah"`**, **`"Abdi Kraton"`**, **`"Ratu Pedut Kidul"`**.
- **SUBTLE DETAIL:** Raka has not yet spoken his own first name `"Raka"` to Mas Darma in Act 1A — resolved naturally during `Act1B_Escort_Walk_1` (`"Siap, Mas Darma. Panggil Raka aja."`).

---

### MILESTONE 2 — ACT 1B (*Escort `B18` → `B17`, Serah Terima Alat, Warga Ambient & `DOC-01`* · Sabtu, 19 Okt 1996 · 15.45–16.10) `[LIVE · ALL 55 LINES [VO] — ACT1B_VOICE_ATLAS rbxassetid://105225148785186 (45 unique clips, 348.01s)]`

#### 1B-1. Escort Walk (`B18` → `B17_BengkelMotor`, ~105 studs @ `6.6 studs/s` = ~16.5s)
- **`Act1B_Escort_Walk_1`** *(non-blocking, `progress = 0.08`)*:
  1. *(KangDarma)* `"Pelan-pelan keluarnya, Mas, halaman depan masih becek habis hujan."`
  2. *(Raka)* `"Siap, Mas Darma. Panggil Raka aja."`
- **`Act1B_Escort_Walk_2`** *(non-blocking, `progress = 0.52`)*:
  1. *(Raka)* `"Selain terowongan barat, memang nggak ada jalan lain keluar?"`
  2. *(KangDarma)* `"Nggak ada, Mas Raka. Timur sungai deras, utara hutan rapat."`
- Wait callout: **`Act1_Escort_WaitPlayer`** → *(KangDarma)* `"Sini, Mas... jangan ketinggalan. Bengkelnya nggak jauh di depan."`

#### 1B-2. Workshop Handoff Cutscene at `B17_BengkelMotor` (`NPC_KangDarma` / `_Car` — `cutscene, lock`)
1. *(KangDarma)* `"Tuh, Mas Raka, aman di depan bengkel. Businya udah saya lepas tadi pagi biar kering, tinggal karburatornya belum kebongkar."`
2. *(KangDarma)* `"Besok pagi baru sempat saya beresin tuntas. Sekring lampu bengkel juga lagi putus, jadi sore ini dalemnya agak remang."` *(tease `SQ-04`)*
3. *(Raka)* `"Nggak masalah, Mas Darma. Saya udah kebantu banget kendaraan saya diamanin ke sini."` *(Car: `"kendaraan kami"`)*
4. *(KangDarma)* `"Nah, sesuai janji tadi... bawa senter sama HT cadangan saya dulu. Puter aja ke saluran tiga."`
5. *(KangDarma)* `"Di lembah sini belum ada telepon, Mas. Paling cuma pakai HT buat kabar-kabaran, kalau ada apa-apa panggil saya di saluran tiga."` *(1996 historically authentic — no cell signal anachronism!)*
6. *(Raka)* `"Makasih banyak, Mas. Tadi di rumah Mas sempet wanti-wanti jangan sebut soal anaknya Bu Lastri keras-keras... memangnya kenapa?"`
7. *(KangDarma · Worried · pause 1.1s)* `"...Di kampung sini, urusan orang hilang selalu ditutup rapat, Mas. Nggak ada yang mau bahas."`
8. *(KangDarma · Serious · Warn · pause 0.85s)* `"Kalau nanti Mas ketemu Pak Lurah atau warga lain, jangan langsung kelihatan kayak lagi ngorek berita."`
9. *(Raka)* `"Paham, Mas. Kebetulan kamera film saya masih aman di tas. Sebelum ke rumah Bu Lastri, saya keliling ambil beberapa foto desa dulu aja."`
10. *(Raka)* `"Longsoran terowongan, gerbang depan, sama suasana sore di tengah kampung... biar kelihatan kayak liputan desa biasa."`
11. *(KangDarma)* `"Nah, itu lebih aman, Mas Raka. Habis foto-foto, rumah Bu Lastri ada di ujung selatan sana. Pelan-pelan aja ngobrolnya, beliau masih syok banget."`
- Re-talk contextual: **`Act1B_Darma_DuringDOC01`** & **`Act1B_Darma_AfterDOC01`**.

#### 1B-3. `DOC-01` Photo Thoughts & Completion (`DialogueData` — non-blocking)
- **`Act1B_Photo_Longsor`**: `"Masuk. Tebing terowongan barat benar-benar ketutup total, nggak mungkin keluar lewat sini sebelum dibersihkan."`
- **`Act1B_Photo_Gerbang`**: `"Gerbang Desa Jagad Liya... kalau dilihat sore begini, tenang sekali. Beda jauh sama peringatan orang-orang di jalan tadi."`
- **`Act1B_Photo_PusatDesa`**: `"Warganya kelihatan santai ngobrol sore begini, padahal baru saja ada anak kampung yang hilang... aneh juga."`
- **`Act1B_DOC01_Complete`**: `"Foto pembukanya udah cukup. Sekarang waktunya saya mampir ke rumah Bu Lastri di ujung selatan."`

#### 1B-4. 4 Afternoon Ambient Villagers (`cutscene, lock` + `_Repeat`, Unhurried Natural Introductions) & North Warning
- **`Act1B_Ambient_PakKarno`** (+ `_Repeat`): Warm reunion back-and-forth with Raka from Warung Mbah Ningsih yesterday; explains he crossed before heavy rain & got stuck by landslide too; reiterates warning against approaching Beringin Utara.
- **`Ambient_PakGito`** (+ `_Repeat`): Polite afternoon greeting → Raka introduces himself (`"Raka"`) → Gito introduces himself returning from south ricefields, full harvest despite pests next village over, warns everyone leaves fields when dusk kentongan sounds.
- **`Ambient_MbokTini`** (+ `_Repeat`): Polite post-rain greeting → Raka introduces himself (`"Raka"`) → Mbok Tini hurrying to shop before lock-up → understated, hushed sympathy for Bu Lastri at the south end without blabbing secrets in public.
- **`Ambient_MasBagus`** (+ `_Repeat`): Polite stranger greeting (`"orang baru di sini ya?"`) → Raka introduces himself (`"Raka"`) → Bagus introduces himself as outsider timber driver stuck by `L09` landslide → Raka confirms he's stuck too → Bagus shares unease about villagers looking away over the boarded-up `B15` school.
- **`Act1B_NorthBorder_Warning`** *(Thought)*: Recalls Mas Darma & Mbah Ningsih's warning against crossing Beringin Utara.
- **Additional Afternoon Ambient Villagers (text-only, spawned from server start until Act 2A `20.15`):**
  - **`Act1B_Pre_BuSari`** (`B04` behind counter), **`Act1B_Pre_PakSlamet`** (`B05` Pos Ronda), **`Ambient_BuNarti`** (`B02` alun-alun), **`Ambient_PakHendra`** (`B16` Balai Desa), **`Ambient_MbahKarto`** (`B03` Musholla, auto-hunch), **`Ambient_KangYanto`** (south lane), **`Ambient_BuWati`** (north lane). All polite, grounded 1996 greetings with zero spoilers (`"Laras"`, `"1981"`, `"Ratna"` stay locked).

#### End-of-Act-1B Knowledge Snapshot *(CRITICAL GATE FOR ACT 1C!)*
- **NEWLY ESTABLISHED IN ACT 1B:** Mas Darma now knows Raka's name (`"Mas Raka"`); Raka has **Flashlight** + **HT (Ch 3)** (valley has no 1996 telephone lines); Raka knows workshop fuse is blown (`SQ-04` tease), saw boarded-up SD mentioned by Mas Bagus (`B15` tease), photographed `L09` landslide + `GerbangWening_3D` + lively afternoon village (`DOC-01` 3/3), and is now heading south to **`B01_FamilyHouse`** to meet **Bu Lastri**.
- **STILL LOCKED:** Name **`"Laras"`** (unlocked ONLY by Bu Lastri in **Act 1C**!), **`"Ratna"`**, **`"1981"`**, **`"Perjanjian Sela"`**, **`"Sedekah Batas"`**, **`"Jagad Liya"`** spirit realm.

---

## 3. Global / World System Dialogues `[LIVE]`

- **Escort Wait Callout:** `Act1_Escort_WaitPlayer` → *(KangDarma)* `"Sini, Mas... jangan ketinggalan. Bengkelnya nggak jauh di depan."`
- **Natural World Barriers (`WORLD_BARRIER_VOICE_ATLAS` `[VO]`):**
  - `Barrier_RiverCurrent` / `_2`: Cold fast current on East River (`"Brr... airnya sedingin es..."` / `"Arusnya terlalu deras..."`).
  - `Barrier_LoopingFog` / `_2`: North `L03_OldBanyan` Pedut mist (`"Lho... kabutnya pekat banget. Kok jalannya malah kerasa muter balik ke desa?"`).
  - `Barrier_OuterForest` / `_2`: Map 1 forest edge.
  - `Barrier_OuterSouthMarsh` / `_2`: Map 2 south marsh edge.
  - `Barrier_OuterVillageEdge` / `_2`: Map 2 forest perimeter edge.

---

## 4. Upcoming Story Master Canon Gates (`docs/story-master.md` v2.7)

Quick reference of what each upcoming Act beat is canonically allowed to unlock:

| Beat | Time (1996) | New Canon Unlocks / Reveals |
| :--- | :---: | :--- |
| **Act 1B** | Sab 19 Okt · 15.45 | Escort `B18→B17`; vehicle progress & broken workshop fuse (`SQ-04` tease); Flashlight + HT (Ch 3) handoff; `DOC-01` (3 photos: `L09`, `GerbangWening_3D`, village afternoon); 4 ambient villagers (`PakGito`, `MbokTini`, `MasBagus`, `PakKarno` callback). **Still NO `"Laras"`!** |
| **Act 1C** | Sab 19 Okt · 16.10 | Meet **Bu Lastri** (`B01`) → **UNLOCKS name `"Laras"`** + `"hanyut di bendungan"` cover story + Laras's room (`NOTE 02`, `FotoKeluargaLaras`, `SQ-06`). Also `SQ-04` (`B12` wrenches/fuses + one-way shortcut + `B17` lamp). |
| **Act 1D** | Sab 19 Okt · 16.45 | Meet **Bu Sari** (`B04`), **Pak Slamet** (`B05`), **Mbah Wiro** (`B07`), **Pak Lurah Suroto** (`B16`). `SQ-02`, `SQ-03` (`L04` gravestones `1951`, `1966`, `1981 R.` + empty 4th pit), `SQ-05` (`B03`), `DOC-02` (5 photos). |
| **Act 1E** | Sab 19 Okt · 18.15 | Stealth `B16` (`DOC-03`, **`NOTE 06`** 1981 report + 1982 Camat letter), `Screwdriver` from Darma, `B15_SDDesa` (**`NOTE 05`** 1966 teacher diary, `KotakPensilLaras`, `KunciGudangHutan`), blackout `20.15`. |
| **Act 2A** | Sab 19 Okt · 20.15 | Villagers vanished (`DOC-04` #1, Darma HT call), `B06` safe `1978`, `B19` **`NOTE 07`** (anonymous letter draft), `B08` bridge note, **Penari Merah** chase (`L02→B12`), `B09` kerosene, `SW_WoodcutterGubuk` Axe. |
| **Act 2B–2C** | Sab 19 Okt · 21.30–23.40 | Storm + ricefield stealth (`B11`, `B22` `BonekaLaras`, `B23`), `L07`/`B13`, `L06`, East Island (`B24`, `B14` **`NOTE 08`** + BoltCutter, `L05` unlock, `B10` 2F Fuse30A, `RiverDam_3D` + Mas Darma, `B25` **`NOTE 09`** + `LenteraPusaka` + `DOC-04` #2), **Mas Darma sacrifice at `L05`/`B21` + Ratna (1981) photo (`23.40`)**. |
| **Act 3A–3B** | Min 20 Okt · 00.15–02.30 | `B03` revisit, `B20`, break `L03` *Looping Fog* with lit `LenteraPusaka`, `B07` `1951–1996` puzzle (**UNLOCKS full *Perjanjian Sela* / *Jagad Liya* / `NOTE 10`** + Seal #1), `L04` stealth (`DOC-05` #1 new `1996` grave, Seals #2–#3), `L08` Ritual (`DOC-05` #2 no-flash) → pulled into *Jagad Liya*. |
| **Act 4 & Epilog** | Min 20 Okt · 02.30–05.30 | *Jagad Liya* 3 Memory Echoes (`B01`, `B17` Darma HT echo + **`NPC_Ratna`** reveal, `B02`), awaken **`NPC_Laras`**, Final Escape + *Ratu Pedut Kidul* climax, Dawn Epilog (`05.30`) + blackened ricefield hook. |

---

## 5. Legacy / Unrevised Placeholders in `DialogueData` (DO NOT WIRE AS-IS)

These sequences currently exist in `ReplicatedStorage.Shared.DialogueData` from early prototyping and **must be audited/rewritten** before being wired into their respective Acts:

| Sequence ID | Current Status / Conflict with Live Canon | Action Required |
| :--- | :--- | :--- |
| `Prolog_MbahNingsih_Intro`, `_Car` | Unused legacy version superseded by `NPC_MbahNingsih` (`[VO]`). | Keep dormant / do not wire. |
| `NPC_BuLastri`, `NPC_BuSari`, `NPC_PakLurah`, `NPC_MbahWiro`, `NPC_PenjagaRonda`, `NPC_Laras`, `NPC_Ratna`, `Act2_Darma_RadioDesaKosong`, `Act3_Whisper_Beringin` | Early 2–4 line drafts for Act 1C–Act 4 (`cutscene`/`lockPlayer` not set yet). | Expand & align with `horror-dialogue-conversation-craft` + this ledger when implementing each respective Act! |
