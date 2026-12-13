# Ürün ve marka rengi

Önce düz bir etiket ürettirin, rengi orada ölçün. Sonra ürünü sahneye koyun ve referans olarak hep
aynı ürün görselini verin: model her seferinde etiketi baştan uydurmasın.

## 1. Düz etiket (renk ölçümü için)

```text
Flat, front-facing product label artwork, no perspective, no lighting, no texture.
Matte black background. Brand name "[MARKA]" in white [font, ör. Montserrat ExtraBold], centered.
Below it "[ALT YAZI]" in exactly #[HEX]. Under the text a solid horizontal stripe in exactly #[HEX].
Render EXACTLY these characters, check every Turkish letter.
```

Ölçüm: `python araclar/hex_olc.py --hedef [HEX] etiket.png x0 y0 x1 y1` (kutu şeridin üstünde).

## 2. Ürün sahnede

```text
Reference image 1 = the product. Keep its design and label EXACTLY: same font, same colors, same layout.
[Sahne: stüdyo / masa / şehir]. Product upright, label facing camera, fully readable.
Single soft key light, realistic reflections, a few fine condensation droplets, soft contact shadow.
NO glow, NO floating particles, NO lens flare.
```

Işık vuran kutuda renk bir tarafta açık, öbür tarafta koyu çıkar. Bu hata değil, fizik: marka rengini
düz etikette ölçün, sahnede ölçmeyin.
