"""Görseldeki rengi ölçer ve hedef HEX'e uzaklığını verir (CIE ΔE2000).
    python hex_olc.py --hedef 00F5D4 gorsel.png x0 y0 x1 y1 [x0 y0 x1 y1 ...]
Kutu piksel olarak, görselin tam çözünürlüğünde. Kutudaki, hedefle aynı tonda (±20°) ve doygun pikselleri
alır; yazı ve şerit gibi renkli bölgeyi ölçer, siyah zemini ve parlamayı dışarıda bırakır.
Çıktı: her kutu için medyan HEX, en parlak %10'un HEX'i (ışık vuran yüz) ve ΔE.
Yorum: ΔE < 1 gözle ayırt edilmez, 1-2 dikkatli bakınca, 2-5 yan yana fark edilir, > 5 başka renk."""
import json, sys
import numpy as np
from PIL import Image

HEDEF = None


def lab(rgb):
    c = np.asarray(rgb, float) / 255
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def de2000(l1, l2):
    L1, a1, b1 = l1; L2, a2, b2 = l2
    C1, C2 = np.hypot(a1, b1), np.hypot(a2, b2); Cb = (C1 + C2) / 2
    G = 0.5 * (1 - np.sqrt(Cb ** 7 / (Cb ** 7 + 25 ** 7)))
    a1p, a2p = a1 * (1 + G), a2 * (1 + G)
    C1p, C2p = np.hypot(a1p, b1), np.hypot(a2p, b2)
    h1, h2 = np.degrees(np.arctan2(b1, a1p)) % 360, np.degrees(np.arctan2(b2, a2p)) % 360
    dL, dC = L2 - L1, C2p - C1p
    dh = h2 - h1; dh = dh - 360 if dh > 180 else dh + 360 if dh < -180 else dh
    dH = 2 * np.sqrt(C1p * C2p) * np.sin(np.radians(dh / 2))
    Lb, Cbp = (L1 + L2) / 2, (C1p + C2p) / 2
    hb = (h1 + h2) / 2 if abs(h1 - h2) <= 180 else (h1 + h2 + 360) / 2
    T = 1 - .17 * np.cos(np.radians(hb - 30)) + .24 * np.cos(np.radians(2 * hb)) + .32 * np.cos(np.radians(3 * hb + 6)) - .2 * np.cos(np.radians(4 * hb - 63))
    SL = 1 + .015 * (Lb - 50) ** 2 / np.sqrt(20 + (Lb - 50) ** 2); SC = 1 + .045 * Cbp; SH = 1 + .015 * Cbp * T
    RT = -2 * np.sqrt(Cbp ** 7 / (Cbp ** 7 + 25 ** 7)) * np.sin(np.radians(60 * np.exp(-((hb - 275) / 25) ** 2)))
    return float(np.sqrt((dL / SL) ** 2 + (dC / SC) ** 2 + (dH / SH) ** 2 + RT * (dC / SC) * (dH / SH)))


def hx(c):
    return "#%02X%02X%02X" % tuple(int(round(v)) for v in c)


arg = sys.argv[1:]
if len(arg) < 7 or arg[0] != "--hedef":
    sys.exit(__doc__)
h = arg[1].lstrip("#"); HEDEF = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)); arg = arg[2:]


def ton(c):
    c = np.asarray(c, float); mx, mn = c.max(-1), c.min(-1); d = np.maximum(mx - mn, 1e-6)
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    return h, (mx - mn) / np.maximum(mx, 1e-6), mx


img = np.asarray(Image.open(arg[0]).convert("RGB")).astype(float)
k = list(map(int, arg[1:]))
out = []
for i in range(0, len(k), 4):
    x0, y0, x1, y1 = k[i:i + 4]
    p = img[y0:y1, x0:x1].reshape(-1, 3)
    H, S, V = ton(p); th = ton(np.array(HEDEF, float))[0]
    m = (np.abs((H - th + 180) % 360 - 180) < 20) & (S > 0.45) & (V > 90)
    q = p[m]
    if len(q) < 50:
        out.append({"kutu": k[i:i + 4], "hata": "hedef renkte piksel yok"}); continue
    med = np.median(q, 0)
    parlak = q[np.argsort(q.sum(1))[-max(10, len(q) // 10):]].mean(0)
    hl = lab(HEDEF)
    out.append({"hedef": hx(HEDEF), "kutu": k[i:i + 4], "piksel": int(len(q)), "medyan": hx(med), "parlak_%10": hx(parlak),
                "dE2000_medyan": round(de2000(lab(med), hl), 2), "dE2000_parlak": round(de2000(lab(parlak), hl), 2)})
print(json.dumps(out, ensure_ascii=False, indent=1))
