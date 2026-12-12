# Film projesi: "Zamanın Örtüsü" (çalışma adı)

## Hedef
Duyguyu izleyiciye geçirecek uzun bir yapay zekâ filmi (nihai hedef 30–60 dk).
**İlk etap: 10 dakikalık örnek film.** Fotoğraf slaytı değil, gerçek yapay zekâ videosu.

## Hikâye (kullanıcının anlattığı)
1. **Bugün (2026):** 2000'lerdeki başörtüsü zulmüne inanmayan, başörtülüleri "mağduriyet yapmakla" suçlayan genç bir kız.
   - Annesi başı açık olmasına rağmen 2000'lerde başörtüsü mitinglerine katılmış. Orada gördüğü direnişçi bir abla sayesinde sonradan başını örtmüş; kızına o mücadeleyi anlatıyor. Kız umursamıyor: "Bıktık bu konulardan."
   - Kız üniversitede başörtülü bir arkadaşıyla "Amma da başörtüsü mağduriyeti yaptınız" diye tartışıyor, ciddi bir haksızlık yapıyor. Batı'nın kadına verdiği değer, "çağdaş ve medeni olmak" üzerine bir nutuk atıyor.
2. **Zaman yolculuğu (her durakta kadın olarak yaşıyor):**
   - Orta Çağ / Antik Roma
   - İlk Çağ Yunanistan'ı
   - 6. yüzyıl Çin
   - Hint medeniyeti
   - Her yerde kadın olarak ne kadar değersiz görüldüğünü, miras hakkı verilmediğini, hiçe sayıldığını yaşayarak görüyor.
3. **2002, Türkiye:** Başörtüsü yasakları döneminde üniversitede sınıftan atılıyor, ertesi gün içeri alınmıyor. Babası dindar bir subay olduğu için askeriyeden atılan biriyle tanışıyor. Mitingde annesinin gençliğini görüyor, direnenlerin arasında.
   **Döngü:** Annesine o fikri veren "direnişçi abla" aslında kendisiymiş.
4. **Final:** Kız kendi zamanına döner; yargıladığı arkadaşıyla anlayışla bakışırlar. Başörtülü öğrencilere hâlâ zorbalık yapan bir profesöre karşı tüm sınıf birlikte arkadaşlarının hakkını savunur.
5. **Eklenecekler:** Meclis'ten çıkarılan başörtülü milletvekili (1999), el ele tutuşma eylemi (1998), Kur'an'ın ve Peygamberimiz döneminin kadına verdiği haklar.

**Senaryo:** `SENARYO_10DK.md` (15 sahne, ~60 çekim, Kling istemleriyle).

## Kararlar / açık sorular
- Araç: **Kling AI**: eklenti bağlandı (OAuth). Ücretsiz üyelik, **kredi 0**: üretim için paket/kredi gerekli. Modeller: Kling 4.0 (30 sn'ye kadar, sesli), Omni-Ref (karakter referansıyla tutarlılık). Ücretsiz üyelikte yalnızca 720p.
- Yedek araçlar: Canva AI video (bağlı, çalışıyor), vidIQ (Veo 3.1 / Seedance 2; kredi şu an 0).
- Açık: final, karakter isimleri, format (öneri: yatay 16:9), altyazı.
- Tarihî sahneler belgelenmiş olgulara dayanmalı (ör. Atina'da kadınların meclis ve miras dışında tutulması, Roma'da vesayet).

## Yapılanlar
- 27 sn fotoğraf tabanlı deneme fragmanı: `sosyal-medya/output/film-deneme/` (kullanıcı fotoğraf slaytı istemediğini belirtti).

## Sıradaki adımlar
1. Finali ve kararları kullanıcıdan al.
2. 10 dk senaryo + çekim listesi (her çekim: süre, kamera, diyalog, Kling istemi) → `sosyal-medya/film/`.
3. Karakter referanslarını Kling'de oluştur (kız, anne bugün/2002, başörtülü arkadaş).
4. Test çekimi: kampüs tartışması (15 sn).
