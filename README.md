# Video Üretim Atölyesi

Windows ve Türkçe ekran anlatımları için yerel video üretim başlangıç kiti. Bir kaydı zaman kodlu transkripte, onaylı kesime, önizlemeye ve yüklemeye hazır bir dosya paketine dönüştürür. **Kaynak kayıt, aday plan ve final kurgu ayrı dosyalarda saklanır.**

Çekirdek Python ve FFmpeg ile çalışır. Cap veya Playwright giriş medyasını sağlar. Codex ya da Claude Code plan önerebilir. HyperFrames şablonları grafikleri üretir. Topview, Obsidian ve YouTube gibi servisler [isteğe bağlı entegrasyonlar](docs/entegrasyonlar.md) olarak belgelenir.

## İzlenebilir demo

[18 saniyelik MP4 demoyu izle veya indir](https://github.com/Mert-Oezdemir/video-uretim-atolyesi/releases/download/v0.1.0/video-uretim-atolyesi-demo.mp4) · [Türkçe SRT](https://github.com/Mert-Oezdemir/video-uretim-atolyesi/releases/download/v0.1.0/video-uretim-atolyesi-demo.srt)

![Demonun dört sahnesi](docs/media/demo-preview.png)

Örnek tarayıcı kaydından iki saniyelik duraklama çıkarılır. HyperFrames kartı ve Türkçe altyazı eklenerek 1280 × 720, 30 fps MP4 üretilir. Demo sessizdir. Karşılaştırma kartındaki değerler örnektir.


## Blender / MCP / Higgsfield ile koddan animasyon (opsiyonel)

[Blender + Codex + Higgsfield entegrasyonu](integrations/blender-higgsfield/README.md), video modelleri yerine 3D Python/Cycles veya HTML/Canvas ile animasyon üretebilmek için eklendi. Depoda Windows/macOS/Linux MCP kurulum betikleri, ücretsiz 30 saniyelik örnek Blender sahnesi, sıfır bağımlılıklı tarayıcı demosu ve Higgsfield hesap bağlantısı rehberi var.

**Ajanlar:** Önce [ajan çalışma kitabını](integrations/blender-higgsfield/AGENT-RUNBOOK.md), [video teknoloji envanterini](integrations/blender-higgsfield/docs/VIDEO-ENVANTER.md) ve [kabul ölçütlerini](integrations/blender-higgsfield/docs/ACCEPTANCE.md) okuyun. GitHub'daki dosyaların varlığı, Blender uygulamasının veya bir bulut hesabının bilgisayarda kurulduğu anlamına gelmez; gerçek ortamı `python integrations/blender-higgsfield/scripts/doctor.py --json` ile denetleyin. Bu kontrol de canlı MCP bağlantısını kanıtlamaz.


## Hafif kamera hareketi referansı (opsiyonel)

[Camera Motion / CamSketch](integrations/camera-motion/README.md) modülü, Blender gerektirmeden 12 hazır kamera hareketini yerel MP4 referansına dönüştürmek için ayrı, isteğe bağlı bir adaptördür. Three.js CDN erişimi gerektirir; kurulum ve gerçek render ayrı doğrulanır. MAGI-2/Seedance referans desteği ve kredi onayı olmadan buluta medya göndermez. Ana kurgu ve Blender akışı değişmedi.

## İlk deneme

Python 3.10 veya üzeri ve `PATH` üzerinde `ffmpeg` ile `ffprobe` gerekir. FFmpeg dağıtımında `libx264` veya `libopenh264` kodlayıcısı olmalı. Kurulumdan sonra yeni bir PowerShell aç. [Python](https://www.python.org/downloads/windows/) · [FFmpeg Windows indirme bağlantıları](https://ffmpeg.org/download.html#build-windows)

Depoyu Git ile indir ve demoyu çalıştır.

```powershell
git clone https://github.com/Mert-Oezdemir/video-uretim-atolyesi.git
cd video-uretim-atolyesi
python -m atolye doctor
python -m atolye demo jobs/demo
```

Demo yerel olarak sentetik görüntü, test tonu ve örnek altyazı üretir. FFmpeg ile kesim, grafik katmanı, önizleme ve ana MP4 oluşturur. Yayın dosyalarını `jobs/demo/outputs/publish/` altında bulabilirsin. Demo için gerçek kayıt, konuşma modeli, Node.js veya API anahtarı gerekmez. Tekrar çalıştırırken henüz oluşturulmamış bir klasör adı seç.

## Tek komutla üretim

Kesim planını inceledikten sonra `python -m atolye run jobs/ilk-video --plan cut/cuts.json --model small --burn-in` komutu kesimi uygular, yerel Whisper ile son altyazıyı üretir ve önizlemeyi hazırlar. Kaydın tamamını korumak için `--plan` yerine `--keep-all` kullan. Sessizlik kesmek için `--auto`, onaylanmış grafik planı için `--overlays graphics/overlays.json` ekle.

Önizlemeyi inceledikten sonra aynı komuta `--final` ekleyerek ana MP4 ve yayın paketini üret. Final, önizlemedeki kilitli kesim ve altyazıyı yeniden kullanır. Girdilerin, grafiklerin, ayarların ve önizleme dosyalarının SHA-256 özetleri karşılaştırılır. Bir değişiklik varsa yeni önizleme gerekir. Yeni teslim için `--package-name publish-v2` seç. `--language` hem transkripti hem paketlenen ana altyazının dil etiketini belirler. Ajan planı için önce ham transkripti üretip `plan --engine codex` veya `plan --engine claude` kullanabilirsin. Aday kesimi izleyip onayladıktan sonra `--plan plans/cut.candidate.json` ile uygula.

`doctor --full`, tam yerel üretim için Whisper kurulumunu ve H.264 kodlayıcısını kontrol eder. Aynı işte iki run işlemi eşzamanlı başlatılırsa ikincisi reddedilir. İşlem işletim sistemi tarafından sonlandırılmışsa, çalışan süreç kalmadığını doğruladıktan sonra iş klasöründeki `.workflow.lock` dosyasını kaldırarak devam edebilirsin. [Kabul ölçütleri](docs/kabul-olcutleri.md) son denetimin kapsamını tanımlar.

## Kendi videon

### 1. Kayıt ve ham transkript

Bir iş klasörü oluştur. Cap Studio'dan çıkardığın MP4'ü iş klasöründe `raw/input.mp4` olarak sakla. Kayıtta hem görüntü hem de ses izi olsun.

```powershell
python -m atolye init jobs/ilk-video
```

Sadece ses kaydettiysen `raw/voice.wav` dosyasını iş klasörüne koy. `python -m atolye prepare jobs/ilk-video --audio raw/voice.wav --aspect 9:16` komutu anlatım süresinde bir dikey görüntü tabanı oluşturur. Yatay taban için `--aspect 16:9` kullan. Playwright gibi sessiz bir ekran kaydını eklemek için `--video raw/browser/demo.webm` ver. Anlatım sıfırıncı saniyede başlar. Görüntü daha kısa kalırsa son karesi uzatılır. Ardından grafikleri ayrı katmanlar olarak ekleyebilirsin.

Whisper için ayrı bir Python ortamı kullanabilirsin. Gerçek transkript komutu bu ortamda çalıştırılmalı. İlk kullanımda model indirilir. Uyumlu PyTorch kurulumu için [Whisper belgelerine](https://github.com/openai/whisper#setup) bak. Python 3.10 ve üzerindeki güncel pip, sistem sertifika deposunu da kullanır.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install openai-whisper
.\.venv\Scripts\python.exe -m atolye transcribe jobs/ilk-video --input raw/input.mp4 --name raw --language tr --model base
```

`transcript/raw.json` ve `transcript/raw.srt` ham kaydın zamanını kullanır. Ajanla çalışacaksan `jobs/ilk-video/brief.md` içinde videonun hedefini ve korunması gereken aralıkları yaz.

### 2. Kesimi seç ve onayla

```powershell
python -m atolye plan jobs/ilk-video --stage cut
```

`plans/cut.prompt.md` dosyasını seçtiğin ajana ver. CLI üzerinden plan almak için ilgili CLI'yı kurup hesabında oturum aç. Sonra `--engine codex` veya `--engine claude` ekleyebilirsin. Bu seçenekte brief, transkript ve varsa kaynak listesi seçilen ajanla işlenir. Ajan çıktısı `plans/cut.candidate.json` olur ve senin incelemeni bekler. [Codex CLI](https://developers.openai.com/codex/cli) · [Claude Code kurulumu](https://code.claude.com/docs/en/setup)

Korunacak aralıkları `cut/cuts.json` dosyasına yaz. Aşağıdaki örnek kaynak videonun ilk üç saniyesini tutar. Aralıkları kaynak saniyesiyle, sıralı ve çakışmasız belirt.

```json
{"keep": [{"start": 0, "end": 3}]}
```

```powershell
python -m atolye cut jobs/ilk-video --input raw/input.mp4 --plan cut/cuts.json
.\.venv\Scripts\python.exe -m atolye transcribe jobs/ilk-video --input cut/locked.mp4 --name final --language tr --model base
```

Önceden kurgulanmış bir kayıtta `cut` komutunu `--plan` olmadan çalıştırarak kesimi koruyabilirsin. İsteğe bağlı `--auto`, [Auto-Editor](https://auto-editor.com/installing) ile sessizlikleri keser. `--plan` ve `--auto` birlikte verilirse önce plan uygulanır. Özellikle ekran demosunda işlemlerin sessiz ama gerekli bölümlerini önizlemede kontrol et.

### 3. Grafik, önizleme ve final

`python -m atolye plan jobs/ilk-video --stage storyboard`, onaylı kesimden üretilen `transcript/final.json` ile sahne planı istemi hazırlar. `--engine` ile üretilen aday `plans/storyboard.candidate.json` içinde kalır. Planı gözden geçir ve gereken sahneleri [HyperFrames şablonlarıyla](graphics/README.md) hazırla. Şablonlar için Node.js ve HyperFrames ayrıca gerekir.

Render edilmiş klipleri iş klasörüne koy. Onaylı kesime göre başlama zamanı ve süreleri `graphics/overlays.json` içine yaz. Bu örnek, `kart.mov` dosyasını birinci saniyede başlatır ve iki saniye boyunca gösterir.

```json
{"overlays": [{"path": "graphics/kart.mov", "start": 1, "duration": 2}]}
```

```powershell
python -m atolye render jobs/ilk-video --input cut/locked.mp4 --overlays graphics/overlays.json --captions transcript/final.srt --preview
```

`outputs/preview.mp4` dosyasında kesimi, ses senkronunu, sansürü, grafikleri ve okunurluğu kontrol et. Ayrı SRT'yi oynatıcıya ekleyebilir ya da hem önizlemede hem finalde `--burn-in` ile görüntüye yazdırabilirsin. `--burn-in` FFmpeg'in `subtitles` filtresini gerektirir. Grafik kullanmıyorsan `--overlays` seçeneğini kaldır. Kesim değiştiyse altyazıyı ve grafik zamanlarını yeniden hizala.

```powershell
python -m atolye render jobs/ilk-video --input cut/locked.mp4 --overlays graphics/overlays.json --captions transcript/final.srt
python -m atolye verify jobs/ilk-video --input outputs/master.mp4 --captions outputs/master.srt
```

### 4. Yayın dosyalarını hazırla

İstersen iş klasörüne `publish.json` ekle. `title`, `description` ve isteğe bağlı `chapters` alanlarını kullan. Bölüm satırları `start` ve `title` alanlarını alır. Bölüm kullanırsan ilk `start` değeri `0` olmalı ve en az üç bölüm bulunmalı. Her bölüm en az 10 saniye sürmeli. `start` tam sayı olarak son kurgunun saniyesidir. [YouTube bölümleri](https://support.google.com/youtube/answer/9884579?hl=tr)

```json
{"title": "İlk ekran anlatımım", "description": "Kısa bir uygulama demosu", "chapters": []}
```

İsteğe bağlı `sources.json`, açıklamaya eklenecek kaynakları tutar.

```json
{"sources": [{"id": "ffmpeg", "title": "FFmpeg belgeleri", "url": "https://ffmpeg.org/documentation.html"}]}
```

```powershell
python -m atolye package jobs/ilk-video
```

`outputs/publish/` altında ana MP4, başlık, açıklama, kaynak listesi ve doğrulama raporu oluşur. Final render'da `--captions` ile üretilen `outputs/master.srt`, `captions.tr.srt` adıyla eklenir. İngilizce altyazı ve kapak eklemek için iş klasörüne `transcript/final.en.srt` ve `assets/thumbnail.png` koy. Yeni bir paket sürümü için `--name publish-v2` kullan. YouTube Studio'ya yüklemeden önce dosyaları gözden geçir.

Ana altyazı Türkçe dışında bir dildeyse `publish.json` içine `"language": "en"` gibi bir dil etiketi ekle. Bu etiket, paketlenen SRT dosyasının adına yansır.

## Test

Windows'ta yerel üretim ve iki ajan bağlantısının gerçek çalıştırma sonuçları [doğrulama kaydında](docs/dogrulama.md) bulunur. Türkçe konuşma Whisper small ile, kesim ve sahne planları Codex ve Claude Code ile doğrulandı.

`python -m unittest discover -s tests -v` komutu sentetik kayıt, dikey anlatım tabanı, altyazı doğrulaması ve yayın paketini sınar. Auto-Editor PATH üzerinde varsa sessizlik kesimi testi de çalışır.

## Dosyalar ve araçlar

- **İş klasörü.** `raw/` kayıtlar, `transcript/` ham ve son zaman kodları, `cut/` onaylı kurgu, `plans/` aday planlar, `assets/` medya, `graphics/` grafikler, `outputs/` render ve yayın paketi. CLI seçeneklerindeki `--input`, `--captions`, `--plan` ve `--overlays` yolları iş klasörüne göredir.
- **İş akışları.** [Dört HyperFrames şablonu](graphics/README.md) · [Playwright tarayıcı demosu](demo-browser/README.md) · [Topview, MLX, video-use, ses ve yayın entegrasyonları](docs/entegrasyonlar.md)
- **Yerel ve hesap gerektiren adımlar.** Sentetik demo, kesim, render ve doğrulama yerelde çalışır. Whisper modeli ilk kullanımda indirilir. İsteğe bağlı ajan komutları ile Topview ve yayın akışı, seçtiğin hesabın oturumuna ve erişimine bağlıdır. Medyayı buluta taşıyan adımları kendi onayınla başlat.

## Kaynaklar

Üretim yaklaşımı için [Avenox Studio](https://github.com/avenoxai/avenoxskills/tree/main/avenox-studio), onaylı kesim ve pano akışı için [Sirio Berati](https://github.com/sirioberati/YouTube-AI-Video-Editing-System) ve ayrı kurgu seçeneği için [video-use](https://github.com/browser-use/video-use) incelendi. Paket kendi örneklerini ve kodunu içerir.

## AI video üretim bilgisi — hatayı önleme

[Üretim bilgi kütüphanesi](integrations/blender-higgsfield/docs/production-knowledge/README.md), AI vs VFX: Round Three eğitiminden çıkarılan hata örüntülerini, önleyici kuralları, referans/prompt şablonlarını, kalite kapılarını ve deneyim kayıt sistemini içerir. Üretken video, ürün reklamı, karakter, kamera, hareket ve VFX işlerinde **üretimden önce** ilgili kategoriyi oku. Kaynak gözlemleri ile kendi doğrulanmış testlerini ayır; bu rehber otomatik üretim veya hatasızlık garantisi değildir.

## Motion Design / Marketing Studio (isteğe bağlı)

[Motion Design ajan modülü](integrations/motion-design/README.md) altı görsel anlatım stili, sıfırdan ve referanslı üretim, dokuz kare storyboard, HTML tasarım sayfası, kaynak/varlık ve kredi kontrolü, Türkçe metin QA ve mevcut kurguya devir protokolü sağlar. Çevrimdışı Python plan doğrulayıcısı ve metinsel tasarım sayfası üreticisi, örnek ve testler dahildir. Ajanlar [SKILL.md](integrations/motion-design/SKILL.md) ile başlar; bulut hesabı veya gerçek video renderı otomatik kurulmaz/başlatılmaz.

## Creative Technique Atlas (opsiyonel)

[Creative Technique Atlas](integrations/creative-technique-atlas/README.md) — 666 İngilizce/Türkçe çizim, animasyon, sinematografi, kurgu, renk, ışık ve ses terimi; JSON katalog, kaynak bağlantıları, sahne prompt derleyicisi ve ajan talimatları. Bağımsız modül; mevcut üretim akışını değiştirmez.

## Yaratıcı yönetmenlik ve AI video bilgi kütüphanesi

[**Cinematic Video Production Skill**](skills/cinematic-video-production/SKILL.md) yeni video/animasyon için tür, konu, hedef kitle, duygu, renk, sanat yönetimi, storyboard/mockup, kamera, lens, hareket ve üretim yolunu gerekçeli seçmeye yardımcı olur. [Bilgi kütüphanesi](integrations/blender-higgsfield/docs/production-knowledge/README.md) içinde [Passport Crush](integrations/blender-higgsfield/docs/production-knowledge/CASE-PASSPORT-CRUSH.md) dahil vaka çalışmaları, hata örüntüleri ve kalite kapıları vardır. Ajan ihtiyaca göre okur, gerektiğinde kullanıcıya soru sorar veya güncel kaynakları araştırır. Skill ve YAML şablonları rehberdir; yeni runtime bağımlılığı, otomatik kurulum veya yerelde doğrulanmış render değildir. Ana iş akışı ve onay kuralları aynen geçerlidir.

## Disiplinler arası görsel üretim rehberleri

[Visual Production Foundations](docs/visual-production/README.md) ve [ajan skill'i](skills/visual-production-foundations/SKILL.md): geleneksel sanat, Blender/3D, oyun/realtime, sinema/VFX/kurgu/ses, AI/hybrid yöntemleri, kullanıcı brief'i, İngilizce–Türkçe terimler ve kaynak araştırma protokolü. Bilgi katmanıdır; oyun motoru veya yeni bağımlılık kurmaz. Mevcut video araçları ve onay akışı korunur.

## Telefon kontrollü Blender kamerası (opsiyonel)

[Telefon kamera yöntemi](integrations/blender-higgsfield/phone-camera/README.md): sade 3B bloklama, QR/gyro ile insan kamera performansı, yerel MP4 referansı ve isteğe bağlı AI dönüşümü. Özgün başlangıç sahnesi, prompt ve take manifesti içerir. CamSketch alternatifidir; yeni zorunlu bağımlılık yok. Canlı telefon/Blender ve bulut üretimi henüz doğrulanmadı.
