# Three.js tarayıcı render alternatifi

Tarih: 2026-11-28 · Durum: öneri/backlog; entegrasyon veya performans testi yapılmadı.

İlham: video edit motorlarında Three.js kullanmak, Blender ağır geldiğinde daha hafif bir yol araştırmak. Three.js her sahnede daha hızlı değildir; Blender fotogerçekçi, karmaşık model/ışık gerektiren işlerde seçenek olarak kalmalıdır.

## Mevcut mimariye uyum

Python/FFmpeg çekirdeğini, onaylı kesim planını ve ayrı kaynak/final dosyalarını koru. HyperFrames grafiklerini ve [Blender/Higgsfield entegrasyonunu](../integrations/blender-higgsfield/README.md) değiştirmeden opsiyonel tarayıcı sahnesi ekle. [Video Edit Workbench](https://github.com/Mert-Oezdemir/video-edit-workbench) zaten GSAP/Three.js sahne yaklaşımını belgeliyor: önce oradaki render'ı doğrula, ikinci motoru kopyalamak yerine üretilen MP4 veya kare dizisini dosya tabanlı aktar.

## Önerilen iş akışı

1. P0: aynı kısa sahne için HTML/Canvas, Three.js ve uygunsa Blender demo çıktısını al. Yerel ortam, sürüm, GPU/CPU, FPS, çözünürlük, render süresi, bellek ve çıktı kalitesini kaydet; sonuç gelene kadar hız iddiası yok.
2. P1: bir handoff manifesti tasarla (schemaVersion, renderer, fps, width, height, durationFrames, assetPaths, outputPath, alpha, sourceDigest, reviewStatus). Mevcut iş yapısının gerçek dosyalarıyla uyumunu incele; bu alanlar öneridir.
3. P1: onaylı yerel MP4 veya PNG dizisini ffprobe ve süreyle denetle; gerekiyorsa alfa kanalını koruyan formatı test et. Kompozisyon sırasında ses ve altyazıyı mevcut zaman tabanında tut. Kaynakları ve önceki finali değiştirme.
4. P2: açıklayıcı diyagram/3B şablonları için Flowboard Studio ve Prompt Motion Studio dosya çıktıları. Render seçim kuralı: 2B metin/kart için HyperFrames/Canvas, etkileşimli 3B için Three.js, fotogerçekçilik için Blender. Her biri isteğe bağlı; ücretli hizmetler kapalı.
5. P2: doctor kontrolüne yalnızca gerçekten gerekli tarayıcı/Node/WebGL kontrolleri eklenir; kurulum ve MCP bağlantısı ayrı doğrulanır.

## Kabul ölçütleri

- [ ] Mevcut demo ve kabul kontrolleri gerilemez.
- [ ] 3 saniyelik dış sahne bir onaylı kurguya eklenir; süre, boyut, FPS, ses/altyazı senkronu ölçülür.
- [ ] Dosya yoksa veya manifest uyuşmazsa anlaşılır hata; mevcut medya korunur.
- [ ] Donanım/performans karşılaştırması tekrar üretilebilir; bulut veya ücretli API zorunlu değil.
- [ ] Önizleme insan onayına sunulur, otomatik paylaşım yok.

İlk MVP: Workbench'ten doğrulanmış tek yerel render çıktısının güvenli aktarımı. Yeni bağımlılıklar ancak gerçek ihtiyaç ölçülürse.
