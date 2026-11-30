---
name: camera-motion
description: Plan and render camera motion reference clips for video-uretim-atolyesi; local CamSketch or existing Blender, with human review before any cloud upload.
---

# Kamera hareketi

Claude Code veya Codex: önce AGENTS.md ve README.md oku. Kullanıcının Türkçe isteğini bir hareket adına, süreye, kadraja ve FOV'a dönüştür. Örneğin "yavaş yaklaş" → slow_dolly_in; "etrafında yüksel" → crane_arc; "geri çekilerek takip" → reverse_dolly. `camera.py list` ile isimleri kontrol et; varsayımı kullanıcıya bildir. Karmaşık özel objeler/sahne için Blender'ı tercih et.

1. `camera.py doctor` çalıştır. Eksikleri bildir, kurulum/ağ iznini ayrı ele al.
2. Yeni shot adı, iş klasörü, 1–15 saniye, 16:9 veya 9:16; kamera hareketi ve FOV planla.
3. Ağ izni varsa README örneğindeki render komutunu çalıştır; manifest, gerçek MP4 ve görsel inceleme ile doğrula.
4. Yerel referans ile nihai AI videosunu karıştırma. Modelin referans desteğini doğrula, kullanıcı onayı ve maliyet bilgisi olmadan yükleme/üretim yapma.
5. TEST-PLAN.md ile yalnız metin / referans / referans + detaylı prompt karşılaştırması yap; sonuçları iş klasöründe tut. Onaylı çıktı ana atölyeye girdi olabilir.

Bu skill proje içi ajan talimatıdır; global Claude/Codex skill kaydı otomatik kurulmaz.
