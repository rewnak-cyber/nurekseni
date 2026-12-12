# ZAMANIN ÖRTÜSÜ — 10 dakikalık örnek film (v2: dramatik sürüm)
Format: yatay 16:9 · Dil: Türkçe diyalog + Türkçe altyazı · Araç: Kling AI (Omni-Ref + karakter öğeleri)
Toplam: ~10:30 · 14 sahne · ~48 çekim (daha uzun çekimler, daha çok sessizlik)

## v2'de ne değişti
- **Temel kural: Ela hiçbir çağda gözlemci değildir.** Her çağda zulmü bizzat yaşayan kadın odur: Roma'da kızı elinden alınan anne, Atina'da mirasla birlikte amcasına verilen kız, Çin'de adı yazılmayan dul, Hindistan'da saçları kesilen dul, 2002'de kapıdan çevrilen, ikna odasına sokulan, peruk takan öğrenci. Medine'de de bizzat kendisi hakkını alan anne olur. Amaç, izleyicinin onunla birlikte empati kurması.
- **Daha az sahne, daha uzun duruş.** Her ana duyguya zaman tanındı. Hızlı montaj yalnızca yolculuğun ortasında.
- **Duygusal bağlar ve karşılıkları (setup → payoff):**
  - **Peruk kutusu:** Annenin dolapta sakladığı eski peruk (sahne 3). 2002'de Ela'nın kendisi o peruğu takmak zorunda kalır (sahne 9).
  - **Kendi kızı:** Roma'da Ela'nın kendi kızı elinden alınıp çöplüğe bırakılır (sahne 6). Medine'de Ela yine bir kız doğurur; bu sefer kocası kızı sevinçle kucaklar, "diri diri gömülen kız" ayeti okunur (sahne 8).
  - **Prof. Kaya:** Başta Ela'nın nutkuna gülümseyerek destek verir (sahne 4). Sonda Ela ona karşı ayağa kalkar (sahne 13).
  - **"Korkma, yanındayım":** Annenin anlattığı cümle (sahne 3). Ela'nın mitingde söylediği cümle (sahne 11). Annenin sonunda fark etmesi (sahne 12).
- **Ela sıradan bir kız:** Güzel değil, makyajsız, gözlüklü, dağınık saçlı, kalabalıkta fark edilmeyecek biri.

---
## KARAKTER KİTABI
Her çekimde aynı tarifi kullan. Kling'de karakter öğesi (Element) olarak kaydedilecek.
**Genel kural:** Kimse manken gibi görünmesin. Gerçekçi cilt, kusurlar, sıradan yüzler.

| Kod | Karakter | Tarif (Kling için) |
|---|---|---|
| **ELA** | 20, sosyoloji öğrencisi. Sıradan, göze çarpmayan, kendinden emin görünmeye çalışan biri. Başı açık. Yüzü her çağda aynı. | `ELA: ordinary-looking 20-year-old Turkish woman, NOT a model, plain realistic face, slightly round full cheeks, small tired brown eyes, thick unshaped eyebrows, faint acne marks on her cheeks and forehead, no makeup, slightly uneven skin tone, thin wire-frame glasses, frizzy dark-brown hair pulled into a messy low bun with loose strands, average slightly chubby build, oversized faded gray hoodie` |
| **SELMA (2026)** | Annesi, 46. Başörtülü, yorgun ama sıcak. | `SELMA_NOW: 46-year-old ordinary Turkish mother, tired kind face, crow's feet, a few gray hairs visible at the temple under a plain beige headscarf, no makeup, worn knit cardigan` |
| **SELMA (2002)** | Annesinin gençliği, 22. Başı açık. | `SELMA_2002: 22-year-old ordinary Turkish woman, same face as SELMA_NOW but young, uncovered long straight black hair in a low ponytail, round glasses, slightly nervous, faded denim jacket, early 2000s style` |
| **ZEYNEP** | Başörtülü sınıf arkadaşı, 20. Sessiz, onurlu. | `ZEYNEP: ordinary 20-year-old Turkish woman, gentle plain face, freckles, hazel eyes, plain olive-green headscarf, cheap backpack, cream sweater` |
| **YUSUF** | İhraç edilmiş binbaşı, 45. | `YUSUF: 45-year-old Turkish man, short graying hair, mustache, tired dignified eyes, old brown civilian jacket` |
| **PROF. KAYA** | Hoca, 60. | `PROF_KAYA: 60-year-old Turkish male professor, bald with a trimmed gray beard, rimless glasses, dark suit, smug expression` |

