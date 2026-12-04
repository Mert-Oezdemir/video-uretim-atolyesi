# Asset-first — görsel dünya ve varlık yönetimi

Kaynak vaka: [Passport Crush](CASE-PASSPORT-CRUSH.md). Aşağıdaki protokol öneridir; her işte her asset zorunlu değildir.

1. Brief ve anlatı vuruşları; hangi varlıkların tekrarlandığını ve hangi ayrıntıların hikâyeye kritik olduğunu çıkar.
2. [Sanat yönetimi](COLOR-ART-DIRECTION.md): moodboard, style frame, renk/ışık, şekil dili, doku ve fizik kuralları. İki farklı yaklaşımı karşılaştırmak gerekiyorsa erken yap.
3. Karakter sheet: nötr fon, önden/3-4/yandan/arkadan, tam beden, yüz/ifade, eller/ayaklar, siluet, oran, kıyafet, ayırt edici aksesuar. Çok açılı sheet tutarsızsa önce düzelt; tek bir görsel girdide çok panelin model tarafından yanlış yorumlanabileceğini kontrol et.
4. Prop sheet: form, boyut/oran, malzeme, renk, farklı açılar, iç/dış görünüm, hareket eden parçalar ve durum varyantları. Ürün metni/logosu gerçek kaynakla korunmalı; ölçü uydurma.
5. Environment sheet: yerleşim, ölçek, bakış açıları, günün saati, ışık yönü, giriş/çıkış, eylem alanı. Gerekirse basit top view/3D blocking.
6. FX sheet: şekil, renk, temas, yayılım, zaman ve sönümlenme. Yoğun doku/efektin hareket sırasında okunurluğunu kontrol et. Ses efektini ayrı planla.
7. Kritik asset kombinasyonlarıyla kısa hareket testleri. Tek kare onayı yeterli değildir. Stil, doku, renk, yüz/aksesuar, fizik, odak ve temas kontrolü. Ücretsiz yerel animatik önce; onay olmadan bulut/kredi yok.
8. Onaylı tasarımları sürümlendir: ID, dosya, rol, referans kaynağı/hak, sürüm, geçerli sahne/durum, değişmemesi gerekenler, test kanıtı. Tekrar edilmeyen arka plan detayını metinle üretmek yeterli olabilir. Aynı varlığa çelişkili referans verme.
9. Shot planıyla bağla; resim görünüm, video hareket/kamera, layout konum, renk referansı yalnız palet. Planlama çizgisi ve temiz model girdisi ayrı kalsın. Modelin desteklediği referans sayısı ve biçimi güncel doğrulanır.
10. Revizyon: asset değiştiğinde etkilenen shot'ları tespit et; seçili iyi adayları sakla, yeni sürümde kimlik/kadraj/ışığı tekrar test et. Ham medya ve özel dosyalar yerel; public repoya yalnız anonim yöntem ve paylaşılabilir örnek.

## Minimum varlık manifesti

ID, tür, sürüm, durum (DRAFT/APPROVED/RETIRED), dosya ve varsa hash, görsel rol, kimlik/kostüm/ölçek kilidi, durum varyantları (örn. kapalı/açık), izinli sahne, kaynak/hak, onay/test kanıtı. [Şablon](../../../../skills/cinematic-video-production/asset-manifest.yaml).

## Üretim yolu seçimi

- DIRECT: basit hareket ve kadraj; onaylı görsel + prompt veya text-to-video.
- PREVIS: belirli kamera, hareket yolu, zamanlama, birden çok çarpışma/etkileşim; Blender/camera-motion ile okunaklı kaba referans.
- TRADITIONAL: kesin geometri, tipografi, ürün/marka, el/obje performansı veya modelin kontrol edemediği eylem; 2D/3D keyframe, rig, compositing, gerçek çekim.
- REUSE: zaten amaca uygun, hakları doğrulanmış shot'ı koru.
- HYBRID: yalnız gerekli kısmı üret; kalanını geleneksel yöntemle kilitle.

Ajan bu seçimi gerekçelendirir; bir sağlayıcının referans desteğini ya da kurulu olduğunu varsaymaz. [Performans açığı](PERFORMANCE-GAP.md), [kamera](CINEMATOGRAPHY.md), [protokol](PRODUCTION-PROTOCOL.md).
