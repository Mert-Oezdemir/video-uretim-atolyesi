# Sinema, VFX, kurgu, ses ve motion design

**BELGE/ÖNERİ**. [Adobe filmmaking](https://www.adobe.com/creativecloud/video/discover/filmmaking.html), [Adobe kurgu](https://www.adobe.com/de/creativecloud/video/discover/film-editing.html), [Pixar in a Box](https://www.khanacademy.org/partner-content/pixar/before-the-story/storytelling), [Blender Studio](https://studio.blender.org/tools/pipeline-overview/introduction). Kamera/ışık/storyboard/asset-first için mevcut [sinematik kütüphane](../../integrations/blender-higgsfield/docs/production-knowledge/README.md).

## Geleneksel film üretim sırası

Development: logline (tek cümle), treatment, tema, çatışma, karakter hedefi/engel/değişim, senaryo, beat sheet. Kısa öğretici videoda soru → açıklama → örnek → sonuç; belgeselde doğrulanmış kaynak/araştırma, çekim izinleri. Dramaturji bir reçete değil; üç perde, epizodik veya doğrusal olmayan yapı amaca göre.

Preproduction: script breakdown (sahne, oyuncu/prop/mekân/FX), bütçe, plan, storyboard, shot list, animatic/previs, sanat yönetimi, cast/voice, location, teknik test, haklar. Production: take, slate, kamera/ışık/ses kayıtları, continuity, dailies, veri yedeği. Animasyonda ses kaydı, layout, blocking, animasyon, FX/lighting/render aşamalarının sırası proje bağımlılığına göre. Post: ingest/sync/proxy, selects, assembly, rough cut, fine cut, picture lock, VFX/conform, color, sound mix, caption, master/delivery/QC. Picture lock değişirse ilgili ses/VFX/altyazı tekrar zamanlanır.

## Kurgu ve ses

| Teknik | Anlatı görevi | Kontrol |
|---|---|---|
| Straight cut / continuity | Olayı anlaşılır sürdür | Eksen, eyeline, match-on-action |
| Match cut | Şekil/hareket/ses üzerinden ilişki | Anlam/ritim |
| Cross-cut / parallel editing | Farklı olaylar arasındaki ilişki | Zaman/mekân anlaşılır |
| Montage / ellipsis | Süre sıkıştırma, tematik ilişki | Seyirci kaybolmasın |
| Jump cut | Zaman atlama/enerji veya bilinçli kopuş | İstenmeyen sıçrama yok |
| J-cut / L-cut | Sonraki ses önce başlar / önceki ses sonraki görüntüye taşar | Ses geçişi ve diyalog anlamı |
| Dissolve/fade | Zaman, duygu, bölüm geçişi | Efekt anlatı yerine geçmesin |

Ses: production dialogue, ADR (yeniden kayıt), voiceover, Foley (eşzamanlı hareket sesi), ambience/room tone, designed SFX, score/music, stems. Diegetic ses öykü dünyasından, non-diegetic dışarıdan gelir. Diyalog anlaşılır; müzik/efekt sesini dengele, clipping, gürültü, faz, senkron ve geçişleri dinle. Loudness/true peak değerlerini yayıncı şartlarına göre ölç, tek evrensel LUFS hedefi uydurma. Kullanıcıdan dil, ses tonu, lisans ve yapay ses izni gerektiğinde sor.

## VFX ve compositing

VFX görüntüye entegre görsel dönüşüm, SFX fiziksel set efekti (ses bağlamında SFX ses efekti de olabilir). Plate kaynak çekim, clean plate temiz arka plan, camera/planar tracking hareket ölçümü, matchmove 3D kamera eşleme, roto/matte maske, keying fon ayırma, paint/cleanup istenmeyen detay, CG integration 3D katman; shadow/reflection/contact, grain/blur/DOF ve lens eşleme. Compositing alpha/mask ve katmanların birleştirilmesi, color grading yaratıcı görüntü dönüşümü. ACES/OpenColorIO gibi renk zincirleri proje ihtiyacına göre; input/view/output dönüşümü ve scene-linear/data pass ayrımı, çift dönüşümü önle. [ACES](https://docs.acescentral.com/background/overview).

Önce plate/kamera/ölçek/ışık referansı, sonra track/roto/CG, test comp, revizyon, render pass/sequence, final comp ve QC. Basit maske yeterliyse tam AI yeniden üretim gerekmez. Gerçek footage ile üretilmiş canlandırma ayrı etiketlenir.

## Motion / grafik

Mesaj → metin hiyerarşisi ve style frame → storyboard → animatic → layout/keyframe/easing → ses senkronu → render. Kinetic typography, lower third, infographic, logo reveal, explainer, HUD; okuma süresini ve mobil safe area'yı test et. Kullanılan marka ve veri doğruluğu kritik; metni AI görüntüsüne gömmek yerine gerçek metin/vektör katmanı. [Mevcut motion skill](../../integrations/motion-design/SKILL.md).

## Teslim

Süre, format/container, codec, fps, çözünürlük, renk alanı, audio track/sample rate, caption/SRT, master/preview, editlenebilir proje, kaynaklar, lisans. Platform gereksinimini güncel doğrula; export sonrası gerçek dosyayı oynat ve ffprobe ile teknik özelliklerini ayrı kontrol et. [J/L-cut](https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-j-cuts-and-l-cuts.html), [cut türleri](https://www.adobe.com/creativecloud/video/post-production/cuts-in-film).
