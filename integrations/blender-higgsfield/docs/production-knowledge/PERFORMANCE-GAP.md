# Performance gap — ince oyunculuk ve fiziksel etkileşim

**VAKA / ÖNERİ**. [Passport Crush](CASE-PASSPORT-CRUSH.md) 25:03–26:57: basit görünen tutamaç gag'inde el/obje durumu, tepki ve duraksama birlikte tutmadı. Gri proxy ince jesti taşımadı; detaylı proxy asıl karakter tasarımını bastırdı. Ekip bu çekimi o sekansa dahil edemedi. Çözüm önerileri aşağıda; kendi testimiz değil.

## Risk sınıflandırması

Düşük: tek özne, tek açık hareket, sabit kamera. Orta: takip, örtüşme, ortam tepkisi. Yüksek: birden çok etkileşim, küçük el/nesne temasları, nesnenin açılıp/kırılıp değişmesi, mimik ve bakış, doğru replik/dudak, kritik mikro-zamanlama. Büyük aksiyon otomatik olarak daha zor demek değildir.

## Performans kartı

Karakter hedefi + engel + alt metin + görülür eylem + bakış hedefi + reaksiyon/hold + başlangıç/bitiş durumu. Prop state: attached → detached → held; durumları shot ve zamanla eşleştir. Modelden içsel duyguyu değil görülebilen davranışı iste. Kamera tepkiyi gerçekten gösteriyor mu? Bir klibe çok beat yükleme.

## Düzeltme sırası

1. Tek ana değişken: önce referans çelişkisi, kadraj ve hareket sırası.
2. Özne/nesne ayrımı okunmuyorsa hareket referansını sadeleştir ama gerekli temas/pozları görünür yap; performans modelinde referans desteğini doğrula.
3. Çekimi ana eylem + reaction + insert gibi parçalara böl, match-on-action ve prop state'i koru.
4. Kesin el/mimik/ürün/geometri için rig, keyframe, 2D animasyon, gerçek çekim veya kompozit; yalnız gereken kısmı AI ile üret.
5. Gag veya shot öyküye zarar vermeden değiştirilebiliyorsa alternatif öner; önemli anlatı değişikliğinde kullanıcı onayı.
6. Aynı hipotezle en çok iki başarısız adaydan sonra dur (daha düşük bütçe öncelikli), hata/kanıt kaydet. Yeni hipotez ve maliyet onayı olmadan tekrar üretme.

Kabul: gözlemlenebilir tepki, duraksama, eylem sırası, nesne durumu, parmak/temas, kimlik ve kadraj. Kritik FAIL varsa final yok. [Öğrenim kaydı](LEARNING-LOG.md).
