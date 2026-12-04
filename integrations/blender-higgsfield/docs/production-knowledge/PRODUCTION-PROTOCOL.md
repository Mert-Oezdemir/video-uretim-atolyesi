# Üretim öncesi ve kalite kapıları

Önerilen operasyon protokolü; otomatik uygulanan yazılım değildir. Ana runbook ve kullanıcı onayı üstündür.

## 1. Brief ve shot planı (G0)

Her çekim için ID, anlatı amacı, kaynak klip ve kullanılacak zaman aralığı, çıktı süre/çözünürlük/fps/oran, kamera, ışık, özne, değişecek/korunacak alan, devamlılık, kabul ölçütü ve risk ID'lerini yaz. Kaynak hakları, kimlik izni ve paylaşım sınırlarını kontrol et. Eksik bilgiyi varsayım olarak işaretle. Anlatı temelli işlerde her shot için karakter hedefi, engel, alt metin, seyircinin görmesi gereken tepki, A-roll/B-roll rolü ve sahneye izinli kıyafet kimliğini ekle. Önce röportaj/ana anlatı ritmini planla; destekleyici sahnelerin giriş ve dönüş noktalarını belirle. Ham dosyayı kilitle; kaynak, aday ve final ayrı kalsın. Değişiklik gerekmiyorsa REUSE.

## 2. Motor ve maliyet (G1)

Önce mevcut yerel araçları ve gerçek bağlantıyı [runbook](../../AGENT-RUNBOOK.md) ile denetle. Basit grafik/başlık → HTML/Canvas/Remotion; kesin geometri/kamera/fizik → Blender; fotogerçek karmaşık dönüşüm → uygun üretken video modeli; hassas çekimde hibrit. Bunlar öneri, çalışır kurulum iddiası değildir. Üretim öncesi güncel model adı, referans tip/sayı/süre/çözünürlük limitleri, kredi/deneme maliyeti ve veri gönderimi kontrol edilir. Bilinmiyorsa NOT_VERIFIED; ücretli çağrı yapılmaz.

## 3. Referans kilidi (G2)

Karakter/ürün sheet, materyal, kimlik (izinli), mekân/ışık, yerleşim ve hareket referanslarını ayrı tanımla. Onaylı sürüm, dosya adı ve rolü kayda geçsin; Elements gibi kayıtlı varlıklar varsa doğru eşleşmeyi kontrol et. Ekran koordinatı, derinlik, ölçek ve bakış yönü için işaretli kare; karmaşık harekette ücretsiz kaba animatik. Planlama kılavuzu ile final modele gönderilecek temiz referansı ayır. Çizgileri yanlışlıkla nihai görüntüye taşımama kontrolü. Kıyafet ve aksesuarı kimlikten ayrı, tam görünür referans olarak kaydet; mekân paleti ve eylem için gerekli açıklık/ölçeği planla. Referans gerekmeyen basit mekânı metinle tanımlamak mümkün. Kamera, lens, perspektif ve odak sabitle; model bunları gerçekten desteklemiyorsa kilit garanti değildir.

## 4. Önizleme ve bütçe (G3)

Önce ücretsiz still/animatik, kompozisyon ve risk kontrolü. Kullanıcı bulut yükleme ve kredi için açık onay verirse onaylı en küçük uygun test. Öneri: aynı hipotezle en fazla iki başarısız adaydan sonra dur, teşhis ve yöntemi değiştir; kullanıcı bütçesi daha düşükse ona uy. Her denemede tek ana değişken; sürüm, prompt, referans, model, ayar, harcanan kredi ve hata kodunu kaydet. Çalışan ayarı bozma. Onaylı kredili işte destekleniyorsa 480p taslak / 1080p hedef örneğini değerlendir; taslak ücretsiz değildir ve aynı take'in yükseltilmesi doğrulanmalıdır. Sadece sorunlu ayrıntıyı düzenle veya sınırlı swap testi yap; korunacak alanı belirt. Yeni maliyet/onay kapsamını aşma.

## 5. Aday inceleme (G4)

İlk/orta/son kare ve tam hız + yavaş izleme: kimlik/siluet, geometri, konum/ölçek, ışık/odak, kamera, hareket ağırlığı/temas, çevresel tepki, temporal tutarlılık, kesim eşleşmesi. Oyunculukta hedef, bakış, duraksama, doğal tepki ve anlatı anlamı; kostümde yalnız ilgili sahnede giyilmesi; mekânda fiziksel engelin gerçekten çalışması; kamerada gerekli iki yüzün görünmesi. Her madde PASS/FAIL/BLOCKED/NOT_VERIFIED. Kritik FAIL varsa final yok; neden hipotezi + düzeltme + yeni kabul ölçütü. Gerekiyorsa nötr dublör, yerleşim görseli, motion guide veya Blender'a geç. Kullanıcı onayı olmadan harcamayı yineleme.

## 6. Final ve öğrenme (G5)

Onaylı adayla renk, ses, altyazı ve kurgu; oyunculuğu seçtikten sonra izinli ses alternatiflerini karşılaştır, replik/tempo/dudak uyumunu kontrol et. A-roll/B-roll geçişlerinde anlamı ve ritmi koru, gerektiğinde müziksiz ortam sesi kullan; ana atölyenin önizleme/final prosedürünü uygula. Dosya varlığı, ffprobe teknik raporu, görsel kabul ve çıktı sürümü ayrı kanıtlardır. Başlatıldı ≠ tamamlandı. Her başarısız deneme ve başarılı düzeltme için [öğrenim kaydı](LEARNING-LOG.md); doğrulanmış yeni örüntüleri hata kütüphanesine taşı. Özel medya ve kişisel verileri iş klasöründe tut; public repoya anonim ders dışında koyma.

## Durdurma koşulları

Yetki/maliyet belirsiz; kaynak hakkı yok; model referansı desteklemiyor; kritik kalite kusuru; aynı hata tekrar ediyor; limit doldu; çıktının gerçek dosyası bulunamadı. Durdur, neden ve yerel/ücretsiz alternatif bildir. Hatasızlık garanti edilemez.

İlgili örnek: [Animals vaka çalışması](CASE-ANIMALS.md); riskler AN-* kimlikleriyle [hata kütüphanesinde](FAILURE-PATTERNS.md).

## Yaratıcı karar ve asset-first ek kapısı (G0–G3)

Yeni video/animasyon için [Cinematic Video Production Skill](../../../../skills/cinematic-video-production/SKILL.md) yönlendiricisini kullan. G0: konu, tür, kitle ve hedef duygudan gerekçeli stil/renk/kamera seç; gerektiğinde kullanıcıya birkaç odaklı soru veya seçenek, mevcut bilgiyi tekrar sorma. G1: shot başına DIRECT/PREVIS/TRADITIONAL/HYBRID/REUSE; gerçek araç limitleri ve maliyet. G2: moodboard, style frame, storyboard, asset sürümleri ve referans çelişki kontrolü; ihtiyaç kadar, hazır kurguya gereksiz ek yük yok. G3: animatic ve kritik asset kombinasyonlarını hareket içinde erken test et; performans riski ve proxy okunurluğu. G4–G5 mevcut kalite/izin kuralları korunur. İlgili [tür kararları](CREATIVE-DECISIONS.md) ve [Passport Crush](CASE-PASSPORT-CRUSH.md) vaka riskleri PC-*. Kaynakları, testleri, varsayımları ayır. 
