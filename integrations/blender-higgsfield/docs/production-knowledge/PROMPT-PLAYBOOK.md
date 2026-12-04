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

## Anlatı ve oyunculuk bileşenleri (Animals uyarlaması)

Aşağıdaki özgün planlama şablonu videodaki özel Acting Skill'in kopyası değildir; model komutu değil, önce incelenecek taslaktır. [Kaynak vaka](CASE-ANIMALS.md).

```text
SHOT [ID] — A-roll / B-roll; narrative purpose [why this shot exists].
Character identity [approved reference]; wardrobe [approved full outfit];
location [reference or text]; props [role]; color palette [role only].
Spoken line [exact dialogue and language].
Objective [what the character wants from whom].
Subtext [what the character conceals or doubts].
Observable behavior [gaze target, hesitation, pace, restrained gesture].
Reaction [other character's visible response]; no unnecessary extra actions.
Camera [position, viewing direction, framing, motion]; show both reactions
if required. Physical result [who can pass / what is blocked].
Preserve [identity, framing, wardrobe, lighting, approved motion].
Change only [requested detail]. Wardrobe allowed only in [shot IDs].
Acceptance [dialogue, eye line, timing, anatomy, wardrobe, story outcome].
Edit anchor [A-roll cue / B-roll insert / return]; sound [dialogue/ambience/silence].
```

**Karakter sheet:** Neutral grey background, close-up face on the left, full body on the right, complete extremities and distinctive anatomy visible. Match approved proportions; do not merge wardrobe into the identity reference unless requested.

**Detay düzenleme:** Change only [specific sign/screen/object] in [selected area]. Preserve composition, subject identity, lighting, geometry and all other objects. Color-only reference: transfer the intended palette, not its camera angle or layout. Compare source/result; preservation is an acceptance test, not a model guarantee.

**Örnek alt metin:** A character says that everything is fine, but wants the interviewer to believe it more than they believe it themselves. They glance toward the interviewer to check the reaction, hesitate before the final phrase, and try to maintain a polite expression. Keep the line unchanged. Choose voice after reviewing performance.

**Önizleme:** Önce ücretsiz animatik veya still; bulut izni varsa modelin desteklediği en küçük test. Adayı seçmeden ses değiştirme veya final render yapma. Aynı take yükseltme desteğini doğrula; yoksa yeni aday olarak değerlendir.

## Üretim moduna göre prompt sadeleştirme (resmî rehberlerden)

**BELGE / ÖNERİ — yerel test NOT_VERIFIED.** Aşağıdaki kurallar Runway Gen-4.5 ve Google Gemini Omni/Veo rehberlerinden uyarlanmıştır (erişim: 2026-12-03); diğer motorlarda davranış ve parametre desteği ayrıca kontrol edilir. Yukarıdaki ayrıntılı shot planı ajan içindir; tamamını üretim modeline göndermek zorunlu değildir.

| Durum | Uygulanacak kural ve kontrol |
|---|---|
| Image-to-video | Net, kusursuz başlangıç karesi kullan; görüntüde zaten bulunan dekor/ışık/kimliği tekrar uzun uzun anlatma. Öznenin, kameranın ve çevrenin hareketinden gerekli olanları kısa tarif et. Görsel dönüşüm veya yeni öğe gerekiyorsa onu açıkça belirt. |
| Text-to-video | Görsel tarif ve hareketi birlikte yaz. Kısa klibi tek sahne/ana olay etrafında kur. |
| Hareket ters çıkıyor | Başlangıç görselindeki hareket bulanıklığı, toz ve dinamik poz gibi ipuçlarını incele; istenen sabitlikle çelişiyorsa önce görseli düzelt. |
| İstenmeyen kesme | Bir klibe fazla eylem yüklenmiş mi kontrol et; gerekirse eylemi böl veya onaylı süreyi değiştir. Tek kesintisiz çekim istediğini açıkça belirt. |
| Negatif talimat | Runway için istenen durumu olumlu cümleyle tarif et. Veo'nun desteklenen negatif alanında dışlanacak öğeleri yaz; emir cümleleri kullanma. Genel şablondaki yasaklar kabul kriteri olarak kalabilir. |
| Uzun sekans / devamlılık | Destekleniyorsa onaylı son kareyi sonraki klibin başlangıcı yap; kurguda ortak kareyi ayıkla ve birleşimde kimlik/ışık/hareket sıçramasını incele. Metinden üretimde sabit karakter/ses tanımını tekrar kullan; desteklenen seed kaydedilebilir, kimlik garantisi değildir. |

Özgün I2V örneği: `The camera stays fixed as the subject slowly turns toward the doorway. The curtain moves gently in the breeze.` Hedefe göre yalnız gerekli hareketi ekle. Her deneme için mevcut G1–G5 izin, maliyet ve kalite kuralları geçerlidir.

Kaynaklar: [Runway Image to Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide), [Runway Text to Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/42460036199443-Text-to-Video-Prompting-Guide), [Runway Introduction to Prompting](https://help.runwayml.com/hc/en-us/articles/47313698911891-Introduction-to-Prompting), [Google video best practices](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice), [Google video prompt guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide).

## Passport Crush — shot planı ve model promptu ayrımı

[Kaynak vaka](CASE-PASSPORT-CRUSH.md) 16:30–18:56. Aşağıdaki özgün şablon eğitimdeki özel prompt/skill'in kopyası değildir. Ajanın kapsamlı planı: scene context / narrative purpose / visual style / active references (role+ID+version) / action beats and timing / camera and lighting / performance and physical rules / continuity locks / constraints / audio / output / acceptance. Sonra modele uygun metni üret. Resimler görünüm, video hareket ve kamera, layout konum içindir; modelin desteklediği giriş biçimine uy. Aynı görüntü bilgisini çelişkili biçimde yeniden tarif etme. İlk %20 önceliği vaka deneyimi, tüm modeller için kural değil. Müzik yok/SFX tercihi bu filme özeldir. [Shot şablonu](../../../../skills/cinematic-video-production/shot-template.yaml).

Örnek: "A stylized character turns toward the window, holds their gaze for a beat, then relaxes their shoulders. Use the approved character reference for appearance and the blocking clip for timing and framing. Keep the camera steady and the accessory visible; warm side light. Ambient room sound only." Gerçek model desteğine göre referans/ses komutunu değiştir. Kabul: karakter, aksesuar, bakış, duraksama, kadraj ve ışık. Kritik tepki tutmuyorsa [performance gap](PERFORMANCE-GAP.md) yolunu kullan.
