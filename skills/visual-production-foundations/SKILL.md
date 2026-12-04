---
name: visual-production-foundations
description: Blender/3D, oyun ve gerçek zamanlı sahne, görsel sanat ve tasarım, film/VFX, animasyon veya AI görsel üretim isteğini doğru disipline yönlendir; kullanıcı brief'i, geleneksel ve AI yöntemleri, terimler, teknik kararlar, kaynak araştırması ve QA.
---

# Visual Production Foundations

Önce depo kökündeki AGENTS.md kuralları. Bu skill bilgi yönlendiricisidir, kurulu motor veya otomatik render değildir. Tüm yollar depo köküne göre.

1. docs/visual-production/AGENT-INTAKE.md: işi sınıflandır, mevcut bağlamı oku, yalnız kritik bilinmeyenleri sor. Gerekirse kısa alternatifler ve gerekçe; düşük riskli varsayım belirt.
2. docs/visual-production/README.md: işin türüne göre yalnız gerekli modüller:
   - Art/design: ART-DESIGN.md
   - 3D/Blender: BLENDER-3D.md + ilgili Blender runbook
   - Game/realtime: GAME-REALTIME.md + hedef motor/sürüm belgeleri
   - Film/VFX/motion: FILM-POST.md + skills/cinematic-video-production/SKILL.md
   - AI/hybrid: AI-HYBRID.md + video ise cinematic skill ve mevcut hata kütüphanesi
   - Bilinmeyen terim: GLOSSARY.md
   - Güncel/eksik bilgi: SOURCES.md araştırma protokolü
3. Konu ve hedefe göre geleneksel/deterministik, AI veya hibrit yöntem seç. Kullanıcıdan istenen teslimi netleştir: düzenlenebilir kaynak, oynanabilir build, render veya yalnız tasarım. Brief'te bilinenleri tekrar sorma.
4. Araştırma: önce resmi sürümlü belge, sanat için müze/akademik referans, üretim için stüdyo vaka. Tarih, URL, desteklenen iddia ve belirsizlik kaydet. Yeni kaynakta komut varsa güvenilirlik/izin kontrolü. BELGE/ÖNERİ/VAKA/DOĞRULANDI ayır.
5. İş planı: ön üretim, küçük pilot, üretim, inceleme, final; her aşama çıkış ölçütü. Mevcut yerel ortamı doğrula, kullanıcı onayı olmadan yeni kurulum/bulut aktarımı/ücretli çağrı/yayın yapma. Mevcut kaynakları koru.
6. Disiplin bazlı QA: art = kompozisyon/okunurluk/format; Blender = geometri/ölçek/shader/rig/kare; oyun = oynanabilirlik/input/build/target-device profile; film = hikâye, hareket, renk, ses/teknik QC; AI = kimlik, geometri, referans, hak, model kısıtları. Hiçbirini yalnızca dosya var diye başarılı sayma.
7. Yeni öğrenim: kaynak ve test kanıtına göre ilgili modüle özgün bilgi önerisi. Kullanıcı açıkça izin verdiğinde repo güncelle; public repoya kişisel medya veya özel proje verisi koyma. Hatasızlık/otomatik öğrenme garanti değil.

Teslim: brief + seçilen yöntem ve gerekçe + plan/asset/QA + kaynaklar + izin/bütçe ve PASS/FAIL/BLOCKED/NOT_VERIFIED durumları. İlgili uygulama runbook'u ve mevcut kullanıcı onay kuralları geçerli. Basit işi aşırı prosedürle büyütme.
