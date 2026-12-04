# Telefon kontrollü sanal kamera (opsiyonel)
Durum: Dokümantasyon + özgün Blender başlangıç sahnesi; gerçek cihaz/Blender testi NOT_VERIFIED. Ana video iş akışına veya kurulum bağımlılıklarına değişiklik yok.

## Ne zaman seçilir?
İnsan tarafından oynanan POV, omuz kamerası, doğal bakış değişimi, karaktere tepki, lens hareketi ve tek plan için. Önce sade 3B bloklama; sonra yönetmen telefonla kamera hareketini oynar. AI video isteğe bağlı olarak görünümü dönüştürür. Geometrinin, kimliğin veya hareketin birebir korunacağı garanti edilmez.
Sabit, parametrik kamera rotaları için [CamSketch](../../camera-motion/README.md); tamamen yerel sahne için mevcut [Blender modülü](../README.md) yeterli olabilir. CamSketch canlı telefon takibi değildir.

## 1. Ön koşul ve bağlantı
- [Ajan kuralları](../AGENTS.md), [Runbook](../AGENT-RUNBOOK.md), [kabul ölçütleri](../docs/ACCEPTANCE.md) geçerlidir.
- Resmî Higgsfield eklentisi için Blender 5.1+; belgelenen platformlar Windows/macOS. https://higgsfield.ai/plugins/blender adresinden ZIP al, açmadan Blender penceresine sürükle veya Preferences > Add-ons > Install from Disk kullan. İmzayı/kaynağı kontrol et, oturum aç.
- Bu eklenti ücretsiz Blender uygulamasının parçası değildir; hesabı ve interneti gerektirebilir. Scene Builder ve AI üretimleri kredi tüketebilir; arayüzde maliyeti önceden kontrol et.
- Claude/Codex veya başka ajanın kullanılması zorunlu değildir. Sadece kamera için Blender sahnesi ve eklenti yeterli olabilir. Ajan köprüsü gerekirse sağlayıcı rehberindeki https://bridge.higgsfield.ai/mcp adresini kullan; normal asset MCP'si https://mcp.higgsfield.ai/mcp farklıdır. Yetkilendirme ve canlı araç keşfi yapılmadan bağlı deme; yeni bir MCP tanımını otomatik kurma.
- Eklenti içinde Camera sekmesi > QR kod > telefonun kamerasıyla tara > tarayıcıda Start. İzinleri yalnız resmî bağlantıda ver. QR/oturum bağlantısını paylaşma; fiziksel ortam güvenli olsun. Telefon ve Blender'da gerçek hareketi kontrol et.

## 2. Sahne hazırla (ücretsiz yerel başlangıç)
Önce boş veya kopya proje. Aktörleri, objeleri, ışık ve zamanlamayı basit bloklarla temsil et. Yoğun detay ve dokular referansın final görünümüne istenmeyen şekilde taşınabilir. Kamera başlangıç pozunu tek karede tanımla, aktör animasyonları bağımsız kalsın.
Depo kökünden, Blender PATH üzerinde ise:
~~~bash
blender --background --factory-startup --python-exit-code 1 --python integrations/blender-higgsfield/phone-camera/build_demo.py -- --output jobs/phone-demo/phone_blockout.blend
~~~
Betik 8 saniye, 24 fps, 16:9, basit koridor/aktör hareketi ve bir başlangıç kamera keyframe'i üretir. Var olan çıktı dosyasını reddeder. Blender sahnesini sıfırladığı için yalnız ayrı arka plan sürecinde çalıştır. Harici kütüphane, model, ağ veya hesap gerekmez. Blender'ı GUI'de açıp .blend dosyasını incele; bu betik telefon eklentisini kurmaz ya da kontrol etmez.

