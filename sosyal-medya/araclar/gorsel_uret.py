#!/usr/bin/env python3
"""
Ücretsiz yapay zekâ görsel üretimi — otomatik yedekli (fallback) zincir.

Sıra (varsayılan):
  1. hf-flux       – Hugging Face Space: FLUX.1-schnell (en iyi kalite, anonim günlük GPU kotası)
  2. horde         – AI Horde (gönüllü GPU ağı, anonim; kuyruk 1-25 dk sürebilir)
  3. pollinations  – image.pollinations.ai (FLUX, hızlı; ÜCRETSİZ SÜRÜM FİLİGRAN EKLER)
  4. yerel         – SD-Turbo, bu makinenin CPU'sunda (sınırsız, ~20 sn, daha düşük kalite)

Bir kanal kota/hız sınırına takılırsa (429, "quota", "exceeded" vb.) bekleme süresiyle
işaretlenir ve sonraki çağrılarda o süre dolana kadar atlanır; iş otomatik olarak
sıradaki kanala geçer. Durum: ~/.cache/gorsel_uret/durum.json

Kullanım:
  python3 gorsel_uret.py "istem" -f instagram-portre -o cikti.png
  python3 gorsel_uret.py "istem" -f story -o s.png --saglayici horde
  python3 gorsel_uret.py --durum            # kanalların bekleme durumunu göster
  python3 gorsel_uret.py --sifirla          # tüm beklemeleri temizle
Sıra değiştirme: GORSEL_SIRA="hf-flux,pollinations,horde,yerel"
İstem İngilizce olursa sonuç belirgin şekilde daha iyi olur.
"""
import argparse, io, json, os, random, sys, time, urllib.parse
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")  # klasik CDN indirmesi (izin listesindeki sunucular)
import requests
from PIL import Image

FORMATLAR = {
    "instagram-kare": (1080, 1080),
    "instagram-portre": (1080, 1350),
    "story": (1080, 1920), "reels": (1080, 1920), "tiktok": (1080, 1920), "shorts": (1080, 1920),
    "youtube": (1280, 720), "youtube-video": (1920, 1080),
    "x": (1600, 900), "linkedin": (1200, 627), "linkedin-kare": (1200, 1200),
    "facebook": (1080, 1350), "pinterest": (1000, 1500),
}
VARSAYILAN_SIRA = ["hf-flux", "horde", "pollinations", "yerel"]
FILIGRANLI = {"pollinations"}  # anonim ücretsiz sürüm sağ alta filigran ekliyor
DURUM_DOSYASI = Path.home() / ".cache" / "gorsel_uret" / "durum.json"
KOTA_KELIMELERI = ("quota", "exceeded", "rate limit", "too many", "429", "402",
                   "zerogpu", "gpu task aborted", "kudos", "limit reached")


class KotaHatasi(Exception):
    """Kanal kota / hız sınırına takıldı -> bekleme süresiyle atla."""
    def __init__(self, mesaj, bekleme=3600):
        super().__init__(mesaj); self.bekleme = bekleme


def log(*a): print("[gorsel_uret]", *a, file=sys.stderr, flush=True)


# ---------- durum (bekleme) yönetimi ----------
def durum_oku():
    try: return json.loads(DURUM_DOSYASI.read_text())
    except Exception: return {}

def durum_yaz(d):
    DURUM_DOSYASI.parent.mkdir(parents=True, exist_ok=True)
    DURUM_DOSYASI.write_text(json.dumps(d, indent=2))

def beklemeye_al(kanal, saniye, neden):
    d = durum_oku(); d[kanal] = {"bekle_bitis": time.time() + saniye, "neden": str(neden)[:200]}
    durum_yaz(d); log(f"{kanal} {int(saniye/60)} dk beklemeye alındı: {neden}")

def beklemede_mi(kanal):
    b = durum_oku().get(kanal)
    return bool(b and b["bekle_bitis"] > time.time())


# ---------- yardımcılar ----------
def olcek(w, h, hedef_piksel, kat):
    """En-boy oranını koruyup ~hedef_piksel alanına ve 'kat'ın katlarına ölçekle."""
    s = (hedef_piksel / (w * h)) ** 0.5
    return max(kat, round(w * s / kat) * kat), max(kat, round(h * s / kat) * kat)

def goruntu_dogrula(veri):
    if len(veri) < 5000: raise ValueError(f"çok küçük yanıt ({len(veri)} bayt)")
    img = Image.open(io.BytesIO(veri)); img.load()
    return img.convert("RGB")

def kota_mi(metin):
    m = str(metin).lower()
    return any(k in m for k in KOTA_KELIMELERI)