**Her istemin sonuna:** `realistic, unglamorous, natural skin texture, cinematic 35mm, film grain`
**Negatif:** `beautiful model, glamour, makeup, perfect skin, fashion, airbrushed`

## Görsel ve müzik dili
- **2026:** Sıcak ama soluk. El kamerası. Müzik yok, yalnızca ortam sesi.
- **Yolculuk:** Her çağ kendi rengiyle (Roma: kırmızı-kandil, Atina: soluk altın, Çin: mavi yağmur, Hindistan: turuncu toz). Tek bir ney + çello teması, her durakta biraz daha kırılır.
- **Medine:** Beyaz, berrak sabah ışığı. Tema ilk kez tamamlanır, huzurlu.
- **2002:** Soğuk, mavi-gri, grenli. Floresan vızıltısı.
- **Final:** Sıcak gün ışığı. Tema bütün orkestrayla döner.
- **Sessizlik bir araçtır:** En sert anlarda müzik tamamen kesilir.

**Kesin kurallar:**
- Hz. Peygamber, ailesi ve sahabe **asla gösterilmez** (yüz, siluet, figür yok).
- Gerçek kişilerin yüzü üretilmez.
- Tarihî iddialar kaynak notlarına dayanır.

---
## SAHNE 1 — Açılış: El ele (00:00–00:35)
Siyah ekranda kalp atışı. Ardından 1998'in grenli görüntüsü.

| # | Süre | Çekim / istem | Ses |
|---|---|---|---|
| 1.1 | 10 sn | `Aerial shot over a Turkish highway in October 1998, an endless human chain of ordinary people holding hands along the roadside, women in headscarves and women without side by side, 1990s documentary film grain, overcast, slow glide` | Rüzgâr. Uzaktan bir kadın sesi slogan atmaya başlar, sonra susar. |
| 1.2 | 10 sn | `Close-up of SELMA_2002 in the human chain, her hand trembling in the hand of a woman in a headscarf, she glances nervously at police in the distance, handheld, film grain` | DIŞ SES (SELMA, bugün, kısık): "Korkuyordum. Herkes korkuyordu." |
| 1.3 | 8 sn | `Extreme close-up: two hands clasped, one young, one older, knuckles white, rain drops falling on them, slow motion` | DIŞ SES: "Ama biri elimi bırakmadı." |
| 1.4 | 7 sn | Siyah ekran, başlık | Kalp atışı durur. **ZAMANIN ÖRTÜSÜ** |

## SAHNE 2 — 2026, Ela'nın odası: "Başörtüsü mağduriyeti 101" (00:35–01:10)

| # | Süre | Çekim / istem | Diyalog |
|---|---|---|---|
| 2.1 | 12 sn | `ELA in her messy small bedroom at night, filming herself with a phone on a ring light, smirking and talking sarcastically to camera, posters and laundry in background` | ELA (alaycı): "Bugünkü konumuz: başörtüsü mağduriyeti. Yirmi yıldır aynı ağlama. Arkadaşlar, 2026'dayız, biraz ilerleyin." |
| 2.2 | 8 sn | `Close-up of ELA's phone screen glow on her face, she taps POST, notifications start popping, she grins` | Bildirim sesleri |
| 2.3 | 10 sn | `ZEYNEP alone at night on a bus, watching something on her phone, her face slowly freezing, she locks the screen and looks out of the dark window` | Sessizlik. Otobüs uğultusu. |

## SAHNE 3 — 2026, ev: Peruk kutusu (01:10–02:20)

