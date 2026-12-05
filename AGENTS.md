# Depoda çalışan ajanlar

Yerel tek ajan akışı şu sırayı izler. Önce `doctor` ve `init` çalıştır. Ham kayıt yalnızca ses içeriyorsa veya görüntü ve anlatım ayrıysa `prepare` kullan. Ham transkripti oluştur, `plan --engine codex` veya `plan --engine claude` ile aday kesim hazırla. Kullanıcı aday kesimi onaylayınca `run JOB --plan plans/cut.candidate.json` ile önizleme üret. Gerekli grafik ve ses revizyonlarını uygula. Kullanıcı önizlemeyi onayladığında aynı ayarlarla `--final` ekleyip yayın paketini üret. Kaydın tamamı korunacaksa `--keep-all` seç. `run --language` teslimdeki ana altyazının dilini de belirler.

- `README.md` içindeki komutları depo kökünden çalıştır. CLI'daki `JOB`, iş klasörünü gösterir. `--input`, `--plan`, `--overlays` ve `--captions` yolları o iş klasörüne göredir.
- Ham kaydı ve ham transkripti koru. Kesim adaylarını kaynak zamanına göre öner. Onaylı kesimi değiştiren bir revizyondan sonra altyazıyı yeniden üret veya aynı kesim planıyla yeniden zamanla.
- Altyazı, sahne grafiği ve bölüm zamanlarını `cut/locked.mp4` üzerinden hesapla. Eksik kaynak veya zaman kodu varsa bunu belirt. Ürün sürümü, sayı, ölçüm ya da kaynak uydurma.
- Her sahne için kullanılacak dosyayı ve doğru zaman aralığını kaydet. Grafik ve başlık metnini kaynakla karşılaştır. Sahne düzenini 16:9 ve 9:16 için ayrı değerlendir.
- Önce önizleme üret. Kullanıcıdan kesim, sansür, ses senkronu ve okunurluk kararını al. Final render veya dış platforma yayın için kullanıcı talimatına göre ilerle.
- Yerel üretim dosyalarını, ham medyayı, özel notları ve anahtarları Git'e ekleme. Bir bulut sağlayıcısına medya göndermeden veya ücretli üretim başlatmadan önce hangi içeriğin gideceğini ve tahmini maliyeti kontrol et. Kullanıcının açık yetkilendirmesini kullan.
- Kod değişikliklerinde ağ gerektirmeyen sentetik demoyu doğrula. Gerçek Whisper, Topview, Playwright veya HyperFrames testi yapılmadıysa o entegrasyonu doğrulanmış diye sunma.


## Blender + Higgsfield ajan yönlendirmesi

İstek **kodla 3D/video animasyonu, Blender MCP, Codex bağlantısı, Higgsfield, ürün-patlatma, saat/kamera, vinç/apartman veya video modellerine alternatif animasyon** hakkındaysa, ana kurgu sürecine başlamadan önce:

1. `integrations/blender-higgsfield/AGENTS.md`
2. `integrations/blender-higgsfield/AGENT-RUNBOOK.md`
3. `integrations/blender-higgsfield/docs/VIDEO-ENVANTER.md`
4. `integrations/blender-higgsfield/docs/ACCEPTANCE.md`

dosyalarını oku. Kurulum tespiti için **entegrasyon klasöründe** `python scripts/doctor.py --json` çalıştır. Offline tanılama MCP'nin gerçekten bağlı olduğunu **kanıtlamaz**; canlı bağlantıyı salt-okunur MCP çağrısıyla ayrıca doğrula. Bulut modelleri için OAuth ve hesap onayını kullanıcı tamamlar; tahmini kredi/maliyet ve izin olmadan ücretli üretime geçme. Önce küçük ücretsiz önizleme, sonra kullanıcı incelemesi, sonra final. Ana atölyenin mevcut iş güvenliği ve onay protokolü geçerli kalır.


## Kamera hareketi referansı