# ---------- kanallar ----------
def k_pollinations(istem, w, h, seed, negatif):
    gw, gh = olcek(w, h, min(w * h, 1536 * 1536), 16)
    q = {"width": gw, "height": gh, "seed": seed, "nologo": "true", "private": "true",
         "model": "flux", "enhance": "false"}
    if negatif: q["negative_prompt"] = negatif
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(istem) + "?" + urllib.parse.urlencode(q)
    r = requests.get(url, timeout=180)
    if r.status_code in (402, 429): raise KotaHatasi(f"HTTP {r.status_code}", 600)
    if r.status_code != 200: raise RuntimeError(f"HTTP {r.status_code}: {r.text[:150]}")
    if not r.headers.get("content-type", "").startswith("image"):
        if kota_mi(r.text): raise KotaHatasi(r.text[:150], 600)
        raise RuntimeError("görsel olmayan yanıt: " + r.text[:150])
    return goruntu_dogrula(r.content)


def k_hf_flux(istem, w, h, seed, negatif):
    from gradio_client import Client
    gw, gh = olcek(w, h, 1024 * 1024, 32)
    gw, gh = min(gw, 2048), min(gh, 2048)
    try:
        c = Client("black-forest-labs/FLUX.1-schnell", verbose=False)
        sonuc, _ = c.predict(prompt=istem, seed=seed, randomize_seed=False, width=gw, height=gh,
                             num_inference_steps=4, api_name="/infer")
    except Exception as e:
        if kota_mi(e):
            import re
            m = re.search(r"try again in (\d+):(\d+):(\d+)", str(e), re.I)
            raise KotaHatasi(e, int(m[1])*3600 + int(m[2])*60 + int(m[3]) if m else 3600)
        raise
    yol = sonuc["path"] if isinstance(sonuc, dict) else sonuc
    return goruntu_dogrula(Path(yol).read_bytes())


def k_horde(istem, w, h, seed, negatif, zaman_asimi=600):
    gw, gh = olcek(w, h, 768 * 768, 64)  # anonim kullanıcı için kudos gerektirmeyen boyut
    API = "https://aihorde.net/api/v2"
    bas = {"apikey": os.environ.get("HORDE_KEY", "0000000000"), "Client-Agent": "gorsel_uret:1.0:anon"}
    tam = istem + (f" ### {negatif}" if negatif else "")
    govde = {"prompt": tam, "nsfw": False, "censor_nsfw": True, "r2": True,
             "models": ["AlbedoBase XL (SDXL)", "Juggernaut XL", "Deliberate", "stable_diffusion"],
             "params": {"width": gw, "height": gh, "steps": 25, "cfg_scale": 6,
                        "sampler_name": "k_euler_a", "seed": str(seed), "n": 1}}
    r = requests.post(f"{API}/generate/async", json=govde, headers=bas, timeout=60)
    if r.status_code in (402, 403, 429): raise KotaHatasi(f"HTTP {r.status_code}: {r.text[:150]}", 1800)
    if r.status_code not in (200, 202): raise RuntimeError(f"HTTP {r.status_code}: {r.text[:200]}")
    is_id = r.json()["id"]; bitis = time.time() + zaman_asimi
    try:
        while time.time() < bitis:
            time.sleep(6)
            s = requests.get(f"{API}/generate/check/{is_id}", timeout=30).json()
            if s.get("faulted"): raise RuntimeError("Horde işi başarısız oldu")
            if not s.get("is_possible", True): raise RuntimeError("Bu istek için uygun işçi yok")
            if s.get("done"): break
            log(f"horde kuyruk: sıra {s.get('queue_position')} tahmini {s.get('wait_time')} sn")
            if (s.get("wait_time") or 0) > int(os.environ.get("HORDE_MAX_BEKLEME", "1800")):
                raise RuntimeError(f"Horde kuyruğu çok uzun ({s.get('wait_time')} sn), sonraki kanala geçiliyor")
        else:
            raise TimeoutError("Horde zaman aşımı")
        sonuc = requests.get(f"{API}/generate/status/{is_id}", timeout=60).json()
        gen = sonuc["generations"][0]
        if gen.get("censored"): raise RuntimeError("Horde güvenlik filtresi görseli engelledi")
        return goruntu_dogrula(requests.get(gen["img"], timeout=120).content)
    except BaseException:
        try: requests.delete(f"{API}/generate/status/{is_id}", timeout=15)
        except Exception: pass
        raise


_yerel_pipe = None
def k_yerel(istem, w, h, seed, negatif):
    global _yerel_pipe
    import torch
    from diffusers import AutoPipelineForText2Image
    if _yerel_pipe is None:
        log("yerel SD-Turbo yükleniyor (ilk seferde ~2.5 GB indirilir)...")
        _yerel_pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
        torch.set_num_threads(os.cpu_count() or 4)
    gw, gh = olcek(w, h, 512 * 512, 64)
    g = torch.Generator().manual_seed(seed)
    img = _yerel_pipe(prompt=istem, width=gw, height=gh, num_inference_steps=4,
                      guidance_scale=0.0, generator=g).images[0]
    return img.convert("RGB")


