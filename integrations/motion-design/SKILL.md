---
name: motion-design
description: Plan and produce source-grounded motion graphics, editorial explainers, 2D explainers, launch videos, talking-head overlays, hypermotion ads and architectural previews with the Video Üretim Atölyesi workflow. Use for Higgsfield Marketing Studio, reference-to-video, nine-frame storyboard and HTML design sheets.
---

# Motion Design

Kök AGENTS.md kuralları önceliklidir. Bu dosyayı okuduktan sonra aynı dizindeki AGENT-RUNBOOK.md, PROMPT-PLAYBOOK.md, ACCEPTANCE.md dosyalarını oku. Üretken video gerekiyorsa komşu blender-higgsfield üretim bilgi protokolünü de oku.

1. Amacı, hedef kitleyi, dili, süreyi, oranı, yayın platformunu, kaynakları, varlık haklarını ve bütçeyi belirle. Eksikleri varsayım olarak işaretle. Öncelik: editorial / 2D / konuşmacı grafikleri; görev gerektiriyorsa diğer stiller.
2. Araştırmayı senaryodan ayır; her doğrulanabilir sayı ve iddiaya kaynak ID'si ver. Astroloji/sembolik yorum gibi içerikleri yorum olarak sun, kanıtlanmış fiziksel/medikal gerçek gibi anlatma.
3. Sahne planını örnek JSON sözleşmesine göre yaz, motion_plan.py validate ile kontrol et. Tasarım sayfasını oluştur; 9 gerçek görsel storyboard karesi hazırla, önizlemeyi incelet.
4. Yerel araçları önce keşfet; mevcut HyperFrames, Blender ve atölye araçlarını kullan. Tam metin, sayı, logo ve grafik için deterministik katman seç. Ücretli üretim/haricî medya transferi, hesap yetkisi ve maliyet açıkça onaylanmadan yapılmaz.
5. Onaylı kesimin zamanına göre klip ve katmanları üret. Hata varsa sadece gerekli sahneyi revize et; görev ID'sini kontrol etmeden yeniden ücretli çağrı yapma.
6. ACCEPTANCE.md ile QA; ana atölye önizlemesi, onay, final, paket. Açık yayın talimatı olmadan yayınlama.

Her adımda üretilen gerçek dosya, gözlem, kullanılan araç/model ve kalan engelleri raporla. Bir prompt veya storyboard tamamlanmış video değildir.

## Projeye uyarlama (zorunlu karar adımı)

[AGENT-STARTER-PROMPT.md](AGENT-STARTER-PROMPT.md) yalnız örnek talimattır. Mevcut proje/brief ve kararları incele; uygun yöntem, ek gereksinimler, gerekçe ve alternatifleri belirle. Örnekteki stil öncelikleri genel öneridir; her projede aynı stil veya pilotu uygulama. Kritik bilinmeyenleri kullanıcıya sor; zaten bilinenleri tekrar sorma. Düşük riskli kararları gerekçeli varsayım olarak kaydet. Gerekirse dokuz kareye ilave storyboard kareleri oluştur. Onay kapıları değişmez.

## Dört aşamalı üretim rotası

2D karakter animasyonu, yeni konuşmacı açıları, kodla 3D ürün ve lansman için [STAGED-MOTION-WORKFLOW.md](STAGED-MOTION-WORKFLOW.md) oku. Staged packet doğrulayıcı mevcut plan ve onay kapılarını tamamlar, yerlerine geçmez. Önce varlık/açı/tasarım onayı; yalnız grafik/ses revizyonunda görüntüyü yeniden üretme. Gerçek hareket ve sesi ayrıca incele.
