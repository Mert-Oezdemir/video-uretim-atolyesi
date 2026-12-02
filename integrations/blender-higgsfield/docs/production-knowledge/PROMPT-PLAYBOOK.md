# Yeniden kullanılabilir prompt ve referans kuralları

Aşağıdaki şablonlar bu repo için özgün olarak yazılmıştır; videonun orijinal prompt/skill dosyaları değildir. Araç parametreleri ve desteklenen negatif prompt biçimi modelden modele değişir.

## Ana ajan istemi (üretim çağrısı değil)

```text
Önce ilgili hata örüntülerini ve üretim protokolünü oku.
Brief: [amaç, süre, oran, hedef çözünürlük]
Kaynak: [shot ID, kaynak klip ve zaman aralığı]
Değiştir: [yalnız istenen öğeler]
Koru: [kimlik, geometri, kıyafet, kamera, ışık, çevre, mevcut hareket]
Referans rolleri: [kimlik / tasarım / doku / mekân / konum / hareket]
Kompozisyon: [ekran yönü, derinlik, ölçek, örtüşme, odak]
Eylem zamanlaması: [başlangıç, ana eylem, bitiş]
Fizik: [temas, ağırlık aktarımı, momentum, gecikmeli ikincil hareket]
Riskler: [hata ID ve önleyici kontrol]
Kabul: [ölçülebilir/izlenebilir kriterler]
Çıktı: risk analizi, eksik referanslar, en düşük maliyetli önizleme planı,
modelin doğrulanması gereken özellikleri, İngilizce video promptu ve Türkçe özeti.
Ücretli üretim veya medya yükleme yapma. Önce onay bekle.
```

## Modüler prompt bileşenleri

**Kimlik / ürün:** Preserve the approved subject identity and proportions throughout the shot. Use the identity reference only for identity, the material reference only for surface detail. Keep wardrobe, body movement and camera from the source unchanged unless explicitly requested.

**Konum / odak:** Place the subject at [marked location], at [relative scale], facing [screen direction]. Match the perspective, occlusion, depth of field, contact shadows and lighting of nearby objects. Do not reproduce annotation marks in the output.

**Hareket / anatomi:** Each planted foot supports weight before push-off. The torso responds to the transfer of weight, with plausible balance and delayed secondary movement of the head or tail. Preserve the approved anatomy and silhouette. No foot sliding or rigid torso. Adapt to the actual creature/object; not universal anatomy instructions.

**Kamera / kompozisyon:** Match the source camera path and framing. Maintain consistent horizon, lens perspective and focus. If a specific camera move is requested, specify starting position, direction, target and end framing; avoid contradictory simultaneous movements.

**Etkileşim:** At the specified contact beat, show only a proportionate local environmental response, then settle naturally. Preserve subject continuity before, during and after the event.

## Örnek — ürün reklamı, yerel veya bulut

```text
SHOT P01: 4-second target, single continuous shot.
A reference image defines the exact product shape and finish; the marked
frame defines its placement; the motion guide defines camera movement.
The product remains stationary on the tabletop. The camera makes a slow,
smooth lateral move. Preserve the product geometry, logo, material,
tabletop and lighting. Keep reflections consistent with the camera.
No logo warping, object morphing or camera jump. End in the planned
framing. Check first/middle/last frames and full playback.
```

Hedef süre model limiti değildir; araç gerçekten desteklemiyorsa başka süre planla veya yerel render kullan. Üretimden önce ürün yazısı/logosu kritikse gerçek asset veya kompozit katmanla korumayı değerlendir.
