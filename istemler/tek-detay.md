# Tek detay değiştirmek

Referans olarak değiştirmek istediğiniz görseli verin. İstemde neyin değişeceğini TEK cümleyle,
neyin aynı kalacağını tek tek yazın.

```text
Edit reference image 1. Change ONLY [değişecek şey, ör. the jacket color to white].
Keep EVERYTHING else identical: the same person and face, pose, hand position, the product and its label,
camera angle, framing, background, lighting and color grade. Do not add or remove anything.
```

Örnekler:

- Mekan: "Change ONLY the location to a bright modern cafe in daytime" (yüz ışığı da değişir, normal)
- Dil: "Change ONLY the label text: '[ESKİ]' becomes '[YENİ]', same font, same size, same color"
- İfade: "Change ONLY the facial expression to [ifade]"

Kontrol: `python araclar/fark_olc.py once.png sonra.png --kutu x0 y0 x1 y1` (kutu: yüz ya da ürün).
Değişmemesi gereken bölgede fark düşük kalmalı.
