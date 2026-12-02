# Örnek agent başlangıç komutu — projeye göre uyarlanır

Bu metin **örnektir**, sabit görev listesi, otomatik kurulum komutu veya tüm projelerde uygulanacak zorunlu üretim reçetesi değildir. Codex, Claude Code veya başka bir ajana başlangıç talimatı olarak verilebilir. Proje ihtiyacına göre değiştir; bilinmeyenleri uydurma.

## Kopyalanabilir örnek komut

> GitHub depomu incele ve mevcut yerel değişikliklerimi koruyarak güncel sürümle çalış:
> https://github.com/Mert-Oezdemir/video-uretim-atolyesi
>
> Kök AGENTS.md, integrations/motion-design/SKILL.md, AGENT-RUNBOOK.md, PROMPT-PLAYBOOK.md ve ACCEPTANCE.md dosyalarını oku. İlgili mevcut entegrasyonları da incele.
>
> Bu komut yalnızca bir örnek başlangıçtır. Önce üzerinde çalıştığımız projenin amacını, mevcut dosyalarını, brief'ini, önceki kararlarını, hedef kitlesini, yayın kanalını, görsel dilini ve teslim gereksinimlerini araştır. Kullanıcının zaten verdiği bilgileri tekrar sorma.
>
> Motion Design yöntemlerinden hangilerinin projeye gerçekten katkı sağlayacağını düşün. Mevcut araçları, MCP bağlantılarını, skill'leri, lisansları ve üretim kapasitesini kontrol et. Eksik veya ek gereksinimleri belirle; gerekli, isteğe bağlı ve gereksiz olarak ayır. Nedenlerini ve alternatiflerini açıkla. Sadece bu örnekte geçtiği için yeni araç yükleme veya bütün stilleri uygulama.
>
> Kritik bilgi eksikse, yanlış varsayım sonucu önemli yeniden çalışma, maliyet, hak ihlali veya yanlış teslim doğacaksa kullanıcıya odaklı sorular sor. Geri alınabilir, düşük riskli kararları mevcut proje bilgisine dayanarak kendin ver ve varsayım olarak kaydet. Engellenmeyen yerel planlama ve analiz adımlarını tamamla.
>
> Örnek pilot olarak editorial motion graphics, 2D explainer veya referans tabanlı animasyonu değerlendirebilirsin. Bunlar zorunlu üç çıktı değildir. Projeye daha uygun bir tarz veya karma yöntem varsa onu öner. Gerekirse yeni tasarım, storyboard sayısı, sahne, ses, altyazı, 3D varlık, render ayarı, erişilebilirlik, yerelleştirme veya teslim formatı gereksinimlerini düşün.
>
> Mevcut Python testlerini çalıştır: python -m unittest discover -s tests -p test_motion_design.py -v. İlgili araçların gerçek kapasitesini doğrula. Seçilen yöntem için proje brief'i, kaynak ve varlık listesi, sahne planı, tasarım sayfası, uygun görsel storyboard, promptlar, risk/bütçe planı ve kabul ölçütleri hazırla. Modüldeki dokuz karelik şablon başlangıç örneğidir; proje farklı sayıda kare gerektiriyorsa gerekçesini yaz ve uygun ek kareleri hazırla. Metinsel HTML'yi gerçek görsel storyboard sayma.
>
> Çalışan sistemleri ve mevcut kaynak dosyaları koru. Kullanıcı açıkça yetkilendirmeden ücretli üretim, buluta medya aktarımı, yayınlama, hassas veri paylaşımı veya mevcut yapılandırmada riskli değişiklik yapma. Gerekli onayları mevcut protokole göre al.
>
> Sonuçta gerçek dosya yollarını, çalıştırdığın testleri ve sonuçlarını, doğruladığın araçları, seçtiğin yöntemleri ve nedenlerini, varsayımlarını, ek gereksinimleri ve kalan engelleri raporla. Gerçek render veya bağlantı doğrulanmadıysa bunu açıkça belirt.

## Ajanın karar kaydı

Her proje için yerel iş klasöründe kısa bir karar kaydı tut:

| Alan | Doldurulacak bilgi |
|---|---|
| Proje amacı ve teslim | Kullanıcı hedefi, platform, format, kalite |
| Mevcut kapasite | Gerçekten doğrulanan araçlar ve dosyalar |
| Seçilen yöntem | Kullanılacak stil/araç ve gerekçe |
| Ek gereksinimler | Gereksinim, zorunlu/isteğe bağlı, neden, alternatif |
| Belirsizlikler | Sorulacak kritik sorular veya kaydedilen düşük riskli varsayımlar |
| Onaylar | Ücret, medya aktarımı, tasarım, final, yayın; gerektiği yerde |
| Kanıt | Gerçek dosya, test, önizleme ve doğrulama durumu |

Bu örnek, kök AGENTS.md ve ana atölyenin onay kapılarını değiştirmez. Sadece planı projeye uyarlamak için kullanılır.
