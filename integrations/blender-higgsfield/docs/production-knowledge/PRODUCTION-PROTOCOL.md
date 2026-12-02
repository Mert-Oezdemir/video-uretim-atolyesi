# Üretim öncesi ve kalite kapıları

Önerilen operasyon protokolü; otomatik uygulanan yazılım değildir. Ana runbook ve kullanıcı onayı üstündür.

## 1. Brief ve shot planı (G0)

Her çekim için ID, anlatı amacı, kaynak klip ve kullanılacak zaman aralığı, çıktı süre/çözünürlük/fps/oran, kamera, ışık, özne, değişecek/korunacak alan, devamlılık, kabul ölçütü ve risk ID'lerini yaz. Kaynak hakları, kimlik izni ve paylaşım sınırlarını kontrol et. Eksik bilgiyi varsayım olarak işaretle. Ham dosyayı kilitle; kaynak, aday ve final ayrı kalsın. Değişiklik gerekmiyorsa REUSE.

## 2. Motor ve maliyet (G1)

Önce mevcut yerel araçları ve gerçek bağlantıyı [runbook](../../AGENT-RUNBOOK.md) ile denetle. Basit grafik/başlık → HTML/Canvas/Remotion; kesin geometri/kamera/fizik → Blender; fotogerçek karmaşık dönüşüm → uygun üretken video modeli; hassas çekimde hibrit. Bunlar öneri, çalışır kurulum iddiası değildir. Üretim öncesi güncel model adı, referans tip/sayı/süre/çözünürlük limitleri, kredi/deneme maliyeti ve veri gönderimi kontrol edilir. Bilinmiyorsa NOT_VERIFIED; ücretli çağrı yapılmaz.

## 3. Referans kilidi (G2)

Karakter/ürün sheet, materyal, kimlik (izinli), mekân/ışık, yerleşim ve hareket referanslarını ayrı tanımla. Onaylı sürüm, dosya adı ve rolü kayda geçsin; Elements gibi kayıtlı varlıklar varsa doğru eşleşmeyi kontrol et. Ekran koordinatı, derinlik, ölçek ve bakış yönü için işaretli kare; karmaşık harekette ücretsiz kaba animatik. Planlama kılavuzu ile final modele gönderilecek temiz referansı ayır. Çizgileri yanlışlıkla nihai görüntüye taşımama kontrolü. Kamera, lens, perspektif ve odak sabitle; model bunları gerçekten desteklemiyorsa kilit garanti değildir.

## 4. Önizleme ve bütçe (G3)

Önce ücretsiz still/animatik, kompozisyon ve risk kontrolü. Kullanıcı bulut yükleme ve kredi için açık onay verirse onaylı en küçük uygun test. Öneri: aynı hipotezle en fazla iki başarısız adaydan sonra dur, teşhis ve yöntemi değiştir; kullanıcı bütçesi daha düşükse ona uy. Her denemede tek ana değişken; sürüm, prompt, referans, model, ayar, harcanan kredi ve hata kodunu kaydet. Çalışan ayarı bozma. Yeni maliyet/onay kapsamını aşma.

## 5. Aday inceleme (G4)

İlk/orta/son kare ve tam hız + yavaş izleme: kimlik/siluet, geometri, konum/ölçek, ışık/odak, kamera, hareket ağırlığı/temas, çevresel tepki, temporal tutarlılık, kesim eşleşmesi. Her madde PASS/FAIL/BLOCKED/NOT_VERIFIED. Kritik FAIL varsa final yok; neden hipotezi + düzeltme + yeni kabul ölçütü. Gerekiyorsa nötr dublör, yerleşim görseli, motion guide veya Blender'a geç. Kullanıcı onayı olmadan harcamayı yineleme.

## 6. Final ve öğrenme (G5)

Onaylı adayla renk, ses, altyazı ve kurgu; ana atölyenin önizleme/final prosedürünü uygula. Dosya varlığı, ffprobe teknik raporu, görsel kabul ve çıktı sürümü ayrı kanıtlardır. Başlatıldı ≠ tamamlandı. Her başarısız deneme ve başarılı düzeltme için [öğrenim kaydı](LEARNING-LOG.md); doğrulanmış yeni örüntüleri hata kütüphanesine taşı. Özel medya ve kişisel verileri iş klasöründe tut; public repoya anonim ders dışında koyma.

## Durdurma koşulları

Yetki/maliyet belirsiz; kaynak hakkı yok; model referansı desteklemiyor; kritik kalite kusuru; aynı hata tekrar ediyor; limit doldu; çıktının gerçek dosyası bulunamadı. Durdur, neden ve yerel/ücretsiz alternatif bildir. Hatasızlık garanti edilemez.