Kamera yörüngesi, hareket referansı, CamSketch, Three.js ile basit önizleme veya MAGI-2/Seedance kamera karşılaştırması istenirse önce `integrations/camera-motion/AGENTS.md`, `README.md`, `SKILL.md` ve `TEST-PLAN.md` oku. Doctor ve list salt okunurdur; kurulum/ağ erişimi, bulut yükleme ve ücretli üretim için ayrı izinler gerekir. Ana Blender ve kurgu akışını koru.

## Haricî video / 3D referansları (isteğe bağlı)

Kodla MP4, referanstan mekanizma/ev/dekor, Blender kamera planlama veya 3D ön-görselleştirme (previs) istenirse mevcut Blender runbook'una ek olarak `integrations/blender-higgsfield/docs/EXTERNAL-REFERENCES.md` dosyasının yalnız ilgili bölümünü oku. Kaynakları kurulu sayma; mevcut yerel araçlar yeterliyse yeni skill, MCP, bağımlılık veya bulut servisi ekleme. Ana üretim ve onay akışı değişmez.

## AI video üretiminde deneyimden öğrenme

Üretken video, görselden videoya, karakter/ürün tutarlılığı, kamera/hareket ve VFX görevlerinde, model çağrısından önce `integrations/blender-higgsfield/docs/production-knowledge/README.md`, `FAILURE-PATTERNS.md` ve `PRODUCTION-PROTOCOL.md` (aynı dizinde) dosyalarını oku; ihtiyaca göre `PROMPT-PLAYBOOK.md` kullan. Shot planında ilgili hata ID'lerini, referans rollerini, korunacak/değişecek öğeleri ve kabul ölçütlerini yaz. Önce ücretsiz önizleme; hak, yetki, model sınırı ve maliyet doğrulanmadan bulut işlemi yapma. Başarısız aynı hipotezi körlemesine tekrarlama; `LEARNING-LOG.md` ile gözlem, değişken ve kanıtı kaydet. Kaynak vakalarını kendi testinmiş gibi sunma. Özel medya ve kişisel kayıtları yerel tut; ana onay protokolü geçerlidir.

## Motion Design / Marketing Studio (isteğe bağlı)

İstek editorial motion, 2D explainer, SaaS launch, konuşmacı grafik katmanı, hypermotion, mimari tanıtım, referanstan video veya 9 kare storyboard/HTML design sheet ise önce `integrations/motion-design/SKILL.md`, `AGENT-RUNBOOK.md`, `PROMPT-PLAYBOOK.md` ve `ACCEPTANCE.md` (aynı dizin) dosyalarını oku. Planı `motion_plan.py validate` ile kontrol et; metinsel HTML taslağını gerçek storyboard veya render sayma. Yerel araçları önce değerlendir; mevcut Blender/Higgsfield ve üretim bilgi kuralları, kullanıcı onayı, kredi/medya aktarımı ve ana atölye önizleme/final kapıları aynen geçerlidir.

Motion Design için [örnek agent başlangıç komutu](integrations/motion-design/AGENT-STARTER-PROMPT.md) sabit reçete değildir. Önce proje bağlamını ve mevcut gereksinimleri incele; proje için ek gereksinimleri düşün, zorunlu/isteğe bağlı ayrımı yap. Kritik bilinmeyenleri kullanıcıya sor, mevcut bilgiyi tekrar sorma; düşük riskli kararları gerekçeli varsayımla al. Örnekteki pilot ve araçlar tüm projelerde zorunlu değildir. Mevcut onay ve güvenlik kurallarını koru.

## Yaratıcı yönetmenlik / sinematik video skill'i

