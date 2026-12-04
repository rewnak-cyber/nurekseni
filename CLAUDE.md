# Sosyal Medya Üretim Stüdyosu

Tüm komutlar ve yollar **depo kökünden** çalıştırılır. Python paketleri: `pip install -r requirements.txt` (Playwright, ffmpeg, ImageMagick bulut ortamında hazır).

Klasörler (`sosyal-medya/`): `marka/`, `strateji/`, `plan/`, `brief/`, `assets/` (ham görsel/video/müzik/logo), `tasarim/` (tasarım sistemi, şablonlar, ikonlar), `output/` (üretilen dosyalar), `yayin/` (yayına hazır paketler), `topluluk/`, `rapor/`, `araclar/`.
Araçlar: ffmpeg/ffprobe, ImageMagick (`convert`, `identify`), Python Pillow, Playwright+Chromium (HTML→PNG), fontlar: Inter, DejaVu, Free*.

## Sosyal Medya Ekibi (Agent tool, subagent_type)
Her yeni istek önce **sosyal-medya-yonetmeni**'ne gider; o brief'i çıkarır ve ekibi görevlendirir.

```
                         sosyal-medya-yonetmeni (Ekip Lideri)
                                        │
   ┌───────── STRATEJİ ─────────┬──────────── ÜRETİM ─────────────┬──── YAYIN & BÜYÜME ────┬─ KALİTE ─┐
   strateji-uzmani              metin-yazari                       platform-uzmani          kalite-kontrol
   trend-arastirmaci            grafik-tasarimci                   topluluk-yoneticisi
   icerik-planlayici            gorsel-tasarimci                   analist
                                video-editoru
                                ses-tasarimcisi
```

| Birim | Ajan | Sorumluluk | Ana çıktı |
|---|---|---|---|
| Liderlik | `sosyal-medya-yonetmeni` | Brief, görev dağıtımı, iş sırası, teslim | `brief/` |
| Strateji | `strateji-uzmani` | Marka profili, ses tonu, persona, içerik sütunları, KPI, rakip | `marka/`, `strateji/` |
| Strateji | `trend-arastirmaci` | Trend, fikir havuzu, özel günler, viral analiz | `plan/fikir-havuzu.md` |
| Strateji | `icerik-planlayici` | İçerik takvimi, parti plan, kampanya takvimi, post brief'leri | `plan/takvim-*.md` |
| Üretim | `metin-yazari` | Hook, caption, carousel metni, senaryo, `.srt` | `output/*_metin.md` |
| Üretim | `grafik-tasarimci` | Tasarım sistemi, şablon kütüphanesi, infografik, ikon/illüstrasyon, kampanya konsepti, Canva | `tasarim/` |
| Üretim | `gorsel-tasarimci` | Şablonlarla tek tek post/carousel/story/thumbnail + ücretsiz yapay zekâ görsel | `output/*.png` |
| Üretim | `video-editoru` | Reels/TikTok/Shorts/YouTube kurgu, altyazı | `output/*.mp4` |
| Üretim | `ses-tasarimcisi` | Seslendirme metni, lisanslı müzik/SFX, miksaj | `assets/ses/` |
| Yayın | `platform-uzmani` | Platform optimizasyonu, hashtag/SEO, yayın paketi ve saati | `yayin/<tarih_konu>/` |
| Büyüme | `topluluk-yoneticisi` | Yorum/DM yanıt taslakları, moderasyon, kriz | `topluluk/` |
| Büyüme | `analist` | Performans raporu, A/B test, hesap denetimi | `rapor/` |
| Kalite | `kalite-kontrol` | Teknik + marka + hukuk/etik son kontrol | `rapor/kk_*.md` |

**Standart akış:** strateji → grafik tasarım sistemi (bir kez) → trend → plan → metin → (görsel | video + ses) → platform paketi → kalite-kontrol → **kullanıcı onayı** → yayın (kullanıcı) → topluluk → analist → stratejiye geri bildirim.
Ekibin sosyal medya hesaplarına erişimi yoktur; yayın ve yanıt gönderimi kullanıcı onayıyla elle (veya bağlı bir yayın eklentisiyle) yapılır.

## Şablondan görsel üretimi
`node sosyal-medya/araclar/sablon_render.js sosyal-medya/tasarim/sablonlar/<sablon>.html sosyal-medya/output/x.png - veri.json`
Şablonda `{{alan}}` yer tutucuları, `<meta name="boyut">`, carousel için `data-sayfa`, taşma kontrolü için `data-metin` kullanılır.

## Ücretsiz yapay zekâ görsel üretimi
`python3 sosyal-medya/araclar/gorsel_uret.py "<İngilizce istem>" -f instagram-portre -o sosyal-medya/output/x.png`
Zincir: hf-flux (en iyi, günlük anonim kota) → horde (gönüllü GPU, kuyruk) → pollinations (hızlı ama **filigranlı**) → yerel SD-Turbo (CPU, sınırsız, ~20 sn).
Kota/hız sınırına takılan kanal beklemeye alınır, sıradakine otomatik geçilir. `--durum`, `--sifirla`, `--saglayici <kanal>`, `GORSEL_SIRA` ile sıra değiştirme.
Gereken Python paketleri: `pip install -r requirements.txt`. Ağ izinleri: image.pollinations.ai, aihorde.net, huggingface.co, black-forest-labs-flux-1-schnell.hf.space, us.aws.cdn.hf.co (ve HF CDN'leri).

## Platform ölçüleri
| Format | Boyut | Oran | Not |
|---|---|---|---|
| Instagram feed / carousel | 1080x1350 | 4:5 | carousel en fazla 20 kare |
| Instagram kare | 1080x1080 | 1:1 | |
| Story / Reels / TikTok / Shorts | 1080x1920 | 9:16 | güvenli alan: üstten 250px, alttan 340px boş |
| YouTube thumbnail | 1280x720 | 16:9 | < 2 MB |
| YouTube video | 1920x1080 | 16:9 | |
| X (Twitter) görsel | 1600x900 | 16:9 | |
| LinkedIn görsel | 1200x1200 veya 1200x627 | | |
| Facebook feed | 1080x1350 | 4:5 | |

Video teslim: H.264 (yuv420p), AAC 48 kHz, 30 fps, `-movflags +faststart`. Reels/TikTok ≤ 90 sn önerilir.
Dosya adı: `YYYYMMDD_platform_konu_v1.ext`. Türkçe karakterleri (ç, ğ, ı, İ, ö, ş, ü) destekleyen font kullan (Inter / DejaVu).