| # | Süre | Çekim / istem | Diyalog |
|---|---|---|---|
| 3.1 | 10 sn | `Small modest kitchen, SELMA_NOW silently watching ELA's mocking video on her own phone at the table, her jaw tightening, warm dim lamp light` | (Video sesi hafifçe: "...biraz ilerleyin.") |
| 3.2 | 12 sn | `SELMA_NOW standing up slowly, taking an old cardboard box from the top of a wardrobe and placing it in front of ELA, ELA looking annoyed` | SELMA: "Aç şunu." ELA: "Anne, yine mi?" |
| 3.3 | 10 sn | `Close-up of ELA's hands opening the box, inside a cheap old brown synthetic wig, a faded student ID card, and a folded official paper` | Müzik yok. Kutunun kapağının sesi. |
| 3.4 | 14 sn | `Close-up of SELMA_NOW, eyes wet, voice steady, holding the wig gently like something fragile` | SELMA: "Başörtülü arkadaşlarım bunu takıp girdi fakülteye. Başlarının üstüne başka birinin saçını geçirip. Tuvalette ağlayarak." |
| 3.5 | 10 sn | `ELA laughing awkwardly, uncomfortable, pushing the box back` | ELA: "Anne, bu çok dramatik. Bir peruk yüzünden mi ağlıyorsun?" |
| 3.6 | 14 sn | `SELMA_NOW looking at ELA for a long silent moment, then speaking quietly, almost to herself, slow push-in` | SELMA: "Mitingde bir abla vardı. Polis üstümüze geldiğinde kaçacaktım. Elimi tuttu: 'Korkma, yanındayım' dedi. Yüzünü hiç unutmadım." |

## SAHNE 4 — 2026, seminer: Herkesin önünde (02:20–03:20)

| # | Süre | Çekim / istem | Diyalog |
|---|---|---|---|
| 4.1 | 8 sn | `University seminar room, about 25 students, ELA standing at the front presenting, PROF_KAYA sitting at the side with arms crossed, ZEYNEP in the second row` | PROF. KAYA: "Buyurun Ela Hanım, 'Modern kadın' konusu." |
| 4.2 | 14 sn | `ELA speaking confidently to the class, gesturing, a slide behind her shows a blurred European city, handheld` | ELA: "Batı kadına değer verdi, hak verdi, özgürlük verdi. Medeniyet budur. Bazıları ise yirmi yıl önceki bir yasağı hâlâ kimlik yapıyor." |
| 4.3 | 8 sn | `PROF_KAYA nodding with a smug approving smile` | — |
| 4.4 | 10 sn | `ZEYNEP raising her hand slowly, voice shaking but steady` | ZEYNEP: "Annem okulunu bitiremedi. Diploması yarım kaldı. Bu bir 'kimlik' mi, Ela?" |
| 4.5 | 10 sn | `ELA smirking, some students laughing quietly, ZEYNEP's face flushing red` | ELA: "Videomu izlemişsin demek. Ağlamaya devam." |
| 4.6 | 10 sn | `ZEYNEP picking up her bag and walking out of the seminar room in silence, the door closing softly, the room silent, ELA's smile fading slightly` | Sessizlik. Kapı sesi. |

## SAHNE 5 — Kopuş (03:20–03:35)

| # | Süre | Çekim / istem | Ses |
|---|---|---|---|
| 5.1 | 15 sn | `ELA alone in the empty corridor after class, she leans on the wall, the fluorescent lights flicker, dust particles freeze in mid-air, sound drains away, the floor dissolves into golden light and she falls, camera tilts down with her` | Her şey susar, tek bir derin ney sesi |

## SAHNE 6 — Roma, MS 1. yüzyıl: Kendi kızını sokağa bıraktırıyorlar (03:35–04:45)
*Ela bu çağda yeni doğum yapmış genç bir annedir. Kocası, Roma hukukundaki babalık yetkisiyle (patria potestas) bebeğin terk edilmesine (expositio) karar verir. Ela'nın söz hakkı yoktur. Kaynak: Hilarion'un mektubu, "Erkekse bırak yaşasın; kızsa at."*

