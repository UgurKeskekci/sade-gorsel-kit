---
name: ai-kokmasin
description: YouTube kapağı, dikey kapak, ürün ya da reklam görseli üretirken "AI kokmayan" kuralları uygular: gerçek yüz birebir, sade zemin, tek vurgu rengi, ışık eşleme, ölçülen marka rengi, tek detay değiştirme. Şu durumlarda kullan: "kapak yap", "thumbnail", "reels kapağı", "ürün görseli", "reklam görseli", "AI gibi durmasın".
---

# AI Kokmasın

Kurallar bu repodaki `KURALLAR.md`'de, istemler `istemler/` altında. Bu dosya yalnız iş akışı.
Kit klasörünü bulamazsan kullanıcıya yolunu sor.

## 1. Anla

- Video ya da ürün ne vaat ediyor? Kapak yazısı ANA konuyu söyler (KURALLAR A1-A2).
- Kullanıcının kendi fotoğrafı yoksa iste. Yüzü model uydurmaz.
- Gerçek kanıt (ekran, ürün, logo) varsa onu kullan, yeniden çizdirme.

## 2. Yaz

- 3-4 aday: kapak yazısı (2-4 kelime) + başlık + görsel fikri. Her birini KURALLAR A1, A2, A14'e
  karşı kontrol et; geçmeyeni gösterme. Adaylar vaatte ya da görselde farklı olsun (A15).

## 3. Üret

- İstemi `istemler/kapak.md` (dikey için `dikey-kapak.md`, ürün için `urun.md`, düzenleme için
  `tek-detay.md`) şablonundan kur. Sonuna `slop-listesi.md`'deki yasak satırını ekle.
- Görsel aracı bağlıysa (ör. Higgsfield MCP, model `nano_banana_3`) kendin üret; değilse istemi
  kullanıcıya ver.
- Kullanıcı birkaç seçenek isterse hepsini üretme, en iyi 2-3'ünü üret: kredi harcanıyor.

## 4. Kontrol (göstermeden önce)

- Görseli aç, Türkçe harfleri tek tek kontrol et (A12). Bozuksa yeniden üret.
- `python araclar/kucuk_boy.py` ile 168x94'te okunuyor mu bak (A11).
- Yüz referansla aynı mı, efekt sızmış mı (A6, A10)?
- Marka rengi varsa `hex_olc.py` ile ölç, ΔE'yi kullanıcıya yaz. Düzenleme yaptıysan `fark_olc.py`.
- Geçmeyeni kullanıcıya gösterme, düzelt.

## 5. Teslim

Tek tablo: kapak yazısı, başlık, hangi kurala dayandığı, ölçülen değerler, varsa zayıf yanı.
Ana öneriyi ve A/B'ye girecek 2-3 adayı söyle.