KANALLAR = {"pollinations": k_pollinations, "hf-flux": k_hf_flux, "horde": k_horde, "yerel": k_yerel}


# ---------- ana akış ----------
def kapla_ve_kirp(img, w, h):
    """Görseli hedef boyutu tamamen kaplayacak şekilde ölçekle, ortadan kırp."""
    s = max(w / img.width, h / img.height)
    img = img.resize((max(w, round(img.width * s)), max(h, round(img.height * s))), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def uret(istem, w, h, cikti, seed=None, negatif="", sira=None, zorla=None):
    seed = seed if seed is not None else random.randint(0, 2**31 - 1)
    sira = [zorla] if zorla else (sira or VARSAYILAN_SIRA)
    hatalar = {}
    for kanal in sira:
        if not zorla and beklemede_mi(kanal):
            log(f"{kanal} atlandı (beklemede)"); hatalar[kanal] = "beklemede"; continue
        log(f"{kanal} deneniyor ({w}x{h}, seed={seed})...")
        t0 = time.time()
        try:
            img = KANALLAR[kanal](istem, w, h, seed, negatif)
        except KotaHatasi as e:
            beklemeye_al(kanal, e.bekleme, e); hatalar[kanal] = f"kota: {e}"; continue
        except ImportError as e:
            hatalar[kanal] = f"paket eksik: {e}"; log(f"{kanal} kullanılamıyor: {e}"); continue
        except Exception as e:
            if kota_mi(e): beklemeye_al(kanal, 1800, e)
            hatalar[kanal] = f"{type(e).__name__}: {str(e)[:200]}"; log(f"{kanal} başarısız: {hatalar[kanal]}")
            continue
        ham = (img.width, img.height)
        img = kapla_ve_kirp(img, w, h)
        cikti = Path(cikti); cikti.parent.mkdir(parents=True, exist_ok=True)
        img.save(cikti, quality=95) if cikti.suffix.lower() in (".jpg", ".jpeg") else img.save(cikti)
        meta = {"istem": istem, "negatif": negatif, "kanal": kanal, "seed": seed,
                "uretim_boyutu": ham, "teslim_boyutu": [w, h], "sure_sn": round(time.time() - t0, 1),
                "yapay_zeka_uretimi": True, "filigran": kanal in FILIGRANLI, "denenen_kanallar": hatalar}
        if kanal in FILIGRANLI: log("UYARI: bu görselde sağ altta pollinations.ai filigranı var; yayın için başka kanalla yeniden üretmeyi düşünün.")
        cikti.with_suffix(cikti.suffix + ".json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
        log(f"OK -> {cikti} (kanal: {kanal}, {meta['sure_sn']} sn)")
        return meta
    raise SystemExit("Hiçbir ücretsiz kanal görsel üretemedi:\n" +
                     "\n".join(f"  - {k}: {v}" for k, v in hatalar.items()))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("istem", nargs="?")
    p.add_argument("-f", "--format", default="instagram-kare", help="|".join(FORMATLAR) + " veya GxY (örn. 1200x800)")
    p.add_argument("-o", "--cikti", default="cikti.png")
    p.add_argument("-n", "--adet", type=int, default=1, help="kaç varyasyon üretilecek")
    p.add_argument("--seed", type=int)
    p.add_argument("--negatif", default="text, watermark, logo, blurry, deformed hands")
    p.add_argument("--saglayici", choices=list(KANALLAR), help="yalnızca bu kanalı kullan")
    p.add_argument("--durum", action="store_true"); p.add_argument("--sifirla", action="store_true")
    a = p.parse_args()

    if a.sifirla: durum_yaz({}); print("Beklemeler temizlendi."); return
    if a.durum:
        d = durum_oku()
        for k in os.environ.get("GORSEL_SIRA", ",".join(VARSAYILAN_SIRA)).split(","):
            b = d.get(k)
            kalan = int((b["bekle_bitis"] - time.time()) / 60) if b else -1
            print(f"{k:13s} " + (f"BEKLEMEDE ({kalan} dk kaldı) – {b['neden']}" if kalan >= 0 else "hazır"))
        return
    if not a.istem: p.error("istem gerekli")

    if a.format in FORMATLAR: w, h = FORMATLAR[a.format]
    else: w, h = map(int, a.format.lower().split("x"))
    sira = [s.strip() for s in os.environ.get("GORSEL_SIRA", "").split(",") if s.strip()] or None

    cikti = Path(a.cikti)
    for i in range(a.adet):
        yol = cikti if a.adet == 1 else cikti.with_name(f"{cikti.stem}_{i+1}{cikti.suffix}")
        seed = (a.seed + i) if a.seed is not None else None
        meta = uret(a.istem, w, h, yol, seed, a.negatif, sira, a.saglayici)
        print(json.dumps({"dosya": str(yol), "kanal": meta["kanal"], "seed": meta["seed"], "filigran": meta["filigran"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
