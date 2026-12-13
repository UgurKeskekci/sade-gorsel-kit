"""Kapağı YouTube'un telefondaki boyutunda (168x94) gösterir: yazı okunuyor mu, konu seçiliyor mu?
    python kucuk_boy.py kapak.png [kapak2.png ...]
Her kapağın 168x94 hali 3 kat büyütülüp (piksel piksel, yumuşatmadan) yan yana kucuk_boy.png'ye yazılır."""
import sys
from PIL import Image

yollar = sys.argv[1:]
if not yollar:
    sys.exit(__doc__)
W, H, K = 168, 94, 3
tuval = Image.new("RGB", (len(yollar) * (W * K + 20) + 20, H * K + 40), "white")
for i, y in enumerate(yollar):
    k = Image.open(y).convert("RGB").resize((W, H), Image.LANCZOS).resize((W * K, H * K), Image.NEAREST)
    tuval.paste(k, (20 + i * (W * K + 20), 20))
tuval.save("kucuk_boy.png")
print("kucuk_boy.png")