## 3. Kamera performansı
- Camera aç, QR ile eşleştir. Ayarlar: Walking (POV için), Solid shading, Auto kalite. Drone modu yalnız sahne gerektiriyorsa.
- Joystick ile konum değiştir; gyro/motion iznini açıp yönleri dene. Telefonun ileri/geri hareketinin izlenmesi cihaza ve moda bağlıdır; tam 6DoF garanti değil.
- Reset Pose ile başlangıca dön. Kadrajı (örn. 16:9 veya 9:16) ve lensi ayarla. Zoom için yumuşatma/easing dene; örnek 2 sn, zorunlu değil.
- Sahne timeline'ını başlangıca getir; Record/Play düğmesinin gerçek işlevini arayüzde doğrula (videodaki renkler sürümle değişebilir). Aktör hareketleri sürerken bakış ve zoom performansını kaydet.
- Stop; kaydı timeline'da oynat ve kamera rotasının gerçekten kaydedildiğini doğrula. Birden fazla take için ayrı .blend kopyaları kullan. Reset/record eski take'i değiştirmesin.
- Kontrol: başlangıç/orta/son kadraj, titreme, duvara girme, hız, zoom, odak, aktör görünürlüğü, mekân sürekliliği.

## 4. Yerel referans
Blender Output Properties: ayrı take klasörü, uygun fps/çözünürlük, video/FFmpeg ve H.264 MP4 (veya PNG kare dizisi). Render > Render Animation. Workbench/Solid referansına yakın hafif ayarlar kullan. Çıktı dosyası oluşmadan hazır deme.
~~~bash
ffprobe -v error -show_format -show_streams -of json reference.mp4
~~~
PNG kare dizisi varsa FFmpeg ile yeni MP4'e dönüştürülebilir (24 fps örneği, gerçek kare adı/başlangıç numarasına göre değiştir):
~~~bash
ffmpeg -n -framerate 24 -start_number 1 -i "frame_%04d.png" -c:v libx264 -pix_fmt yuv420p reference.mp4
~~~
Ayrı take klasöründe .blend, reference.mp4, brief, karakter/mekân referansları ve [take manifest](take.example.json) kopyası sakla. Yerel özel medyayı Git'e ekleme.

## 5. İsteğe bağlı AI dönüşümü
[PROMPTS.md](PROMPTS.md) rol ayrımını kullan: video hareket/zaman/kadraj, karakter sayfası kimlik, mekân sayfası görünüm, prompt ışık ve final stil. Modelin seçilen arayüzde hareket videosu kabul ettiğini, süre/oran, referans limitini ve maliyeti doğrula. Seedance 2.5 resmi eklenti rehberinde listelenir; MAGI-2 eğitimde ekonomik alternatif olarak gösterilir, güncel kredi ve referans desteği garanti değildir. Açık medya yükleme ve kredi onayı olmadan çağrı yapma. Yerel alternatif: Blender render; LTX/ComfyUI ile kontrol desteği kurulu workflow'a göre ayrı değerlendirilir.
A/B: aynı brief ve görsel referansla (A) metin, (B) telefon hareketi MP4. CamSketch varsa (C) parametrik yol. Her ücretli deney ayrı onaylı olsun. Kamera uyumu, karakter kimliği, zamanlama, bozulma, kredi ve yeniden deneme kaydı tut.

## 6. Kabul kapıları
1. Blender sürümü/eklenti/oturum: ayrı kanıt. QR ile gerçek cihaz bağlantısı: PASS ancak canlı sahne kamera hareketi görülürse.
2. .blend başlangıç pozunda; aktör animasyonu var; kayıt sonrası rotada yeni keyframe/gerçek playback doğrulanır.
3. MP4 yerelde mevcut, FFprobe süre/fps/oran beklenenle uyumlu; görsel inceleme geçer.
4. Yükleme ve ücret onayları alınmadıysa bulut adımı BLOCKED/NOT_REQUESTED. Üretildiyse referans uyumu ve artefaktlar incelenir.
5. Onaylı son çıktı mevcut atölyenin önizleme/final/yayın protokolüne devredilir; otomatik yayın yok.
Kaynaklar ve sınırlar: [SOURCES.md](SOURCES.md).
