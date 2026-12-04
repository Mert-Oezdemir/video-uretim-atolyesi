# Senaryo, storyboard, mockup, animatic ve shot tasarımı

**ÖNERİ / BELGE**. Bunlar farklı teslimlerdir; yazılı taslak gerçek görsel veya oynatılabilir video değildir.

| Teslim | Yanıtladığı soru | İçerik |
|---|---|---|
| Brief / treatment | Ne anlatıyoruz, kime, neden? | Amaç, tema, süre, tür, ton, seyirci |
| Senaryo / beat sheet | Hangi olay hangi sırada? | Eylem, diyalog, tepki, değişim |
| Moodboard | Dünya nasıl hissettirmeli? | Kaynaklı renk, doku, ışık, şekil, tipografi referansları |
| Style frame / look dev | Final görseli nasıl görünebilir? | Temsili tek kare, onaylı stil, karakter/ürün |
| Mockup / design sheet | Tasarım gerçek kullanım alanında nasıl durur? | Örn. 9:16 ekran, altyazı/başlık yerleşimi, ambalaj, cihaz ekranı, ölçü/oran; işlevsel ürün değil |
| Storyboard | Seyirci sırayla ne görecek? | Numaralı görsel paneller, shot ölçeği/açısı, hareket okları, eylem, süre, ses notu |
| Shot list | Ne üretilecek ve hangi yöntemle? | ID, süre, başlangıç/bitiş, lens, referans, motor, risk, kabul |
| Animatic | Kurgu ve süre çalışıyor mu? | Storyboard karelerinin zaman çizelgesi + geçici ses; hareketli önizleme |
| 3D previs/blocking | Kamera/hareket fiziksel olarak nasıl çalışacak? | Kaba geometri, kamera yolu, zaman, temas, proxy |
| Final | Onaylı görüntü/ses teslimi | Render, montaj, renk, ses, altyazı, QA |

## İş akışı

1. Senaryoyu sahne ve anlatı beat'lerine böl. Sahne tek mekân/olay birimi, shot iki kesim arası görüntü, beat anlamlı eylem/tepki. Her shot “seyirci burada ne öğreniyor/hissediyor?” sorusunu yanıtlasın.
2. Öykü sırasını wide/medium/close/insert/reaksiyon kombinasyonuyla kur. Eksen, bakış, hareket yönü, baş/nesne konumu ve eşleşme kaydı. [Kamera rehberi](CINEMATOGRAPHY.md).
3. Storyboard panelinde shot ID, kare oranı, süre, kamera/oklar, hareket sırası, ses/diyalog, renk/ışık, kesim/transition, referanslar. Gerekirse bir shot için başlangıç ve bitiş paneli. 3x3 düzen sadece sunum formatı, 9 panel zorunlu değil.
4. Mockup: hedef oran/çözünürlük, grid/hiyerarşi, tipografi, gerçek içerik uzunluğu, küçük ekran, güvenli alan, kontrast, marka ve haklar. Tasarımın bir ürün veya uygulamanın gerçek işlevini kanıtlamadığını belirt.
5. Animatic: her panelin süresini gerçek narration/müzik/efektle test et. Toplam shot sürelerini hesapla; geçiş örtüşmelerini hesaba kat. Geçici ses/fon işaretle. Ritmi onayla; pahalı üretime geçmeden sorunları düzelt.
6. PREVIS seçilen shot'ta kaba proxy ile kamera, başlangıç/bitiş, görünür temas noktası, coğrafya ve zamanlamayı test et. Aşırı yakın gri geometri okunmuyorsa kamerayı geri al. Detaylı proxy tasarımı bastırıyorsa rolü veya yöntemi değiştir.
7. Model girdisi: çizim okları/etiketler finalde görünmemeli; temiz görüntüyü ayır. Her aktif referansı ID ve rol ile belirt. [Asset manifesti](ASSET-FIRST-PIPELINE.md).
8. Shot'a başlangıç/ana eylem/tepki/bitiş için saniye veya frame aralığı; süre modelin gerçek limitiyle uyumlu. İyi sonuçları sakla, kullanıcı onayı/bütçe ve tek değişkenli revizyon.

## Örnek: 12 saniye düşünsel anlatı (özgün metinsel storyboard, gerçek kare değil)

| ID / süre | Panel / kamera | Ses ve amaç | Yöntem / kabul |
|---|---|---|---|
| S01 0–3s | WS, karanlık oda, sabit göz hizası | Tek anlatıcı cümlesi, ortam | Yerel 2D/3D; oda ve yalnız figür okunur |
| S02 3–6s | CU, masadaki defter/kalem, yavaş push-in | İç ses; dikkat odağı | Blender veya still-motion; defter şekli korunur |
| S03 6–9s | MCU, karakter pencereye bakar, kısa hold | Duraksama ve hafif ortam sesi | AI/rig, oyunculuk riskli; bakış/kimlik korunur |
| S04 9–12s | WS, pencere ışığı, sabit kamera | Ana fikrin sonucu | Yerel render; ışık geçişi ve önceki mekânla uyum |

Süreler örnektir. Kullanıcı sesi varsa gerçek süreye göre yeniden hesapla. [Shot şablonu](../../../../skills/cinematic-video-production/shot-template.yaml), [QA](../../../../skills/cinematic-video-production/quality-checklist.md).

Kaynaklar (2026-12-04): [Adobe video production](https://www.adobe.com/creativecloud/video/production.html), [shooting scripts](https://www.adobe.com/creativecloud/video/discover/shooting-script.html), [animation storyboarding](https://www.adobe.com/uk/products/firefly/discover/animation-storyboarding.html). Örnekler ve mockup kararları özgün öneridir.
