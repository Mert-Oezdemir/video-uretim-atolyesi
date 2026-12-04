# Passport Crush — hibrit animasyon vaka incelemesi

Kaynak: [How To Animate a Short Film with Blender + Higgsfield](https://www.youtube.com/watch?v=reFzEtCG_m8), kullanıcının paylaştığı 00:00–27:59 transkripti; 2026-12-04. **VAKA / NOT_VERIFIED**: anlatıcının üretim deneyimi, kendi render'ımız değil. Film videonun kaydı sırasında yapım aşamasındadır. Orijinal prompt/skill dosyaları ve kareler bağımsız incelenmedi. Metin özgün uyarlamadır.

## Üretim akışı ve zaman kodları

| Zaman | Vaka | Ajanın uygulayacağı öneri |
|---|---|---|
| 02:34–04:32 | Storyboard, turuncuyla işaretli karmaşık çekimlerde Blender; diğerlerinde doğrudan video. Önce asset tasarımı. | Her shot için DIRECT / PREVIS / TRADITIONAL / REUSE yolu seç; öykü vuruşlarını koru ama planı gerektiğinde revize et. |
| 04:32–09:53 | Stilize 3D karakter, suluboya çevre; alternatif tasarımlar, elle renk/fırça düzeltmesi. | Stil rehberi ve onaylı karakter sayfaları; poz/oran, siluet, kostüm ve aksesuarı ayrı kontrol et. |
| 10:08–11:54 | Suluboya arka plan denemelerinde düz öğle ışığı yerine sıcak geç öğleden sonra ışığı işe yaradı. | Hareketli erken testte renk/ışık/derinlik belirle; bu filmin ışığı genel kural değildir. |
| 11:54–14:31 | Taksinin squash/stretch hareketi 3D testle geliştirildi; ağır boyalı doku hareket halinde kötü göründü, daha temiz 3D yüzey seçildi. | Hareketli nesne/arka plan dokusunu birlikte test et. Yalnız tekrar eden kritik nesnelere sheet üret. |
| 14:31–15:19 | Tekrarlanan kamyon ve efekt tasarımı; literal prompt yanlış görsel üretti, elle doku eklendi. | Belirsiz metafor yerine gözlemlenebilir şekil, hareket ve süre; FX sheet ile stil uyumu. |
| 15:42–16:13, 19:12–20:47 | Gri Blender önizlemesi kamera ve hareketi, resimler görünümü yönlendirdi. | Materyalsiz fakat okunaklı blocking, zamanlama, kamera; ayrı tasarım ve hareket referansları. |
| 16:30–18:56 | Ortak prompt yapısı: bağlam/stil, aktif referanslar, shot vuruşları, kilitler, animasyon ilkeleri; müzik yok/SFX. | Ajan planı kapsamlı, modele gönderilen komut modele uygun olmalı. Referans rollerini çakıştırma. Ses politikasını iş bazında seç. |
| 21:18–22:48 | Erken hareket testleri dokuyu, eksik karakter kaynaklı rastgele yolcuları ve ışığı ortaya çıkardı. | Kritik varlıkları topluca test et; test sonuçlarını görsel kurala dönüştür, yalnız gerçekten test edilenleri doğrulanmış say. |
| 22:48–23:35 | Aşırı yakın gri önizlemede uzamsal bağlam kayboldu; kamera geri çekilince iyileşti. | Hareket referansında çevre, ölçek ve temas noktaları görünür olmalı. |
| 23:35–24:49 | Yeni karakter tasarımı kamerayı değiştirdi; iyi kadraj referansında kulaklık yoktu, çelişkili görsel elle düzeltildi. | Tüm referansları aksesuar/kimlik/kadraj açısından çapraz kontrol et. |
| 25:03–26:57 | Tutamaç gag'inde el, obje durumu ve ince reaksiyon tutmadı. Gri proxy performansı taşımadı; detaylı proxy asıl karakter tasarımını bastırdı. | Performans riski yüksekse shot bölme, rig/keyframe, kompozit, alternatif gag veya geleneksel animasyon; başarısız shot'ı zorunlu kabul etme. |
| 27:14–27:44 | Ekip 18 sahneyi üç günde çalıştığını söylüyor; tam film bütçe/deneme sayısı henüz paylaşılmadı. | Süre/maliyet garantisi çıkarma. |

## Çıkarım: asset-first

Brief → anlatı vuruşları → stil/karakter/prop/mekân/FX tasarımı → storyboard/animatic → erken hareket testleri → onaylı asset sürümleri → çekim yolu seçimi → aday → QA → kurgu. Aşamalar iteratif olabilir. Görsel referans görünümü, video referansı hareket/kamerayı yönlendirir; gerçek model desteği kontrol edilmelidir. Vaka 12 animasyon ilkesinin promptlarda kullanıldığını, ancak hepsinin tutarlı uygulanmadığını belirtir. İlk %20'nin önceliği anlatıcının kendi deneyimidir, evrensel model garantisi değildir.

Ajan rehberleri: [asset-first](ASSET-FIRST-PIPELINE.md), [kamera](CINEMATOGRAPHY.md), [animasyon](ANIMATION-PRINCIPLES.md), [shot planı](SHOT-PLANNING.md), [performans açığı](PERFORMANCE-GAP.md), [renk/sanat yönetimi](COLOR-ART-DIRECTION.md), [tür seçimi](CREATIVE-DECISIONS.md). Riskler PC-* olarak [hata kütüphanesinde](FAILURE-PATTERNS.md).
