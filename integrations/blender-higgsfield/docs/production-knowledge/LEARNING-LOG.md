# Deneyim kayıt sistemi

Bu dosya bir kayıt şablonu ve örnek vaka içerir. Kendi üretiminde gerçekleşmemiş testleri doğrulanmış olarak işaretleme. Üretim loglarını önce yerel iş klasöründe tut; yalnız anonim ve hakları uygun dersleri bu public repoya ekle.

## Kayıt şablonu (her deneme için)

```yaml
lesson_id: ""
date: ""
project_alias: ""
shot_id: ""
category: ""  # identity / placement / texture / motion / camera / effects / editing / cost
pattern_ids: []
evidence: "VAKA | ÖNERİ | DOĞRULANDI"
model_and_version: ""
tool_and_version: ""
reference_roles: []
prompt_version: ""
settings: {}
expected: ""
observed: ""
cause_hypothesis: ""
single_change: ""
result: "PASS | FAIL | BLOCKED | NOT_VERIFIED"
acceptance_evidence: "" # yerel çıktı / kare karşılaştırması / inceleme notu
credits_approved: null
credits_used: null
reusable_rule: ""
limitations: ""
source_url: ""
```

## İlk vaka kaydı — kaynak deneyimi, kendi render'ımız değil

- **HF-VFX-003 / MOT-02:** Gövde, koşan bacaklara tepki vermiyordu. Anlatıcı gerçek devekuşu hareketini inceleyerek ayak itişi, gövde ve kuyruk davranışını prompta ekledi; kendi değerlendirmesinde iyileşme gördü. Kaynak: [08:19–09:05](https://youtu.be/X7Uw_cWBpzs?t=499). Kanıt: VAKA; kendi testimiz NOT_VERIFIED. Kural: ayak basışı/itiş ve ağırlık aktarımını ayrı kontrol et. Kredi sayısı bilinmiyor.
- **HF-VFX-004 / POS-01:** Uzak yaratığın konumu/odak uyumsuzluğu; işaretli kare ve derinliğe uygun referans kullanıldı. Kaynak: [03:18–04:29](https://youtu.be/X7Uw_cWBpzs?t=198). Kanıt: VAKA; kendi testimiz NOT_VERIFIED. Kural: ölçek/odak rehberi olmadan riskli kompozisyon üretimine geçme.
- **HF-VFX-005 / ID-03:** Kimlik ve kadraj tutarlılığı için sade dublör ve başlangıç karesi kullanıldı. Kaynak: [11:53–12:37](https://youtu.be/X7Uw_cWBpzs?t=713). Kanıt: VAKA; kendi testimiz NOT_VERIFIED. Kural: karmaşık kimlik değişiminde basit maske yeterli değilse nötr dublör ve kompozisyon referansı değerlendir.

## Animals vaka kayıtları — kendi render'ımız değil

Kaynak: kullanıcı tarafından verilen Animals transkripti; [zaman kodları ve ayrıntı](CASE-ANIMALS.md). Tüm kayıtlar VAKA, kendi testimiz NOT_VERIFIED; kredi toplamı bilinmiyor, kaynak URL'si verilmedi.

- **HF-AN-001 / AN-ACT-01:** 07:46–09:24. Anlatıcı ikna amacı, bakış ve duraksamayı tanımlayıp sonra sesi seçti. Kural: önce gözlemlenebilir performans, sonra ses uyumu.
- **HF-AN-002 / AN-GEO-01:** 11:56–12:45. Kapı engeli işe yaramayınca göğüs hizasında kalas eklendi. Kural: eylemin başarısını fiziksel kabul testiyle doğrula.
- **HF-AN-003 / AN-COST-01, AN-SWAP-01:** 07:25–07:43, 09:33–10:26, 15:23–15:42. Düşük çözünürlük ve swap ile aday seçimi. Kural: sağlayıcı desteği, açık maliyet izni ve küçük kapsamlı test; iyi adayı sakla.
- **HF-AN-004 / AN-CAM-01, AN-CUT-01:** 13:30–15:23. Tepkilerin görünmesi için kamera değişti; röportaj ile yaşanan olay karşılaştırıldı, final ortam sesiyle bırakıldı. Kural: kadraj, kurgu ve sesin anlatı hedefini test et.

## Yeni dersleri kalıcı hale getirme

1. Belirtiyi kanıtla; olası nedeni hipotez olarak yaz.
2. Tek değişkenli düzeltme ve kabul testi öner.
3. Kullanıcı onayıyla ve bütçe içinde test edildiyse sonucu/kanıtı kaydet.
4. Tekrar işe yarayan ve genellenebilir kuralı FAILURE-PATTERNS tablosuna yeni ID ile ekle; aksi halde vaka/öneri statüsünde tut.
5. Yeni üretim başında ilgili ID'leri shot planına bağla. Eski kuralları çelişkili yeni kanıtla güncelle; önceki gözlemleri silme.

## Passport Crush — kaynak vaka kayıtları (2026-12-04)

Kaynak [vaka](CASE-PASSPORT-CRUSH.md) / [video](https://www.youtube.com/watch?v=reFzEtCG_m8). Tümü VAKA / NOT_VERIFIED, kredi sayısı bilinmiyor; yerel test yapılmadı.

- HF-PC-001 / PC-STYLE-01, PC-TEX-01: 10:24–14:31. Erken testler ışık/doku seçimini değiştirdi; hareket halinde asset kombinasyonunu değerlendir.
- HF-PC-002 / PC-REF-01: 22:02–22:48. Karakter referansları eklenince istenmeyen yolcular kayboldu; gerekli özne listesini ve rolleri kilitle.
- HF-PC-003 / PC-PREVIS-01: 22:48–23:35. Kamera geri çekilince proxy okunaklı oldu; bağlam ve temas noktası görünür olmalı.
- HF-PC-004 / PC-LOCK-01: 23:35–24:49. Kamera referansı ile karakter sheet çelişkisi elle düzeltildi; tüm aktif referansları çapraz kontrol et.
- HF-PC-005 / PC-ACT-01, PC-PROXY-01: 25:03–26:57. İnce oyunculuk ve prop state çözülmedi; split shot veya geleneksel kontrol yeni hipotezdir, kanıtlanmış çözüm değil.