| # | Süre | Çekim / istem | Diyalog |
|---|---|---|---|
| 6.1 | 10 sn | `ELA, exhausted and sweaty, lying on a simple Roman bed after childbirth, a midwife placing a crying newborn on her chest, ELA confused then overwhelmed with love, oil lamps, red-ochre light` | EBE: "Bir kız." ELA (fısıltı, şaşkın): "…Benim mi?" |
| 6.2 | 12 sn | `A cold Roman husband in a toga entering, glancing at the baby without emotion and gesturing to an old servant to take her, ELA clutching the baby tighter` | KOCA: "Kız. Besleyemem. Götür, çöplüğe bırak." |
| 6.3 | 12 sn | `ELA begging on her knees, grabbing the hem of his toga, he pulls away, the servant takes the baby from her arms, ELA held back by another woman, screaming` | ELA: "Hayır! O benim kızım! Bana sormadın bile!" KOCA: "Bu evde karar benim." |
| 6.4 | 14 sn | `Night, ELA barefoot and still bleeding, stumbling through dark Roman streets to a garbage heap outside the city walls, searching through refuse by moonlight, desperate, handheld` | Uzaktan bir bebek ağlaması |
| 6.5 | 14 sn | `ELA finding the swaddled baby among the refuse, lifting her to her chest, collapsing to her knees sobbing, close-up, moonlight` | ELA (hıçkırarak): "Buradayım… buradayım. Kız diye mi?.. Sadece kız diye mi?" |
| 6.6 | 8 sn | `ELA holding the baby as a red-golden light swallows them both, the baby slowly fading from her arms` | Ela çığlık atar, ses kesilir |

## SAHNE 7 — Yolculuk: Atina, Çin, Hindistan (04:45–05:45)
*Her durakta Ela'nın başına gelir. Her biri 20 sn. Sesi her durakta daha çok kırılır.*

