# Kurallar

Her madde bir test. Görsel testi geçmiyorsa değişir. Ama bunlar yasak listesi değil, kontrol listesi:
kapağın işi dikkat çekmek. Bir fikir bir kuralı zorluyorsa riski bilerek seçin.

## A. YouTube kapağı

1. **Anlam.** Başlığı görmeden yalnız kapak yazısını okuyan, videonun konusunu söyleyebiliyor mu?
   "Bu bir site.", "Artık var." gibi bilmece yazılar elenir. Yazı videonun ANA konusunu söyler.
2. **Vaat.** Kapaktaki iddia videoda gerçekten var mı? Hafif abartı olur, yalan olmaz.
3. **Kısa yazı.** 2-4 kelime, en çok iki satır. Kalın, sıkı, geometrik bir font. Tek parça (sayı ya da
   ana kelime) vurgu renginde, gerisi beyaz. Kontur, degrade, ikinci efekt yok.
4. **Sade zemin.** Koyu, düz, nötr. Arka planda oda, raf, lamba, bokeh, neon yok. Renk zemine dökülmez;
   renk yalnız yazıdaki vurguda ve gerçek malzemede.
5. **Tek konu görseli.** Sahnede en çok 3 nesne. Kanıt varsa gerçek ekran ya da gerçek ürün. Model
   gerçek ekranı yeniden çizmesin: gerçek görüntü sonradan üstüne basılır.
6. **Gerçek yüz, birebir.** Kendi fotoğrafınızı verin ve istemde yüzün değişmemesini açıkça yazın:
   güzelleştirme, inceltme, yaşlandırma, rötuş yok. Ben, kaş, sakal, saç çizgisi aynı kalır.
7. **Tek yüz.** Kapakta bir kişi. Konu görselinde de yüz varsa silüete çevrilir.
8. **Poz.** Yüz kameraya bakar, ifade konuya göre değişir (şaşkın, ciddi, şüpheli). Uzanan avuç ve
   havaya kalkan işaret parmağı yapay ya da tehditkar duruyor: eller görünmesin. Geniş sırıtma yok.
9. **Işık eşleme.** Kişi ve nesne tek ışık, tek renk tonunda. Yüz zemine yapıştırılmış gibi durmaz:
   soldan yumuşak ana ışık, saç ve omuzda ince kenar ışığı, hale yok, parlama yok. 50 mm f/2.2 görünümü.
10. **Efekt yok.** Parıltı, ışın, kıvılcım, nabız atan halka, kesik köşeli parlayan plaka, altın çerçeve yok.
11. **168x94'te okunur.** YouTube'da kapak telefonda bu kadar küçük. Her harf okunmalı (`kucuk_boy.py`).
12. **Harf kontrolü.** Türkçe harfleri tek tek kontrol edin: İ'nin noktası, Ş ve Ç'nin çengeli, Ğ'nin
    kepi, I'nın noktasızlığı. Model büyük İ'yi küçük i yazabiliyor. Bozuksa yeniden üretin.
13. **Sağ alt köşe boş.** Orada video süresi yazıyor.
14. **Çift.** Kapak ve başlık aynı vaadi destekler ama aynı cümleyi söylemez. Başlık ek bilgi verir.
15. **Deneme.** Tek kapakla gelmeyin: birkaç farklı fikir üretin, en iyi 2-3'ünü A/B testine koyun.
    Adaylar yalnız kelimede değil, vaatte ya da görselde farklı olsun.
16. **Tekrar yok.** Önceki videonun kapağı yeni videoda kullanılmaz, serinin bölümünde de. İzleyen
    "bunu izledim" sanar.

## B. Sosyal medya (Reels, Shorts, TikTok)

1. Dikey kapak çoğu zaman videonun ilk karesidir: ilk kare kendi başına bir kapak gibi kurulur.
2. Yazı üstte ve ortada, platformun düğmelerinin altında kalmaz (alt %20 ve sağ kenar riskli).
3. Yüz gerçek, ortam gerçek. Telefon kamerası hissi "stüdyo parlaklığından" daha inandırıcı.
4. Profil ızgarasında yan yana durduğunda kapaklar aynı yazı tipini ve aynı yerleşimi kullanır.

## C. İçerikte görsel (ürün, reklam, gönderi)

1. **Marka rengi ölçülür, göze bırakılmaz.** Hedef HEX'i istemde yazın, çıkan görselde `hex_olc.py`
   ile ölçün. Düz yüzeyde ΔE 2'nin altı iyi; ışık vuran kutuda bir taraf açık, bir taraf koyu çıkar,
   bu normal: ölçüyü düz etiket üzerinde yapın.
2. **Tek detay değiştirme.** "Yalnız ceketi beyaz yap" dediğinizde yüz, kutu, ışık, poz aynı kalmalı.
   `fark_olc.py` ile kontrol edin: değişmemesi gereken bölgede fark küçük olmalı.
3. **Ürün eli kapatmasın.** Kutuyu alttan tutturun, parmak yazının üstüne çıkmasın.
4. **Yazılı ürün videoda bozulabilir.** Fotoğrafta net olan harf videoda dağılabilir. En net kareyi
   bulup büyütün, kontrol edin.
5. **Türkçe konuşan video ayrı model ister.** Her video modeli Türkçeyi iyi konuşmuyor; konuşma varsa
   dudak ve telaffuzu dinleyerek kontrol edin, konuşma yoksa modelin kendi sesini kapatın.

## Yayın öncesi kontrol (hepsi evet olmalı)

- [ ] Yazı tek başına anlamlı ve doğru mu?
- [ ] Zemin sade, efekt yok, renk yalnız vurguda mı?
- [ ] Yüz benim yüzüm mü, ifade konuya uyuyor mu?
- [ ] 168x94'te her harf okunuyor mu?
- [ ] Türkçe harfler doğru mu?
- [ ] Başlık kapağı tekrar etmiyor, ek bilgi veriyor mu?
- [ ] Önceki videonun kapağıyla aynı değil mi?
