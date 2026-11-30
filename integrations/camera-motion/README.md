# Kamera hareketi / Camera Motion (opsiyonel)

Video Üretim Atölyesi'nin mevcut Blender motoruna dokunmadan, CamSketch ile basit bir 3B kamera referansını MP4 olarak üretmek için ayrı adaptör. **Bu bir fotogerçekçi video üreticisi veya MAGI-2 garantisi değildir.** Kaynak CamSketch'in [MIT lisansı](https://github.com/johnhaofu/camsketch/blob/f0b9e6497e2046c4fa66199c37e190101bf45303/LICENSE); revizyon `f0b9e6497e2046c4fa66199c37e190101bf45303`. Harici kod/GLB depoya kopyalanmaz. [Kaynak ve sınırlar](SOURCES.md).

## Windows / macOS / Linux

Python 3.10+, Git, FFmpeg ve FFprobe gerekir. Depo kökünden:

```sh
python -m venv .venv-camera
```

Windows PowerShell: `.\.venv-camera\Scripts\Activate.ps1`. macOS/Linux: `source .venv-camera/bin/activate`.

```sh
python -m pip install -r integrations/camera-motion/requirements.txt
python -m playwright install chromium
python integrations/camera-motion/camera.py doctor
python integrations/camera-motion/camera.py list
```

Kurulum isteğe bağlıdır ve internet gerektirir. CamSketch'in kendisi ayrıca çalışma anında esm.sh üzerinden Three.js 0.180.0 yükler; bu nedenle **tam çevrimdışı değildir**. Kaynak kodu sabitlenmiştir, transitif pip bağımlılıkları ve tarayıcı dağıtımı kilitli değildir. Kurulumu ayrı sanal ortamda yap, güvenmediğin kodu çalıştırma. `doctor` tarayıcıyı veya bulut hesabını doğrulamaz.

## İlk referans

Yeni bir iş klasörü oluştur (veya mevcut izinli iş klasörünü kullan). Örneğin:

```sh
python -m atolye init jobs/camera-demo
python integrations/camera-motion/camera.py render --job jobs/camera-demo --name orbit01 --move crane_arc --duration 5 --aspect 9:16 --allow-network
```

Çıktı: `jobs/camera-demo/camera-motion/orbit01/reference.mp4` ve `manifest.json`. FFprobe ile H.264, süre, çözünürlük ve fps kontrol edilir. Mevcut shot üzerine yazılmaz. 16:9 = 1280×720, 9:16 = 720×1280; 24/30 fps. Varsayılan düşük maliyetli önizlemedir. 12 hareket için `list` kullan; CamSketch'in bu sürümünde özne sabit humanoid sahnesidir, keyfi ürün/model içe aktarma veya etkileşimli tarayıcı editörü sunulmaz. Özel 3B sahneler için [Blender entegrasyonu](../blender-higgsfield/README.md) kullan.

## MAGI-2 / Seedance

Önce referansı izle. Sağlayıcı ve seçilen model gerçekten hareket referansı alabiliyorsa, kullanıcının onayıyla başlangıç görselini ve MP4'ü ekle. Yükleme, hesap erişimi ve krediler bu adaptörde yoktur. A/B/C deneyi için [TEST-PLAN.md](TEST-PLAN.md). Bir model referansı desteklemiyorsa metin promptu veya Blender kullan. Bu repo sağlayıcı için otomatik API isteği yapmaz.

## Ajanlar ve test

[AGENTS.md](AGENTS.md) ve [SKILL.md](SKILL.md) ile başla. Kurulum olmadan:

```sh
python -m unittest discover -s integrations/camera-motion/tests -v
```

Bunlar offline adaptör testleridir; gerçek Chromium/WebGL/MP4 render'ı ve model çıktısı ayrıca doğrulanmalıdır. Ana atölyenin önizleme/onay/final akışı aynen devam eder.