Yeni video, animasyon, reklam, belgesel, motion, görsel anlatı, renk tasarımı, storyboard, mockup, kamera/çekim seçimi isteklerinde **önce [skills/cinematic-video-production/SKILL.md](skills/cinematic-video-production/SKILL.md)** yönlendiricisini oku. Konuya göre yalnız ilgili renk, stil, tür, kamera, storyboard, animasyon ve asset rehberini aç; hazır videoda basit kesim isteyen kullanıcıya tüm sinematik süreci dayatma. Brief'teki bilgiyi tekrar sorma, gerektiğinde odaklı sorular veya gerekçeli seçenekler sun. Güncel model/araç limitlerini, konu gerçeklerini, hakları ve yayın formatını gerektiğinde araştır; VAKA/BELGE/ÖNERİ/DOĞRULANDI ayrımı yap. Çekim bazlı risk ve kalite kontrolünü uygula. Bu skill mevcut runbook, motion design, yerel öncelik, kullanıcı onayı, ücret/bulut/yayın ve kaynak koruma kurallarını değiştirmez. Otomatik skill yükleme ya da render iddiası yoktur.

## Disiplinler arası görsel üretim (Visual Production Foundations)

Blender/3D modelleme, görsel sanat, grafik/illüstrasyon, oyun/realtime 3D, sinema/VFX/animasyon veya AI destekli görsel üretim talebinde [skills/visual-production-foundations/SKILL.md](skills/visual-production-foundations/SKILL.md) ile başla. [docs/visual-production/README.md](docs/visual-production/README.md) üzerinden yalnız ilgili rehberi seç; brief soruları, İngilizce–Türkçe terimler, kaynaklar, klasik/AI teknikleri ve disipline özel kabul testlerini kullan. Oyun talebinde hedef motor ve cihazı doğrula; bir render'ı oynanabilir oyun sayma. Kullanıcıdan bilinen bilgiyi tekrar sorma; kaynak/hak/izin/maliyet belirsizse güvenli taslak ve araştırmayla ilerle. Video isteklerinde mevcut cinematic/motion/runbook yönlendirmeleri ve tüm onay kapıları geçerlidir. Bu kütüphane otomatik kurulum veya yerel test değildir.

## Telefon kontrollü sanal kamera / POV

Telefon, QR, gyro, handheld/POV veya insanın oynadığı kamera hareketi istendiğinde `integrations/blender-higgsfield/phone-camera/README.md`, `PROMPTS.md` ve `SOURCES.md` dosyalarını oku. Yerel demo ile başla; mevcut .blend dosyalarını koru. Telefon eşleştirmesini, gerçek kamera kaydını, referans MP4'ü ve model desteğini ayrı ayrı doğrula; onaysız bulut yüklemesi, kredi veya yayın yok. CamSketch canlı gyro takibi değildir.

## Dinamik model seçimi ve önizleme → final kapısı (2026-12-05)

Bu kural yeni generatif görsel/video (ve bunların düzenleme/animasyon aşamaları) için zorunludur; sıradan yerel kurguya yeni AI çağrısı dayatmaz. Mevcut gizlilik, hak, sandbox, manuel gönderim ve harcama kurallarını gevşetmez. Önceki model adları, örnek ayarlar ve tercih tabloları yalnız tarihli başlangıç önerileridir, kalıcı varsayılan değildir. Bu bölüm eski otomatik model geçişi/tek aşamalı üretim önerilerine göre önceliklidir.