| # | Süre | Çekim / istem | Ses |
|---|---|---|---|
| 7.1 | 20 sn | `Ancient Athens, ELA in a plain chiton standing beside her father's funeral bier, male relatives discussing over her head, then her guardian placing her hand into the hand of an old uncle as part of the inheritance, ELA staring in horror, pale gold light` | AMCA (Ela'ya bakmadan): "Miras evde kalsın. Kız da mirasla birlikte bana gelir." ELA (iç ses): "Babamın malı… ve ben. Aynı şey." |
| 7.2 | 20 sn | `6th century China, rain, ELA as a young widow in white mourning hanfu kneeling in the courtyard, her infant son's name being written into the family register by an elder while her name is not, the elder tells her to bow to her baby son` | YAŞLI: "Kız babaya, kadın kocaya, dul oğluna itaat eder. Artık bu bebeğe itaat edeceksin." ELA (iç ses): "Adım yok…" |
| 7.3 | 20 sn | `Ancient India, ELA as a newly widowed woman, her long hair being cut off by other women in silence, her colored sari replaced with plain white, then pushed to sit among silent widows against a wall, orange dust light` | DIŞ SES: "Kadın asla bağımsız olamaz." ELA (fısıltı, saçları yere düşerken): "Ben… yokum." |

## SAHNE 8 — Medine, 7. yüzyıl: Kendi kızı, kendi payı (05:45–06:40)
*Roma'nın aynası. Ela burada da yeni doğum yapmış bir annedir, ama bu sefer her şey tersine döner. Hz. Peygamber ve sahabe gösterilmez. Sıradan, isimsiz insanlar.*

| # | Süre | Çekim / istem | Ses / Meal |
|---|---|---|---|
| 8.1 | 8 sn | `Dawn in 7th century Medina, palm groves and mud-brick houses, soft white-gold light, birds, slow glide` | Sessizlik, kuş sesleri |
| 8.2 | 16 sn | `ELA lying after childbirth in a simple mud-brick room, a midwife placing a newborn girl on her chest, ELA tensing in fear, then an ordinary young husband entering and lifting the baby girl toward the morning light with tears of joy, kissing her forehead` | EBE: "Bir kız." Ela'nın yüzünde korku. KOCA (sevinçle): "Elhamdülillah… Rabbimizin rahmeti." MEAL (dış ses): "Diri diri toprağa gömülen kıza sorulduğu zaman: Hangi günah yüzünden öldürüldü?" (Tekvîr 81:8-9) |
| 8.3 | 14 sn | `A sunlit courtyard, ELA sitting among other women, an elderly man placing a small pouch of coins and a written share into ELA's own hands, she looks at the coins in disbelief` | YAŞLI: "Babanın mirasından payın. Senin hakkın, kızım." MEAL: "Ana-babanın ve yakınların bıraktığından erkeklere bir pay, kadınlara da bir pay vardır." (Nisâ 4:7) |
| 8.4 | 16 sn | `Close-up of ELA holding her baby daughter in one arm and the coin pouch in the other hand, soft white light, tears streaming, a trembling smile, she presses the baby to her chest` | ELA (iç ses): "Roma'da kızımı çöpe attılar. Burada… adını sordular. On dört asır önce." |

## SAHNE 9 — 2002: Kapı, ikna odası, peruk (06:40–07:50)
*Müzik yok. Floresan vızıltısı.*

| # | Süre | Çekim / istem | Diyalog |
|---|---|---|---|
| 9.1 | 10 sn | `2002 Turkish university gate on a cold gray morning, ELA now wearing a light-blue headscarf, stopped at a metal barrier by security, other students walking past without looking, film grain` | GÜVENLİK: "Bu kılıkla giremezsin." |
| 9.2 | 14 sn | `A small windowless office ("persuasion room"), ELA sitting on a plastic chair facing two officials behind a desk, one pushing a form toward her, harsh fluorescent light` | GÖREVLİ: "Basit bir şey kızım. Aç başını, gir dersine. İmzala şunu." |
| 9.3 | 8 sn | `Close-up of ELA's hand hovering over the form, shaking, the pen clicking` | Saat tik takı |
| 9.4 | 16 sn | `A university restroom, ELA alone in front of a cracked mirror, slowly removing her headscarf and putting on a cheap brown synthetic wig — the same wig from her mother's box — her reflection unrecognizable, she starts crying silently` | — (Yalnızca nefes ve damlayan musluk) |
| 9.5 | 12 sn | `ELA walking into the lecture hall in the wig, students staring, she sits down, her hands gripping the desk, then the wig slips slightly and someone laughs` | Bir öğrencinin kahkahası. Sonra sessizlik. |
| 9.6 | 10 sn | `Close-up of ELA, wig crooked, tears falling onto her notebook, the camera holds on her face` | ELA (iç ses): "Anne… ben ne yaptım sana?" |

## SAHNE 10 — 2002: İhraç edilen subay ve Meclis haberi (07:50–08:25)

| # | Süre | Çekim / istem | Diyalog |
|---|---|---|---|
| 10.1 | 14 sn | `A small tea house, ELA sitting across from YUSUF, he turns an old military cap in his hands, an old CRT TV on the wall` | YUSUF: "Yirmi iki yıl. Bir gün 'eşin başörtülü' dediler. Bir imzayla bitti. Kızım da kapıda kaldı… senin gibi." |
| 10.2 | 12 sn | `Old CRT television showing grainy news footage of a parliament hall in uproar, deputies shouting toward a distant blurred woman in a headscarf seen only from behind at the podium, VHS noise` | HABER: "Başörtülü milletvekili yemin edemeden Genel Kurul'dan çıkmak zorunda kaldı." |
| 10.3 | 9 sn | `ELA and YUSUF watching the TV in silence, the whole tea house silent, glasses of tea untouched` | YUSUF: "Seçilmişi bile kapıda bıraktılar." |

## SAHNE 11 — Miting: "Korkma, yanındayım" (08:25–09:15)
*Filmin doruğu. Müzik ağır çekimde yükselir.*

| # | Süre | Çekim / istem | Diyalog |
|---|---|---|---|
| 11.1 | 10 sn | `Rainy city square in 2002, a peaceful crowd of women holding hands in long lines, headscarved and uncovered side by side, police with shields advancing, cold light, wide` | Slogan uğultusu, yağmur |
| 11.2 | 10 sn | `ELA in her light-blue headscarf in the crowd, she turns and sees SELMA_2002 at the edge, terrified, stepping back to run away` | ELA (fısıltı): "…Anne?" |
| 11.3 | 14 sn | `ELA pushing through the crowd and grabbing SELMA_2002's trembling hand, rain on their faces, the two young women face to face, slow motion, close two-shot` | ELA: "Korkma. Yanındayım." |
| 11.4 | 8 sn | `SELMA_2002 staring at ELA's face in shock, then gripping her hand back and stepping into the chain` | SELMA_2002: "Sen… kimsin?" |
| 11.5 | 8 sn | `Extreme close-up of ELA's eyes widening as she realizes, then a tearful smile, white light beginning to rise` | ELA (iç ses): "O abla… bendim." |

## SAHNE 12 — Dönüş, 2026: Anne (09:15–09:50)

| # | Süre | Çekim / istem | Diyalog |
|---|---|---|---|
| 12.1 | 8 sn | `ELA bursting through the apartment door at dusk, out of breath, back in her gray hoodie, uncovered messy hair` | — |
| 12.2 | 12 sn | `ELA hugging SELMA_NOW tightly in the kitchen, sobbing into her shoulder, SELMA_NOW surprised then holding her` | ELA: "Özür dilerim anne… çok özür dilerim." |
| 12.3 | 15 sn | `SELMA_NOW pulling back to look at ELA's face, a long pause, something like recognition in her eyes, she touches ELA's cheek, slow push-in` | SELMA (yavaşça): "O ablanın gözleri… tıpkı seninki gibiydi." |

## SAHNE 13 — Sınıf ayağa kalkıyor (09:50–10:22)

| # | Süre | Çekim / istem | Diyalog |
|---|---|---|---|
| 13.1 | 8 sn | `Lecture hall, PROF_KAYA blocking ZEYNEP at the front, sneering` | PROF. KAYA: "Sunumunuzu başka zaman yaparsınız. Bu kılıkla öne çıkmanızı istemiyorum." |
| 13.2 | 6 sn | `ELA standing up from the back row, glasses on, voice shaking but firm` | ELA: "Hocam… o bu sınıfın öğrencisi." |
| 13.3 | 10 sn | `One by one, all students stand up in silence, with and without headscarves, men and women, PROF_KAYA stunned, warm sunlight through windows, wide shot from the front` | Tema bütün orkestrayla |
| 13.4 | 8 sn | `ELA walking to the front and taking ZEYNEP's hand, the two standing side by side, close two-shot` | ZEYNEP: "…Teşekkür ederim." ELA: "Özür dilerim. Bana anlatma fırsatı verir misin?" |

## SAHNE 14 — Kapanış (10:22–10:35)

| # | Süre | Çekim / istem | Metin |
|---|---|---|---|
| 14.1 | 5 sn | `Match cut: ELA's and ZEYNEP's clasped hands dissolving into the 1998 film-grain hands from the opening chain` | Kalp atışı geri gelir |
| 14.2 | 5+ sn | Siyah ekran (kurgu) | "Ekim 1998'de milyonlarca insan başörtüsü yasağına karşı el ele tutuştu. Kimisi başörtülüydü, kimisi değil." / **ZAMANIN ÖRTÜSÜ** |

---
## KAYNAK NOTLARI (yayın öncesi kontrol edilmeli)
- **Roma, bebek terki:** *Expositio*. Hilarion'un eşi Alis'e mektubu (MÖ 1, Oxyrhynchus Papirüsü 744): "Doğurursan, erkekse bırak, kızsa at."
- **Roma, vesayet:** *Patria potestas* ve *tutela mulierum*.
- **Atina:** *Epikleros*. Erkek kardeşi olmayan kız, babasının mirasıyla birlikte en yakın erkek akrabayla (çoğu zaman amcayla) evlendirilirdi. Ayrıca *kyrios* (erkek vasi) sistemi.
- **Çin:** Konfüçyüsçü *sancong* "üç itaat" ilkesi; soy kütüğüne (aile kaydına) erkek soyunun işlenmesi.
- **Hindistan:** Manusmriti 5.147–148; dul kadınların dışlanması (saçlarının kazınması, beyaz giyinmeleri).
- **Kur'an:** Tekvîr 81:8-9, Nisâ 4:7.
- **Türkiye:**
  - 28 Şubat süreci ve üniversite kapılarındaki başörtüsü yasağı.
  - "İkna odaları".
  - Peruk takarak derse girmek zorunda kalan öğrenciler.
  - Yüksek Askerî Şûra (YAŞ) ihraçları.
  - 1999 Meclis olayı.
  - Ekim 1998 "el ele" eylemi.
- **Kullanılmayacak:** "Mâcon Konsili kadının ruhu olup olmadığını tartıştı" (efsane).
- **Kapanış yazısı:** Kesin katılımcı sayısı yerine "milyonlarca" denmesi önerilir.
