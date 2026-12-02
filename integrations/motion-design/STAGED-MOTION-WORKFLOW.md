# Dört aşamalı motion graphics üretim rotası — Fable 5.2 vakası

Kaynak: [The ONLY Guide to Motion Graphics With Fable 5.2 + Higgsfield](https://www.youtube.com/watch?v=aI3GJhX8rQs), kullanıcı transkripti. [Blog](https://higgsfield.ai/de/@adilinthewildtempo/blogs/the-only-guide-to-motion-graphics-with-fable-5-2-higgsfield) topluluk listesinde görüldü; asıl yazının içeriği erişilemedi. Aşağıdaki şablonlar özgün uyarlamadır, orijinal promptlar değildir. Model adları ve maliyetler anlatıcının vaka beyanları; canlı erişim ve fiyat doğrulanmadı. Codex/Claude ve sağlayıcı seçimi görev anında yapılır.

## Ortak sözleşme

Mevcut SKILL.md, AGENT-RUNBOOK.md, ACCEPTANCE.md ve ana atölye onay kapıları aynen geçerlidir. Yeni ücretli bağımlılık yok. Görsel, video ve kod ayrı varlıklardır; kod ve sahne zaman çizelgesi kaynak dosyası olarak saklanır. Üretimden önce haklar ve gerçek araç erişimi kontrol edilir. Her aşama tek iş yapar, çıktı ve hash kaydı alır. Önce mevcut yerel motor (HyperFrames/SVG/Blender/Canvas, gerektiğinde ayrı Remotion veya Three.js); bulut yalnız gerekli çekim/ses için ve açık dosya/sağlayıcı/maliyet onayıyla. Kullanıcı onayı kayıtla ikame edilemez.

| Rota | Aşama sırası | Kaynak zamanı |
|---|---|---|
| 2D explainer | brief → karakter/varlık → statik tasarım → kod animasyonu → ses → inceleme | 00:35–02:55 |
| Talking head | brief → izinli ham çekim kilidi → temiz düşük çözünürlük açı denemesi → seçili yüksek çözünürlük açı → grafik → ses → inceleme | 03:11–06:14 |
| 3D ürün | brief → ürün tasarımı → düzenlenebilir geometri → hareket denemesi → görüntü kilidi → kareye senkron ses → inceleme | 06:33–08:55 |
| Lansman | brief → logo/renk/referans marka kiti → 5 tasarım karesi (genel modülün 9 kare kontrolü korunur) → onaylı görsel/klipler → animasyon → ses → inceleme | 09:50–11:33 |

Kare sayısı proje ihtiyacına göre artırılabilir. Video örneğindeki 480p/4K seçeneklerini hesap destekliyorsa kullan; aksi halde en düşük uygun çözünürlük ve onaylı final formatını seç. 4K otomatik zorunluluk değildir. Görüntü değişince ses/altyazı zaman çizelgesini yeniden doğrula.

## Özgün, iki aşamalı promptlar

**2D / A:** Verilen senaryo, hedef kitle ve marka stilinden özgün karakter/poz/renk kiti ile sahne tasarımları hazırla; karakterlerin vektör parça ayrımını, hareket limitlerini ve haklarını kaydet. Henüz video üretme. **B:** Sadece onaylı karakter ve sahneleri düzenlenebilir SVG/yerel animasyona dönüştür; eklem hareketleri, poz geçişleri, easing, yazı ve ses zamanlarını denetle. Görseli yeniden üretmeden metni değiştir.

**Talking head / A:** İzinli ham kayıt ve zaman kodunu kilitle. Yeni açılara ihtiyaç varsa görsel üzeri metin olmadan kısa, düşük çözünürlüklü alternatifler öner; kimlik, el hareketi, dudak ve konuşma tutarlılığını incele. Sentetik açı olduğuna dair gereken açıklamayı ekle; kimlik/ses kullanım izni olmadan üretme. **B:** Yalnız seçili açıların onaylı final çözünürlüğünü üret; kilitli videoya kelime/ifade vurguları, güvenli alan ve kontrollü maske ekle. Tam altyazıyla vurgu metnini ayır; maskenin kenarlarını manuel incele. Grafik revizyonunda açıyı yeniden üretme.

**3D / A:** Ürün geometrisini izinli model/ölçü veya açıkça temsili tasarımdan oluştur. Ayrılma, X-ray/kesit, parçaları etiketleme, kamera, materyal ve çakışma denetimi; fiziksel iç yapıyı doğrulanmamış gerçek gibi gösterme. **B:** Yerel hareket önizlemesinde hız eğrisini, kadrajı ve okunurluğu izle; onaylı kesimi kilitle. Kare numarasıyla ses işaretleri çıkar, yerel/licanslı sesle eşleştir; gerekiyorsa ayrıca onaylı sağlayıcı ses tasarımı kullan. Her sesi görüntüye karşı dinle.

**Launch / A:** Brief ve marka kiti ile statik başlık, ürün/UI, galeri, özellik/kanıt ve CTA karelerini tasarla; gerçek UI ve logo, tipografi ve renkler ayrı katmanda. **B:** Onaylı tasarım ve görsellerle kısa animasyon oluştur; kamera yakınlaşması, logo geçişi, metin ve müzik vuruşları kod zaman çizelgesine bağlı. Metin revizyonunda yalnız ilgili kodu değiştir, bulut klibini yeniden isteme.

## Offline paket ve test

```sh
python integrations/motion-design/staged_motion.py integrations/motion-design/examples/staged-talking-head.json
python -m unittest discover -s tests -p 'test_staged_motion.py' -v
```

Sentetik örnek 480p/2160p ve varsayımsal 18 kredi içerir; gerçek fiyat değildir. Paket dört rota, ardışık aşamalar, zaman çizelgesi, tahmini azami kredi (teklif × varyant × deneme), kare numaralı ses işaretleri ve yalnız grafik/ses revizyonunda resim üretimi teklifini engelleyen yapısal kuralları denetler. Dış hizmet çağırmaz. Gerçek iş klasörü içinde stage evidence kayıtlarına göre `--workspace jobs/<job>` ile dosya SHA-256 kontrolü yapılabilir. Hash eşleşmesi görsel kalite, hak, fiyat veya izin kanıtı değildir. locked_picture_sha256 alanı kilitli görüntüyü tanımlar; gerçek dosyayla karşılaştırmayı ayrıca yap. Farklı rotaya uygun aşama dizisini ROUTES sabitinden al. Mevcut motion_plan.py ve ana atölye final/doğrulama komutları ayrıca uygulanır.

## Son kabul ve açık işler

- Pilot render: gerçek cihazda bir 2D sahne, kısa konuşmacı pilotu, 3D hareket ve launch storyboard/animasyon; dosya, araç sürümü, ffprobe, görsel ve ses incelemesi kaydedilmeden PASS verme.
- Canlı MCP, model/preset ve fiyat: gerçek hesapta salt-okunur keşif, ardından ayrı yetkilendirilmiş küçük pilot. Orijinal blog promptları erişilince yalnız hakları uygun teknikler karşılaştırılmalı.
- Kredi ve süre beyanları: anlatıcı yaklaşık 2/2/4/3–4 saat; 40/35/97/50 dolar model maliyeti ve 26/930/63/650 kredi bildirmiştir. Toplam kredi kalemleri 1669, anlatıcının yaklaşık 1600 beyanı ile farklıdır. Bunlar ölçtüğümüz maliyet veya gelir garantisi değildir.
- Üretim dosyası, bulut hesabı, gerçek render ve kullanıcı onayı bu dokümanın varlığıyla tamamlanmış sayılmaz.
