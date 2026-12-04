# Sinematografi — kadraj, açı, lens, hareket, kompozisyon

**ÖNERİ / BELGE**. Ajan bu boyutları birbirine karıştırmamalı: shot size = görüntüde öznenin büyüklüğü; angle = bakış yönü/yükseklik; movement = kamera konumu/yönünün değişmesi; lens = görüş alanı/optik. Bir çekim bunların birleşimidir. Duygusal etkiler olasıdır, bağlama göre değişir.

## Çekim ölçekleri

| Ölçek | İşlev | Risk |
|---|---|---|
| EWS / Extreme wide | Dünya, uzaklık, yalnızlık, ölçek | Özne okunmayabilir |
| WS / Wide, full shot | Coğrafya, beden, aksiyon | İnce mimik kaybolur |
| MLS / Medium long, cowboy | Beden hareketi ve ilişki | El/prop kadrajı kontrol |
| MS / Medium | Diyalog, anlatıcı, jest | Fon dikkat dağıtmasın |
| MCU / Medium close | Duygu + bedenin bir kısmı | Baş boşluğu |
| CU / Close-up | Tepki, yüz, ürün detay | Kimlik, göz, doku drift |
| ECU / Extreme close | Göz, parmak, mekanizma, simgesel detay | Bağlam/ölçek kaybı |
| Insert / cutaway | Nesne, ipucu, ortam, zaman atlama | Kurgu bağlantısı |
| Two shot / group | Karakter ilişkisi | Bakış ve örtüşme |
| OTS / over shoulder | Diyalog ve mekânsal bağ | Eksen ve omuz tutarlılığı |
| POV | Karakterin gördüğü | Bakış yönü/sahipliği açık olmalı |
| Reaction | Olayın duygusal sonucu | Ana eylemle doğru zaman |

Establishing shot bir işlevdir, mutlaka wide olmak zorunda değil.

## Açı

Göz hizası: doğal ilişki; high angle: çevre/konum veya kırılganlık; low angle: ölçek/otorite veya tehdit; overhead/bird's-eye: düzen, harita, koreografi; worm's-eye: abartılı ölçek; Dutch tilt: dengesizlik, ancak tutarlı ufuk istenen işlerde kaçın. Frontal, profile, 3/4, rear; bakış yönünü ve kamera yüksekliğini metre/bağıl konumla gerekiyorsa tanımla.

## Hareket

| Hareket | Kullanım | Dikkat |
|---|---|---|
| Static | Odak, açıklama, gerilim, görsel sabitleme | Eylem kadraj içinde olsun |
| Pan / tilt | Yerinde yatay/dikey dönüş, takip/reveal | Başlangıç ve bitiş açısı |
| Dolly in/out | Fiziksel yaklaşma/uzaklaşma; yakınlık/bağlam | Parallax, hız, yol |
| Truck / pedestal | Yanal/dikey öteleme | Çarpışma ve paralaks |
| Tracking / follow | Özneyi izleme | Hız ve ekran yönü |
| Orbit / arc | Çevresinde dönüş, ürün/mekân | Geometri ve referansın çok açılılığı |
| Crane/jib | Yükseklik ve keşif | Yol/ölçek |
| Handheld | Öznel enerji/belgesel hissi | Kontrollü sarsıntı, izlenebilirlik |
| Zoom | Optik/dijital görüş alanı değişimi; dolly değildir | Perspektif konumla değişir; kalite kaybı |
| Rack focus | Odak düzlemi bir özneden diğerine | Kamera hareketi değildir; hedefleri tanımla |

Bir klipte gereksiz hareket birleşimlerinden kaçın. Başlangıç kadrajı → hedef → yol → hız/easing → bitiş kadrajı, odak ve ufuk. Gerekli ise camera-motion modülünün gerçek desteklenen presetlerini ve Blender preverisini kullan. Basit grafik/ürün animasyonunda sabit kamera yeterliyse hareket ekleme.

## Lens ve kompozisyon

Full-frame eşdeğeri örnekler: 16–24 mm geniş, 28–35 mm bağlamlı, yaklaşık 50 mm orta, 85–135 mm portre/tele. Sensör ve mesafe değişince sonuç değişir; perspektif esasen kamera konumuna bağlıdır. AI modelinde sayısal lens kilidi garanti değildir. Blender'da gerçek sensör/FOV, odak mesafesi ve DOF ayarı kontrol edilir. Yakın geniş lens yüz/geometriyi abartabilir; tele için gerekli çekim mesafesini planla.

Üçler kuralı, simetri, leading lines, negatif alan, ön/orta/arka plan, headroom, look room, siluet, görsel ağırlık. 9:16 için başlık/altyazı/arayüz güvenli alanını gerçek platformda kontrol et. 180° ekseni, ekran yönü, eyeline match ve match-on-action ile mekânsal süreklilik; ekseni bilinçli kırarsan seyirciyi yeniden yönlendir (nötr shot veya görünen kamera geçişi). Kesimde gereksiz jump cut olmasın. Kadrajın anlatı işlevi yoksa süs için hareket etme.

## Shot karar örneği (öneri)

Bir karakter kapının arkasındaki sesi duyuyor: WS ile oda/kapıyı kur, MS tepki, CU bakış, POV kapı, gerekiyorsa kısa hold. Amaç merak ise sessiz statik kadraj; panik ise takip. Kritik el/nesne hareketini insert ile ayır. Her shot'ın başlangıç ve bitiş durumu, bakış ve hareket yönü bir sonrakiyle eşleşsin.

Kaynaklar, 2026-12-04: [Adobe shots and angles](https://www.adobe.com/uk/creativecloud/video/production/cinematography/camera-shots-and-angles.html), [Columbia Film Language Glossary: 180-degree rule](https://filmglossary.ccnmtl.columbia.edu/term/180-degree-rule/), [Blender kamera belgeleri](https://docs.blender.org/manual/en/latest/render/cameras.html), [StudioBinder sinematografi](https://www.studiobinder.com/blog/cinematography-techniques-no-film-school/). Örnekler özgün; gerçek ortamda test edilmedi.
