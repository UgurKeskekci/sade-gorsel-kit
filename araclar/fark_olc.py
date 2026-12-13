"""İki görsel arasındaki farkı ölçer: "yalnız tek detayı değiştir" gerçekten öyle mi oldu?
    python fark_olc.py once.png sonra.png [--kutu x0 y0 x1 y1 ...]
Ortalama mutlak piksel farkı (0-255) verir: tüm kare ve her kutu için (kutu once.png'nin çözünürlüğünde).
Yorum: değişmemesi gereken bölgede (yüz, ürün) 0-6 aynı sayılır, 6-15 hafif kayma, 15+ yeniden çizilmiş."""
import sys
import numpy as np
from PIL import Image

a = sys.argv[1:]
if len(a) < 2:
    sys.exit(__doc__)
A = Image.open(a[0]).convert("RGB")
B = Image.open(a[1]).convert("RGB").resize(A.size, Image.LANCZOS)
A, B = np.asarray(A).astype(float), np.asarray(B).astype(float)
print(f"tum kare: {np.abs(A - B).mean():.2f}")
k = list(map(int, a[a.index("--kutu") + 1:])) if "--kutu" in a else []
for i in range(0, len(k), 4):
    x0, y0, x1, y1 = k[i:i + 4]
    print(f"kutu {x0} {y0} {x1} {y1}: {np.abs(A[y0:y1, x0:x1] - B[y0:y1, x0:x1]).mean():.2f}")