1. Her yeni üretim işi ve her yeni ücretli deneme/finalden önce erişilebilir resmî katalog, bağlı hesabın canlı model/araç listesi ve gerçek parametre/maliyet önizlemesini salt okunur kontrol et. Model ID/sürüm, uygunluk, oran, süre, çözünürlük, referans/ses desteği, kredi/para birimi, lisans, hesap/kanal (web/MCP/API/yerel) ve kontrol zamanı/kaynağını kaydet. Yeni modelin otomatik olarak daha iyi olduğunu varsayma; abonelik hakkını başka kanala taşıma. Doğrulanamayanı NOT_VERIFIED olarak belirt; eski listeyle tahmini bulut üretimi başlatma.
2. Mevcut asset ve ücretsiz yerel yöntemleri önce değerlendir. İşe uygun 2–3 güncel seçenek varsa ekonomi/denge/kalite olarak kıyasla; her biri için gerçek ayarlar, deneme/final maliyeti ve sınırlamaları göster. Tek aday varsa nedenini yaz. Kullanıcıdan model/sağlayıcı, taslak ayarı, deneme sayısı, toplam kredi tavanı ve gerekliyse ayrı dosya/hedef aktarım onayı al; daha önce verilen açık, hâlâ geçerli aynı kapsam onayını tekrar sorma. Varsayılan ek harcama 0; bilinmeyen maliyet izin değildir.
3. Üretimden önce ücretsiz storyboard, referans kare, animatik veya yerel proxy mümkünse kullan. Sonra seçilen modelde izinli, en düşük maliyetli fakat kritik riski ölçebilen gerçek önizlemeyi üret: tek görsel/tek kısa shot, düşük desteklenen çözünürlük/kalite/süre, bir varyant, gerekiyorsa aynı oran ve referanslarla. Sabit 480p/5 sn gibi ayarları destek varsayma; düşük ayar daha ucuz olmayabilir. Ücretsiz taslak yoksa önce gerçek fiyatı sor, kendiliğinden ücretli deneme yapma.
4. Gerçek oynatılabilir/görülebilir önizlemeyi ve dosya/iş ID'sini sun; kompozisyon, kimlik/ürün tutarlılığı, metin, hareket, titreme, artefakt, ses ve hedefe uygunluğu denetle (ilgili olanlar). Kullanıcının taslağı görüp onaylamasını veya revizyon istemesini bekle; sıraya alınmış iş, metin veya storyboard gerçek model önizlemesi değildir. Başarısızsa yalnız problemli sahneyi düzelt, bir ana değişkeni değiştir; aynı hipotezde iki başarısız denemeden sonra dur ve teşhis et. Her yeni deneme açıkça onaylı sayı/bütçe içinde olmalı.
5. Finalden önce güncel maliyeti ve model/ayarları yeniden doğrula; onaylanan taslakla eşleşen prompt, referans, seed (varsa), oran ve hareketi koru. Gerçek upscale/extend/yeniden render seçeneklerini karşılaştır; upscale yeni detay garantisi değildir, yeniden üretim aynı kareleri garanti etmez. Final çözünürlük/süre, toplam maliyet (denemeler dahil), yöntem ve varsa farkı göstererek ayrı kullanıcı final onayı al. Yalnız kabul edilen sahneleri yükselt; yeniden üretim varsa finali tekrar görsel/teknik incele. Otomatik yayın yok.
6. Model/sağlayıcı, referans, maliyet, kalite veya deneme kapsamı değişirse önce kullanıcıya sor; önceden açıkça onaylanan, halen doğrulanmış fallback dışında sessiz geçiş yok. İş ID'si pending/running/unknown ise durum sorgula, kör yeniden gönderme yok. Hesap yetkisi, lisans, gizlilik ve güvenlik sınırını fallback ile aşma.
7. Proje içinde güvenli bir üretim kaydı tut: kontrol zamanı/kaynak, adaylar, seçilen model/ayar, taslak ve final ayrı onayları, beklenen/gerçek kredi, toplam kalan bütçe, prompt/referans sürümü veya hash, iş ID, çıktı yolu, QA ve hata/öğrenim. Sır veya özel medya loglama/commit etme. Aynı başarılı asseti tekrar üretmeden kullan. Gerçek bağlantı/çıktı/test yoksa açıkça BLOCKED/NOT_VERIFIED raporla.

Kabul ölçütü: eski model listesiyle kör üretim yok; fiyat bilinmiyorsa çağrı yok; model seçimi ve gerçek taslak kullanıcıya gösterilmeden final yok; onaysız kredi, otomatik tekrar veya yayın yok. Bu bir ajan davranış sözleşmesidir; tek başına teknik harcama kilidi, yeni entegrasyon veya arka plan otomasyonu değildir.
