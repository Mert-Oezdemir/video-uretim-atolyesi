# Creative Technique Atlas / Görsel ve İşitsel Teknikler Atlası

**v0.1.0 · 666 terim · 22 kategori · EN/TR · yapay zekâ ajanları için taşınabilir veri modülü.**

Çizim ve illüstrasyon, animasyon, kamera, sinematografi, renk, ışık, kurgu, VFX, ses, müzik ve üretim tekniklerini ayrı eksenlerde tanımlayan, modelden bağımsız başlangıç kütüphanesi. Bu klasör tek başına başka bir projeye kopyalanabilir. Mevcut Video Üretim Atölyesi çalışma akışına otomatik müdahale etmez.

**Kapsam notu:** Bu bir ilk sürümdür; evrensel ve eksiksiz bir sanat/film terimleri listesi yoktur. 666 kaydın tamamı için uzman doğrulaması veya birebir görsel/ses varlığı yapılmamıştır. Kategori kaynakları ve terim bazlı arama bağlantıları ayrı işaretlidir. İngilizce kısa açıklamalar özgün çalışma tanımları, Türkçe adlar pratik karşılıklardır; kesin çeviri standardı değildir.

## Dosyalar

| Dosya | Kullanım |
|---|---|
| [catalog.json](catalog.json) | Ana makine-okunabilir sözlük, kaynak kayıtları ve terim bağlantıları |
| [catalog.schema.json](catalog.schema.json) | JSON Schema (Draft 2020-12) |
| [scene.schema.json](scene.schema.json) | Projeler arası sahne tanım şeması |
| [atlas.mjs](atlas.mjs) | Arama, veri kontrolü ve sahne derleme fonksiyonları |
| [cli.mjs](cli.mjs) | JSON veya JSONL çıktısı üreten CLI |
| [test.mjs](test.mjs) | Node.js testleri |
| [SKILL.md](SKILL.md) | Kod ajanlarına taşınabilir çalışma talimatı |
| [REFERENCES.md](REFERENCES.md) | Kurumsal eğitim, görsel ve ses referans kaynakları |
| [reference-assets.json](reference-assets.json) | Seçilmiş doğrudan örnek medya sayfaları ve hak durumu |
| [examples/scenes.json](examples/scenes.json) | Dört örnek sahne |
| [examples/compiled-scenes.json](examples/compiled-scenes.json) | Örnek derlenmiş prompt ve plan çıktıları |

## Hazır prompt kütüphanesi

[Prompt kütüphanesi](prompts/README.md): 666 tekil teknik promptu, 20 stil paketi ve 17 ajan çalışma promptu. Görsel, hareket, ses, kurgu ve negatif promptlar ayrı; CLI ile değişkenler doldurulabilir. Model/medya render testleri yapılmamıştır.

## Kapsam

| Kategori | Terim |
|---|---:|
| Sanat akımları (`art_movement`) | 35 |
| Dünya sanat gelenekleri (`world_tradition`) | 16 |
| İllüstrasyon ve çizgi roman tarzları (`illustration_style`) | 55 |
| Çizim malzemesi ve üretim teknikleri (`medium`) | 29 |
| Çizgi, yüzey ve doku (`line_texture`) | 25 |
| Karakter ve şekil dili (`character_design`) | 18 |
| Gölgelendirme ve render (`shading_render`) | 18 |
| Animasyon üretim yöntemleri (`animation_method`) | 30 |
| Animasyonun 12 ilkesi ve hareket ayrıntıları (`animation_principle`) | 20 |
| Kompozisyon ve perspektif (`composition`) | 27 |
| Kamera plan ölçekleri ve kadraj (`shot_size`) | 27 |
| Kamera açıları (`camera_angle`) | 14 |
| Kamera hareketleri ve taşıma (`camera_movement`) | 33 |
| Optik, odak ve pozlama (`lens_focus`) | 31 |
| Işık ve atmosfer (`lighting`) | 37 |
| Renk ve renk derecelendirme (`color`) | 35 |
| Kurgu ve zaman (`editing`) | 49 |
| Görsel efekt ve kompozitleme (`vfx`) | 33 |
| Ses anlatımı ve ses tasarımı (`sound_story`) | 28 |
| Müzik ve ritim (`music`) | 17 |
| Ses kaydı, işleme ve miks (`audio_record_mix`) | 44 |
| Üretim, format ve erişilebilirlik (`production_delivery`) | 45 |
| **Toplam** | **666** |

## Hızlı kullanım

Node.js 20+ önerilir, üçüncü taraf paket veya API anahtarı gerekmez. Depoyu klonladıktan sonra:

