# Blender ve 3D üretim hattı

**BELGE/ÖNERİ**. [Blender Studio pipeline](https://studio.blender.org/tools/pipeline-overview/introduction), [modelleme](https://studio.blender.org/tools/artist-guide/asset-creation/modeling), [animasyon](https://studio.blender.org/tools/artist-guide/shot-production/animation), [ışık](https://studio.blender.org/tools/pipeline-overview/shot-production/lighting), [Blender kılavuzu 5.0](https://docs.blender.org/manual/en/5.0/). 5.0 burada sürümlü örnektir, en yeni veya kurulu sürüm iddiası değil.

## Önce hangi 3D çıktı?

Film/still için render kalite ve kamera; oyun için realtime performans/rig/export; ürün/mimari için ölçü ve malzeme; 3D baskı için kapalı manifold geometri, duvar kalınlığı ve gerçek birimler (baskı gereksinimleri ayrıca doğrulanır). Blender bir DCC (digital content creation) aracıdır; tek başına oynanabilir oyun teslimi değildir.

## Üretim sırası (iteratif)

| Aşama | Terim ve yöntem | Çıkış kontrolü |
|---|---|---|
| Reference / blockout | Ölçü, silhouette, primitive, greybox; origin/pivot, unit scale, koordinat | Ana oranlar, kamera ve kullanım |
| Modeling | Vertex/edge/face, mesh, extrude, bevel, loop, boolean, subdivision, modifier; hard-surface/organic | Normals, yüzey, istenmeyen kesişim; uygun topology |
| Sculpt | High-poly form ve organik detay | Büyük form/anatomi önce |
| Retopology | Üretim/oyun/animasyon için uygun mesh akışı | Deformasyon edge loop, poly budget |
| UV unwrap | Seam, island, packing, texel density, UDIM gerektiğinde | Stretch, overlap (kasıtlı hariç), doku çözünürlüğü |
| Bake | High→low normal/AO gibi haritalar | Cage, normal yönü, seams ve artefact |
| Material/shading | PBR: base color, roughness, metallic, normal, emission, alpha; shader node, procedural, texture paint | Renk alanları (renk vs data), ölçek, gerçekçi/yönlendirilmiş tepki |
| Rigging | Armature/bone, skin weight, FK/IK, constraints, shape keys | Pozlarda eklem, mesh ve ağırlık; kontrol arayüzü |
| Animation | Keyframes, F-curves, interpolation/easing, action, NLA; blocking → spline → polish | Timing, temas, ağırlık, loop, clip ve frame range |
| Layout / camera | Scene/collection, shot, lens, DOF, camera path, staging | Kadraj, eksen, mesafe, kompozisyon |
| FX/simulation | Cloth, rigid body, particles, fluid, cache, collision | Skalayı, cache versiyonunu, tekrar oynatmayı doğrula |
| Procedural | Geometry Nodes, instancing, attribute, seed | Parametre aralığı, kaynak bağımlılığı, performans |
| Lighting / render | HDRI/area lights, key/fill/rim; Eevee/Cycles seçimi; samples, denoise, motion blur, passes | Stil frame, flicker, render süresi/bellek, alpha |
| Composite / delivery | Render layers, AOV, EXR/PNG sequence, grade, encode; .blend + bağımlılıklar | Frame eksik değil, yollar taşınabilir, fps/renk/format doğru |

Sculpt/rig/UV/FX her işte zorunlu değildir. Basit ürün primitive/modifier ile yeterli olabilir. Filmde yüksek detay, oyunda profil hedefi karar verir. Render motorunu/renk yönetimini erken seç; shader farklı motorlarda birebir çalışmayabilir.

## Ajan uygulaması

Mevcut [Blender runbook](../../integrations/blender-higgsfield/AGENT-RUNBOOK.md) ve doctor; kurulu Blender sürümü/API/MCP canlı bağlantıyı ayrı kontrol et. Python için [bpy quickstart](https://docs.blender.org/api/current/info_quickstart.html) sürümü kurulu sürümle eşleştir. Kaynağı kopyala, yeni .blend/collection oluştur, birim/transform/pivot adlarını kaydet. Güvenilmeyen script veya .blend autoexec çalıştırma. Önce clay render/playblast, sonra onaylı shader/rig, küçük render; gerçek dosya ve kare kontrolü. Final için resim dizisi (kesilen render kurtarılabilir), gerekiyorsa EXR/PNG ve FFmpeg encode. Kaynak dosyaları koru.

Export: .blend editlenebilir kaynak; glTF/GLB runtime asset; FBX hedef araç desteği; USD sahne kompozisyonu; Alembic geometri animasyon cache; OBJ basit mesh. Bir formatın her shader, rig veya simülasyonu taşıdığı varsayılmaz. Hedef uygulamada yeniden aç, scale/axis/material/animation test et. [OpenUSD](https://openusd.org/release/intro.html), [glTF](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html).
