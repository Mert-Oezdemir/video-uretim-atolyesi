# Hata örüntüleri ve önleyici çözümler

VAKA sütunu videodaki transkriptin özgün özetidir; önleyici kural ve kabul ölçütleri bizim türetimlerimizdir. Neden sütunu kesin kök neden değil, olası teşhistir.

| ID / kategori | VAKA: belirti ve denenmiş çözüm (video zamanı) | ÖNERİ: üretimden önce | Kabul / kontrol |
|---|---|---|---|
| REF-01 Tasarım | 01:15–02:02: birçok yaratık tasarımı; hareket testleri seçimi kolaylaştırdı | Karakter sayfası, önden/yandan/arkadan görünüm ve küçük hareket testi; onaylı varyantı kilitle | Siluet, oranlar ve ayırt edici detaylar aynı |
| MAT-01 Doku | 02:05–02:39: deri/tüy yapay göründü; gerçek materyal referanslarıyla iyileşti | Her referansın görevini yaz (deri, tüy, renk); geometriyi değiştirme | Doku ölçeği, doğal detay, ışık tutarlı |
| ID-01 Kimlik | 02:41–04:29: yüz karıştı; çok açılı video referansı ve kaynak başını bulanıklaştırma işe yaradı | İzinli 180° yüz videosu, net ve eşit ışık; kimlik ile kıyafet/hareket referansını ayır; riskli çekimde baş bölgesini maskele | Yüz çekim boyunca aynı, kıyafet ve performans korunmuş |
| POS-01 Konum/ölçek | 03:18–04:29, 04:45–05:24: yaratık yanlış yerde, fazla keskin; işaretli kare ve ölçek/bulanıklık referansı | Yerleştirilecek alan, uzaklık, bakış yönü ve komşu nesne ölçeğini ilk karede göster | Perspektif, örtüşme, gölge ve alan derinliği uyumlu |
| ID-02 Yeniden kullanım | 05:26–05:42, 08:05–08:16: bulanıklaştırma tekrar kullanıldı; başka çekimde gerekmemişti | Önce basit kimlik referansını dene; riskli yüz değişiminde kanıtlı maskeyi uygula; her çekimi aynı yöntemle zorlama | Kimlik kayması yok; gereksiz dönüşüm yok |
| MOT-01 Yörünge | 05:44–07:02: hızlı nesnenin yolu ve yaratık konumu hatalı; kaba hareket önizlemesi, işaretli kare ve yerleşim görseli | Başlangıç/bitiş, yön ve örtüşme noktalarını işaretle; kaba blocking hazırla; modelin gerçek giriş sürelerini kontrol et | Nesne doğru yönde, çevreyle geometrik tutarlı |
| FX-01 Etkileşim | 07:08–07:23: görsel darbe, küçük kabuk parçaları ve titreşim ile sahne inandırıcı oldu | Temasın zamanı, yerel çevre tepkisi ve sönümlenmesini görsel olarak tanımla | Etki yalnız temas noktasında; tepki zamanlaması doğru |
| DIR-01 Reaksiyon | 07:30–07:53: yanlış tarafa baktı; iki daireyle durma ve bakma noktası belirtildi | Ekran solu/sağı ve hareket sırasını netleştir; işaretli kareyi planlama referansı olarak kullan | Önce hedef A, sonra B; yön sürekliliği |
| MOT-02 Ağırlık | 08:19–09:05: bacaklar koşuyor ama gövde sabit ve yavaş; devekuşu hareket referansı | Gerçek hareket örneğini incele; ayak temas/itiş, ağırlık aktarımı, gövde salınımı, baş/kuyruk gecikmesi | Ayak kayması yok; gövde adımla tepki veriyor |
| MOT-03 Performans | 09:20–09:44: anlatıcı hareketi sıralı tanımladı | Karmaşık performansı zaman sıralı, az sayıda eylem birimine böl; gereksiz eşzamanlı hareket yok | Eylem sırası ve obje sürekliliği |
| MOT-04 Hız/zemin | 09:51–11:47: fazla yumuşak koşu; hareket/anatomi kuralları ve zemin etkileşimi eklendi; aşırı çevre yıkımı olan aday elendi | Ağırlık, hedefe ulaşma süresi ve sınırlı zemin tepkisi yaz; kısa aksiyon bölümünü kurguya göre planla | Temas inandırıcı, çevre tepkisi ölçülü, hedef zaman tutuyor |
| ID-03 Dublör | 11:53–12:37: kimlik ve açı kayması; sade manken başı, ardından kimlik ve başlangıç karesi | Basit maskeyle düzelmeyen izinli yüz değişiminde nötr dublör; sadece başı değiştir, gövde/kıyafet/hareketi sabitle | Aynı kadraj, kimlik, gövde ve hareket |
| CUT-01 Kurgu | 09:09–09:15: yüz görünmeyen çekim aynen kullanıldı; 12:43–12:48: renk/ses birleştirildi | Değişiklik gerekmiyorsa kaynak çekimi koru; shot list'te reuse işaretle | Gereksiz render yok; komşu çekim renk, ses ve yön tutarlı |
| FX-02 Süreklilik | 13:40–14:15: anlatıcı geleneksel versiyonda efekt öncesi yaratığın kaybolduğunu fark etti | Efekt öncesi/temas/sonrası kareleri ayrı kontrol et | Nesne sebepsiz kaybolmuyor; efekt sürekliliği |
| ENG-01 Motor tercihi | 14:18–14:49: uzman hassas animasyonda geleneksel VFX'i tercih etti | Tam kontrol gereken hareketi Blender/VFX, belirsiz keşfi üretken model veya hibrit olarak planla | Kriteri karşılamayan modeli körlemesine yeniden çalıştırma |

## Genelleştirme

Ürün reklamı: REF-01 ve MAT-01 ile ürün geometrisini/marka detayını koru; POS-01 ile perspektif, MOT-01 ile kamera/obje yolunu yönet. İnsan anlatımı: ID-01/03 yalnız izinli referanslarda; DIR-01 bakış ve performans. Mimari/3D: POS-01, MOT-01, ENG-01; ölçü ve hassasiyet gerekiyorsa deterministik 3D. Her öneri yeni projede test edilmeli.