```bash
cd integrations/creative-technique-atlas
node cli.mjs validate
node cli.mjs categories
node cli.mjs search "yakın plan" shot_size 10
node cli.mjs search "Dolly Zoom" camera_movement 5
node cli.mjs get camera_movement.dolly-zoom
node cli.mjs compile examples/scenes.json
node cli.mjs jsonl > atlas.jsonl
node test.mjs
```

## Başka projeye entegrasyon

Klasörü kopyalayın ya da Git üzerinden alın. JSON kataloğu doğrudan Python, TypeScript, RAG, vektör veritabanı, MCP aracı veya bir ajan tarafından okunabilir. CLI ile JSONL dışa aktarımı, tek terim sorgusu ve sahne planı üretilebilir.

```js
import fs from 'node:fs';
import { search, compile } from './creative-technique-atlas/atlas.mjs';
const catalog = JSON.parse(fs.readFileSync('./creative-technique-atlas/catalog.json','utf8'));
const candidates = search(catalog, 'noir', 'illustration_style', 5);
const shot = {
  scene_id: 'scene-01',
  subject: 'A fictional detective in a rain-soaked street',
  action: 'Looks toward a lit window',
  duration_seconds: 5,
  aspect_ratio: '9:16',
  visual_ids: ['illustration_style.noir-illustration','lighting.low-key-lighting','shot_size.close-up'],
  motion_ids: ['camera_movement.dolly-in'],
  audio_ids: ['sound_story.ambience'],
  editing_ids: ['editing.hard-cut'],
  emotion_intent: 'Suspense'
};
console.log(compile(catalog, shot));
```

Derleyici görsel prompt, hareket promptu, ses planı, kurgu planı, teknik ID listesi, kaynak kayıtları ve uyarılar döndürür. **Video, görsel veya ses render etmez.** Üretim aracının kabul ettiği gerçek parametreler ayrı bir adaptörle eşleştirilmelidir. Claude Code, Codex, Gemini veya başka bir ajan aynı JSON yapısını kullanabilir; belirli bir ürünle çalışması test edilmemiştir.

## Sanat yönetimi yöntemi

1. Hikâyenin amaçlanan duygusu, anlatıcı, izleyici ve süreyi tanımla.
2. Çizim tarzı ile çizgi, doku, şekil, gölge ve renk tekniklerini ayrı seç.
3. Her sahne için kadraj, açı, kamera hareketi, ışık ve odak seç.
4. Ses perspektifi, ambiyans, Foley, müzik ve konuşma gereksinimlerini ayrı planla.
5. Kurgu ve geçişleri sahne bağlantılarına göre seç.
6. Karakter, kostüm, renk ve mekân devamlılığını sabitle.
7. Referansları kaynaklarından incele; hakları bilinmeyen varlıkları üretime gönderme.
8. Hedef araç desteklerini ve sonuçları denetle. Duygusal çağrışımlar öneridir, garanti değildir.

Örnekler: sinematik dokulu 2B gerilim, suluboya nostalji, noir gizem, bilimsel vektör anlatım. Tek bir sanatçının veya kanalın özgün tasarımını kopyalamak yerine tanımlanabilir genel görsel bileşenler kullanılır.

## Veri ve doğrulama politikası

- `id` kalıcı kimliktir; ad veya çeviri değişirse kimliği koruyun.
- `kind` ve `category` ayrımı sanat akımı, araç, yöntem, efekt ve teknikleri birbirine karıştırmamayı sağlar; bazı etiketler birden fazla kategoriye anlamlı biçimde girebilir.
- `terminology_status` bir çalışma sınıflandırmasıdır; betimleyici etiketler resmî sanat akımı olarak sunulmaz.
- `source_scope` kategori temelli kaynakları tek tek doğrulanmış terimlerden ayırır.
- `reference_links` terim adına göre oluşturulan keşif bağlantılarıdır. Sonuçlar otomatik incelenmedi; doğrudan medya dosyası değildir.
- `reference-assets.json` seçilmiş gerçek kaynak sayfalarını, yaratıcıyı ve sayfada belirtilen hak durumunu içerir; medya dosyaları depoya alınmadı. Lisansın güncelliğini ve ek hakları kullanımdan önce kontrol edin.
- Katalog ve örnek sahneler JS doğrulamasıyla kontrol edildi; Node CLI ve test dosyasının hedef bilgisayarda çalıştırılması ayrıca gerekir. JSON Schema doğrulaması ve tüm bağlantıların HTTP erişilebilirliği ayrıca test edilmelidir.

## Geliştirme planı

Terim düzeyinde uzman referansları, eş anlamlılar, daha fazla dünya sanat geleneği ve uzmanlık alanı, doğrudan lisanslı örnek kare/ses/klipler, duygu ve tür eşleştirmeleri, araç bazlı parametre adaptörleri, katalog sürümleme ve otomatik bağlantı kontrolleri. Her genişletmede benzersiz kimlikleri koruyun ve testleri çalıştırın.
