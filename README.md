# Sade Görsel Kit

Yapay zeka ile görsel üretmek artık çok kolay ve çok ucuz. Sorun da burada başlıyor: kapaklar, menüler,
reklamlar, gönderiler birbirine benzemeye başladı. Parlayan neon, plastik yüz, her yere saçılmış ışık,
üst üste rozet. İnsanlar bunu artık ilk saniyede tanıyor ve geçiyor.

Bu kit, benim YouTube kapaklarımda ve içeriklerimde kullandığım kuralların temizlenmiş hali. Amaç
yapay zekayı saklamak değil, **sizin gibi görünen** bir görsel çıkarmak: gerçek yüzünüz, sade bir zemin,
tek bir vurgu ve ölçülerek doğrulanmış renk.

Kurulacak program yok. Kurallar düz Markdown, istemler kopyala yapıştır, araçlar tek dosyalık Python.
Claude Code kullanıyorsanız `skill/` klasörünü kopyalayın, kuralları her kapakta kendisi uygular.

```text
sade-gorsel-kit/
  KURALLAR.md            kapak, sosyal medya ve içerik görseli kuralları + yayın öncesi kontrol
  istemler/
    kapak.md             YouTube kapağı istemi: yüz birebir, sade zemin, ışık eşleme
    dikey-kapak.md       Reels / Shorts / TikTok kapağı ve ilk kare
    urun.md              ürün, etiket, marka rengi (HEX) tutturma
    tek-detay.md         görselde yalnız bir şeyi değiştirmek (ceket, mekan, dil)
    slop-listesi.md      görseli "AI yaptı" diye ele veren şeyler ve istemde yasaklanacaklar
  araclar/
    hex_olc.py           görseldeki rengi ölçer, hedef HEX'e uzaklığı (ΔE) verir
    kucuk_boy.py         kapağı YouTube'daki gerçek boyutta (168x94) gösterir
    fark_olc.py          "yalnız ceketi değiştir" dediniz, gerisi gerçekten aynı kaldı mı
  skill/sade-gorsel/
    SKILL.md             Claude Code için: kapak isteyince bu kuralları uygular
```

## Nasıl kullanılır

1. `KURALLAR.md`'yi bir kere okuyun. Uzun değil, her madde bir test.
2. Ne üreteceksiniz, `istemler/` altından ona uygun istemi açın. Köşeli parantezli yerleri doldurun.
3. Kendi fotoğrafınızı referans olarak verin. Yüzünüzü model çizmesin, sizden alsın.
4. Çıkan görseli göstermeden önce `araclar/` ile kontrol edin:

```bash
pip install pillow numpy
python araclar/kucuk_boy.py kapak.png                      # telefondaki boyutta nasıl görünüyor
python araclar/hex_olc.py --hedef 00F5D4 etiket.png 640 1050 2080 1095   # marka rengi tuttu mu
python araclar/fark_olc.py once.png sonra.png              # tek detay değişimi temiz mi
```

## Hangi modelle?

Kurallar modelden bağımsız. Ben Nano Banana 3 ile denedim, Türkçe harfte (İ, Ş, Ğ) ve tek detay
değiştirmede şu an en temiz sonucu o veriyor. GPT Image, Midjourney ya da başka bir modelde de aynı
istemler çalışır; harfleri her seferinde gözle kontrol edin.

## Claude Code ile

```bash
cp -r skill/sade-gorsel ~/.claude/skills/
```

Sonra "bu video için kapak yap" demeniz yeterli. Görsel üretme aracı bağlıysa (ör. Higgsfield MCP)
kendisi üretir, ölçer, beğenmediğini size göstermeden yeniden üretir.

## Kaynak

Işık eşleme bloğu Ozan Sihay'ın Thumbnail Prompt Studio'sundan uyarlandı. Gerisi benim kanalımda
denenip tutan ya da tutmayan kapakların notları.

Kapaklarım hakkında ne düşünüyorsunuz, videonun yorumlarına yazın: iyi gidiyor mu, değişmeli mi?

Lisans: MIT
