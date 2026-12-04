# Güncel AI ve geleneksel yöntemleri birleştirme

2026-12-04 araştırma anlık görüntüsü. **BELGE/ÖNERİ**; sürüm/limit/fiyat ve donanım uyumu iş başında yeniden doğrulanmalı. [Runway I2V](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide), [T2V](https://help.runwayml.com/hc/en-us/articles/42460036199443-Text-to-Video-Prompting-Guide), [LTX I2V](https://docs.ltx.io/open-source-model/usage-guides/image-to-video/), [ComfyUI](https://github.com/Comfy-Org/ComfyUI). Kurulum veya ücretli üretim yapılmadı.

| Görev | Geleneksel / deterministik | AI destekli | Kontrol |
|---|---|---|---|
| Fikir ve konsept | Araştırma, thumbnail, eskiz | Metin/görsel varyantları, moodboard | İnsan seçimi, kaynak, özgünlük |
| Görsel düzenleme | Layer/mask/paintover | Inpainting (bölge), outpainting (tuval genişletme), I2I | Yalnız hedef alan değişsin |
| 3D | Modelleme, sculpt, retopo, UV/bake | Image/text-to-3D, doku önerisi (araç varsa) | Mesh, normal, UV, rig, ölçek; oyun/print-ready garantisi yok |
| Hareket | Keyframe, rig, motion capture, simülasyon | T2V, I2V, V2V, keyframe conditioning | Kimlik, geometri, zaman ve temas |
| Kontrol | Blender camera path, layout, animatic | Pose/depth/edge/mask/motion conditioning (destek varsa) | Girdi rolleri ve referans çelişkisi |
| Final | Tracking/roto/compositing, grade, mix | Desteklenen upscale, denoise, interpolation, lokal repair | Yapay detay, flicker, dudak/hareket hatası |

## Terminoloji ve ajan akışı

Checkpoint = model ağırlığı; seed = rastgele başlangıçla ilişkili ayar (tam tekrar garantisi değil); sampler/scheduler = üretim adım yöntemi; steps = adım sayısı; guidance/CFG = model bağımlı koşullandırma ayarı; denoise strength = girdiden uzaklaşma miktarı (araç bağımlı); latent = model iç gösterimi; VAE = uygun modelde encode/decode; LoRA = uyumlu model için düşük-rank adaptasyon; ControlNet = belirli desteklenen modellerde ek koşullandırma; mask, pose, depth, edge, reference adapter = mekânsal/kimlik/kılavuz kontrolü. Her model bunları sunmaz; parametreyi uydurma veya başka model ayarını aynen aktarma.

ComfyUI node graph'ında model/encoder/conditioning/sampler/decode/save gibi ilişkiler model ve şablona bağlıdır. Workflow JSON, sürümler, node bağımlılıkları, model adı/hash ve seed kaydı; eksik veya güvenilmeyen custom node'u otomatik kurma. LTX dokümanlarında görsel koşullandırmalı video ve sesli örnek iş akışı, Runway dokümanlarında görsel ve hareket promptu ayrımı var; bunlar bütün video modelleri için ortak özellik değildir. Higgsfield yöntemi için [Passport Crush](../../integrations/blender-higgsfield/docs/production-knowledge/CASE-PASSPORT-CRUSH.md) dış vaka olarak tutulur.

Önce hedefi ve kabul testini tanımla, mevcut yerel araçları/VRAM/lisansı kontrol et, en küçük deterministik veya izinli AI pilotu seç. Promptları model rehberine göre oluştur; referanslar görünüm/hareket/konum rolleriyle ayrılır. Adayları sürümlendir, tek ana değişkenle karşılaştır. Yüksek riskte AI yerine rig, gerçek çekim, kontrollü kompozit veya split shot seç. İki aynı hipotezli başarısız adaydan sonra dur/teşhis değiştir; bütçe sınırı daha düşükse ona uy. Bulut gönderim, kredi, kimlik veya ses klonlama ve yayın için ilgili izin; gizli anahtar veya özel medya repoya girmez.

## Provenance ve haklar

Kaynak URL, lisans, kişi izni, model/araç/sürüm, referans, prompt, işleme ve onay kaydı. [C2PA](https://spec.c2pa.org/) destekleyen üretim zincirinde Content Credentials değerlendir; provenance kaydı içeriğin gerçekliğini tek başına kanıtlamaz. AI etiketleme ve ticari lisans şartları platform, ülke ve modele göre değişir; gerekiyorsa güncel resmi kaynaktan doğrula. Kaynak/etiketi silme; özel veriyi açığa çıkarma. [SOURCES.md](SOURCES.md) ve mevcut [learning log](../../integrations/blender-higgsfield/docs/production-knowledge/LEARNING-LOG.md).
