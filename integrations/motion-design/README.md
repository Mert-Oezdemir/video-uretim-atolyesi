# Motion Design — ajan üretim modülü

Video Üretim Atölyesi için isteğe bağlı, sağlayıcıdan bağımsız ön üretim ve kalite katmanı. Mevcut kurgu, Blender/Higgsfield, kamera hareketi ve HyperFrames modüllerinin yerine geçmez. Yeni MCP sunucusu, API anahtarı veya ücretli bağımlılık eklemez.

## Hızlı başlangıç (repo kökünden, Python 3.10+)

```powershell
python integrations/motion-design/motion_plan.py validate integrations/motion-design/examples/editorial.json
python -m atolye init jobs/motion-pilot
python integrations/motion-design/motion_plan.py sheet integrations/motion-design/examples/editorial.json jobs/motion-pilot/motion/design-sheet.html
python -m unittest discover -s tests -p test_motion_design.py -v
```

HTML dosyasını tarayıcıda aç. Bu, çevrimdışı **metinsel dokuz kare tasarım taslağıdır**, üretilmiş görsel/video değildir. Ajan gerçek görsel önizlemeleri ayrı üretir. HTML mevcut dosyanın üzerine yazmaz. Örnek veriler sentetiktir, yayın metni değildir.

## Ajan giriş noktası

[SKILL.md](SKILL.md) → [AGENT-RUNBOOK.md](AGENT-RUNBOOK.md) → [PROMPT-PLAYBOOK.md](PROMPT-PLAYBOOK.md) → [ACCEPTANCE.md](ACCEPTANCE.md). [Kaynaklar ve sınırlar](SOURCES.md).

Claude Code ve Codex için proje içi skill yönlendirmeleri bulunur. Diğer ajanlar SKILL.md dosyasını doğrudan okuyabilir. Araçları çalışma anında keşfet; tanımlı ama bağlı olmayan MCP'yi çalışıyor sayma.

| Tür | Uygun kullanım | Öncelikli yerel rota |
|---|---|---|
| launch | uygulama / SaaS tanıtımı | gerçek ekran kaydı + tipografi |
| talking_head | anlatıcı, eğitim, yorum | Cap/OBS + HyperFrames |
| hypermotion | ürün, tanıtım, görsel metafor | Blender veya katmanlı grafik |
| real_estate | mimari ve mekan | Blender / Canvas, doğrulanmış planlar |
| explainer_2d | süreç, kavram, eğitim | SVG / HyperFrames |
| editorial | veri, tarih, sembol, belgesel | kaynaklı grafik ve tipografi |

Sadece fotogerçek hareket veya stil için bulut gerekirse mevcut Higgsfield rehberini kullan. Resmî Marketing Studio web şablonları ile MCP'deki mevcut presetler aynı kapsamda olmayabilir. Altı stil birer **tasarım sınıfıdır**, altı doğrulanmış API adı değildir.

## Yerel iş dosyaları

```
jobs/<job>/
  brief.md
  raw/                        # değişmez
  transcript/                 # final.json ve final.srt onaylı kurguya göre
  motion/
    plan.candidate.json
    design-sheet.html
    storyboard/               # gerçek 9 kare görsel önizleme
    approvals.md
    generation-log.jsonl
    qa.md
  graphics/                   # render edilmiş katmanlar + overlays.json
  outputs/                    # ana atölye preview / final / publish
```

Örnek JSON'u iş klasörüne kopyala ve ajanla doldur. Plan doğrulayıcısı biçim, zaman çizelgesi, kaynak/asset referansları ve bütçe taslağını kontrol eder; gerçeklik, lisans, medya varlığı ve kullanıcı onayı ayrıca kontrol edilir. Dokuz kare HTML'nin metinsel seçimi zaman çizelgesinde eşit aralıklı örneklemedir; gerçek storyboard için 9 görsel oluştur ve hareket başlangıç/bitişini ayrıca değerlendir.

Bu modül yeni bir ücretli render motoru değildir. Yerel atölye araçlarıyla veya kullanıcı onaylı bulut aracından alınan kliplerle uygulanır. Hiçbir otomatik yayın/ücretli çağrı içermez.

## Örnek agent komutu ve projeye uyarlama

[AGENT-STARTER-PROMPT.md](AGENT-STARTER-PROMPT.md) kopyalanabilir örnek başlangıç komutunu ve proje karar kaydı şablonunu içerir. Örnek pilot, araç ve storyboard kapsamı sabit gereksinim değildir. Ajan önce projeyi inceler, ek ihtiyaçları düşünür, önemli belirsizlikleri sorar ve düşük riskli varsayımları kaydeder. Gereksiz kurulum yapmaz; mevcut onay kapıları geçerlidir.

## Dört rota: varlık → görüntü → grafik → ses

[Fable 5.2 vaka uyarlaması](STAGED-MOTION-WORKFLOW.md) ve `staged_motion.py` dört üretim yoluna göre aşama sırası, kredi tavanı, görüntü kilidi ve kare numaralı ses işaretleri kontrolü ekler. `python -m unittest discover -s tests -p test_staged_motion.py -v` ile offline testleri çalıştır. Yeni render motoru veya canlı sağlayıcı entegrasyonu değildir.
