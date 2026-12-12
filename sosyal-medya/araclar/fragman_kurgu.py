#!/usr/bin/env python3
"""
Görsellerden dikey (1080x1920) fragman videosu kurar: yavaş yakınlaşma (Ken Burns),
yumuşak geçişler, Türkçe üst etiket + ana yazı, sentezlenmiş ortam sesi (telifsiz).

Kullanım: python3 fragman_kurgu.py sahneler.json cikti.mp4
sahneler.json: [{"gorsel": "a.png" | null, "sure": 4, "etiket": "2026", "yazi": "..."}, ...]
  gorsel null ise siyah zeminli başlık kartı olur (etiket = büyük başlık, yazi = alt yazı).
"""
import json, subprocess, sys, tempfile
from pathlib import Path

W, H, FPS, GECIS = 1080, 1920, 30, 0.6
KARARTMA = str(Path(__file__).with_name("karartma.png"))
KARARTMA_I = None  # main() içinde atanır
FONT = subprocess.run(["fc-match", "-f", "%{file}", "Inter:bold"], capture_output=True, text=True).stdout
FONT_INCE = subprocess.run(["fc-match", "-f", "%{file}", "Inter"], capture_output=True, text=True).stdout


def yazi_dosyasi(metin, klasor, ad):
    p = Path(klasor) / f"{ad}.txt"
    p.write_text(metin, encoding="utf-8")
    return str(p).replace(":", r"\:")


def sahne_filtresi(i, s, klasor):
    kare = int(s["sure"] * FPS)
    f = []
    if s.get("gorsel"):
        yon = "in" if i % 2 == 0 else "out"
        z = f"1+0.10*on/{kare}" if yon == "in" else f"1.10-0.10*on/{kare}"
        f.append(f"[{i}:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
                 f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={kare}:s={W}x{H}:fps={FPS},"
                 # sinematik renk + alt kısımda okunurluk için karartma
                 f"eq=contrast=1.05:saturation=0.92,vignette=PI/5[g{i}];"
                 f"[g{i}][k{i}]overlay=0:0:shortest=1")
        if s.get("etiket"):
            f.append(f"drawtext=fontfile={FONT}:textfile={yazi_dosyasi(s['etiket'], klasor, f'e{i}')}:"
                     f"fontsize=52:fontcolor=0xF4EB3F:x=(w-text_w)/2:y=1170:"
                     f"alpha='min(1,max(0,(t-0.3)/0.4))'")
        if s.get("yazi"):
            f.append(f"drawtext=fontfile={FONT}:textfile={yazi_dosyasi(s['yazi'], klasor, f'y{i}')}:"
                     f"fontsize=70:fontcolor=white:line_spacing=16:x=(w-text_w)/2:y=1250:"
                     f"borderw=3:bordercolor=black@0.6:alpha='min(1,max(0,(t-0.5)/0.5))'")
    else:  # başlık kartı
        f.append(f"color=c=0x0d0d12:s={W}x{H}:d={s['sure']}:r={FPS}")
        f.append(f"drawtext=fontfile={FONT}:textfile={yazi_dosyasi(s['etiket'], klasor, f'e{i}')}:"
                 f"fontsize=110:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2-60:"
                 f"alpha='min(1,max(0,(t-0.4)/0.8))'")
        if s.get("yazi"):
            f.append(f"drawtext=fontfile={FONT_INCE}:textfile={yazi_dosyasi(s['yazi'], klasor, f'y{i}')}:"
                     f"fontsize=48:fontcolor=0xF4EB3F:x=(w-text_w)/2:y=(h/2)+70:"
                     f"alpha='min(1,max(0,(t-1.2)/0.8))'")
    return ",".join(f) + f",format=yuv420p,setsar=1[v{i}]"


def main():
    sahneler = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    cikti = sys.argv[2]
    klasor = tempfile.mkdtemp()
    global KARARTMA_I
    KARARTMA_I = len(sahneler) + 1  # sahneler, ses, karartma sırasıyla
    girdiler, filtreler = [], []
    for i, s in enumerate(sahneler):
        if s.get("gorsel"):
            girdiler += ["-loop", "1", "-t", str(s["sure"]), "-i", s["gorsel"]]
        else:
            girdiler += ["-f", "lavfi", "-t", "0.1", "-i", "anullsrc"]  # yer tutucu (kullanılmaz)
        filtreler.append(sahne_filtresi(i, s, klasor))

    # xfade zinciri
    onceki, ofset = "v0", 0.0
    for i in range(1, len(sahneler)):
        ofset += sahneler[i - 1]["sure"] - GECIS
        gecis = "fadeblack" if sahneler[i].get("gorsel") is None or i in (2, 6) else "fade"
        filtreler.append(f"[{onceki}][v{i}]xfade=transition={gecis}:duration={GECIS}:offset={ofset:.2f}[x{i}]")
        onceki = f"x{i}"
    toplam = sum(s["sure"] for s in sahneler) - GECIS * (len(sahneler) - 1)

    # Telifsiz sentez ortam sesi: alçak drone + hafif nefes gibi gürültü, giriş/çıkış fade
    ses_i = len(sahneler)
    girdiler += ["-f", "lavfi", "-t", f"{toplam:.2f}", "-i",
                 f"sine=f=55:sample_rate=48000,volume=0.5[a1];"
                 f"sine=f=82.4:sample_rate=48000,volume=0.3[a2];"
                 f"sine=f=110:sample_rate=48000,volume=0.15,tremolo=f=0.25:d=0.6[a3];"
                 f"anoisesrc=color=pink:amplitude=0.05:sample_rate=48000,lowpass=f=900[a4];"
                 f"[a1][a2][a3][a4]amix=inputs=4:normalize=0"]
    girdiler += ["-loop", "1", "-i", KARARTMA]
    gorselli = [i for i, s in enumerate(sahneler) if s.get("gorsel")]
    filtreler.insert(0, f"[{KARARTMA_I}:v]format=rgba,split={len(gorselli)}" + "".join(f"[k{i}]" for i in gorselli))
    filtreler.append(f"[{ses_i}:a]aformat=channel_layouts=stereo,afade=t=in:d=2,"
                     f"afade=t=out:st={toplam-2.5:.2f}:d=2.5,loudnorm=I=-20:TP=-2[ses]")

    komut = ["ffmpeg", "-v", "error", "-y", *girdiler, "-filter_complex", ";".join(filtreler),
             "-map", f"[{onceki}]", "-map", "[ses]", "-t", f"{toplam:.2f}",
             "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
             "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", cikti]
    subprocess.run(komut, check=True)
    print(f"{cikti} ({toplam:.1f} sn)")


if __name__ == "__main__":
    main()
