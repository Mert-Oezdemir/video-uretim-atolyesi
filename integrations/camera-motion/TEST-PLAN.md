# Karşılaştırma ve kabul

## Yerel
- OFFLINE: unittest testleri, doctor/list, ağ izni yokken render reddi, geçersiz argüman/var olan shot reddi. Ücretli servis ve CamSketch kurulumu gerekmez.
- RENDER: onaylı kurulum ve ağ izniyle 3–5 saniyelik tek shot. Gerçek MP4 oynatılmalı, ffprobe boyut/fps/süre/codec geçmeli; referansı insan incelemeli. İki kadrajı ayrı dene. Başarısızlıkta buluta geçme.

## Model karşılaştırması (varsayılan NOT_RUN)
Aynı başlangıç görseli, aynı model/sürüm, süre, çözünürlük, varsa seed; her koşul en az 3 örnek. A: ayrıntılı metin. B: referans + kısa eşdeğer metin (model gerektirirse). C: aynı referans + A metni. Görsel kullanım haklarını ve sağlayıcının gerçekten referans video almasını doğrula. Önce maliyet tavanı ve yükleme onayı. Hiçbir sonuç garanti değildir.

Her çıktı için 1–5: kamera yönü/yoluna sadakat, özne kimliği, hareket sürekliliği, görsel kusurların azlığı. Başarısız üretimleri de kaydet. Gerçek kredi, süre, model sürümü ve seed bilgisi varsa not et. A/C farkı tekrarlı denemede anlamlı değilse ek referansı zorunlu kılma. Kaynak medya ve özel değerlendirmeler Git'e eklenmez. Bu plan ölçülmüş sonuç değildir.
