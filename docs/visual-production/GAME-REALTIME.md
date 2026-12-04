# Oyun ve gerçek zamanlı 3D üretim

**BELGE/ÖNERİ**; [Godot ilk 3D oyun](https://docs.godotengine.org/en/stable/getting_started/first_3d_game/index.html), [Unity 2D workflow](https://docs.unity.com/en-us/engine/6000.0/manual/unity2d/2d-game-development/2d-game-creation-wokflow), [Unreal pipeline](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-your-production-pipeline-in-unreal-engine), [MIT Press game production](https://mitpress.ublish.com/book/a-playful-production-process-for-game-designers-and-everyone). Bu depo oyun motoru değil; disiplinler arası karar/asset handoff rehberi.

## Film ile fark

Filmde izleyici lineer çekim sırasını izler; oyunda oyuncu seçim yapar, durum değişir ve hedef cihaz kareleri gerçek zamanda hesaplar. Görsel demo oynanabilir build değildir. Blender asset üretir; Godot/Unity/Unreal veya uygun web motoru gameplay'i çalıştırır.

## İş akışı

1. Player experience, genre, perspective (first/third person, top-down, side-scroll, isometric), core loop (eylem→geri bildirim→ödül/sonuç), input, hedef platform, erişilebilirlik, bütçe. Kısa GDD (game design document).
2. Paper/greybox prototype: geçici geometri, input, player controller, collision, camera, temel mekanik, win/lose/restart. Önce oyunun işlevi ve eğlence/öğrenme hedefi test edilir.
3. Art direction ve tech art: style guide, palette, modular kit, asset list, ölçü, hedef motor/import, malzeme, rig, poly/texture/VRAM bütçesi. Bütçeleri hedef cihazda ölç; evrensel triangle sayısı uydurma.
4. Vertical slice: temsilî kısa bölüm; oynanış, sanat, UI, ses, performans ve build birlikte. Prototip işlevi gösterir, slice hedef kaliteyi ve üretilebilirliği sınar.
5. Asset pipeline: Blender high/low-poly, topology, UV, bake, PBR, rig/animation clips, export glTF/FBX gerektiğinde; 2D sprite, atlas, tilemap. Hedef motor import, prefab/scene, LOD, collision mesh, material instance, animation state machine. Export ve import doğrulaması.
6. Level design: blockout, navigasyon, görüş çizgileri, ritim/engeller, spawn/checkpoint; set dressing, light, sound, VFX. Navmesh/AI davranış gerekiyorsa ayrı test. UI/HUD, feedback, input remap, menü ve erişilebilirlik.
7. Playtest → gözlem/bug → öncelik → değişiklik → tekrar test. FPS kadar frame time (60 FPS hedefi yaklaşık 16.7 ms/frame), CPU/GPU bottleneck, memory, draw calls, shader complexity, streaming, load time, hitches. Culling/LOD/instancing/batching gerekiyorsa ölçerek uygula; hedef motor/sürüm özelliklerini doğrula.
8. Build/package, temiz ortamda hedef platform testi, save/load, hata/çökme, input, ekran boyutu, lisans, release notes; kullanıcı izni olmadan yayın yok. Multiplayer ise latency, server authority, sync ve güvenlik ayrıca tasarlanır.

## Kabul örneği

Oynanabilir 3D oda: oyuncu hareket eder, kapıyla etkileşir, obje alır ve çıkışa ulaşır; tekrar başlatılır, kamera duvar içine girmez; collision ve scale doğru; hedef cihazda frame-time ölçülür. Görsel kalite sadece screenshot ile onaylanmaz. [Godot 3D import](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/index.html), [Unreal LOD](https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-levels-of-detail-in-blueprints-and-python-in-unreal-engine), [Unreal profiling](https://dev.epicgames.com/documentation/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine). Oyun kodu veya cihaz performansı bu kütüphanede çalıştırılmadı.
