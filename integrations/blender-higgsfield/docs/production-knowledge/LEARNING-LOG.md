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

## Yeni dersleri kalıcı hale getirme

1. Belirtiyi kanıtla; olası nedeni hipotez olarak yaz.
2. Tek değişkenli düzeltme ve kabul testi öner.
3. Kullanıcı onayıyla ve bütçe içinde test edildiyse sonucu/kanıtı kaydet.
4. Tekrar işe yarayan ve genellenebilir kuralı FAILURE-PATTERNS tablosuna yeni ID ile ekle; aksi halde vaka/öneri statüsünde tut.
5. Yeni üretim başında ilgili ID'leri shot planına bağla. Eski kuralları çelişkili yeni kanıtla güncelle; önceki gözlemleri silme.
