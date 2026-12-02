# Prompt library / Hazır prompt kütüphanesi

Katalogdaki 666 terim için ayrı, kategoriye uygun İngilizce uygulama şablonu; 20 hazır stil paketi; 17 ajan çalışma promptu. Hepsi modelden bağımsızdır. Render kalitesi veya belirli video/görsel model desteği test edilmemiştir.

- [term-prompts.json](term-prompts.json): tüm katalog ID'leri için tekil promptlar (görsel, kamera planı, hareket, renk, VFX, ses, kurgu veya iş akışı).
- [presets.json](presets.json): 20 sanat yönetimi paketi; görsel, hareket, ses, kurgu ve negatif prompt ayrı.
- [workflows.json](workflows.json): entegrasyon, hikâye analizi, yönetmenlik, ses, storyboard/sahne planı, karşılaştırma, kapak, kalite denetimi.
- [prompt-cli.mjs](prompt-cli.mjs): JSON çıktısı, placeholder kontrolü ve şablon doldurma.
- [examples/variables.json](examples/variables.json): örnek stil paketi değişkenleri.
- [prompt-test.mjs](prompt-test.mjs): kapsam, ID ve placeholder testleri.

## Hızlı kullanım

Atlas klasöründen Node.js ile:

```bash
node prompts/prompt-cli.mjs list presets
node prompts/prompt-cli.mjs list workflows
node prompts/prompt-cli.mjs get term camera_movement.dolly-zoom
node prompts/prompt-cli.mjs get workflow integration
node prompts/prompt-cli.mjs render preset cinematic-textured-2d prompts/examples/variables.json
node prompts/prompt-test.mjs
```

Tüm `{{variable}}` alanlarını gerçek sahne bilgileriyle doldurun. Eksik değişkenler varsa render komutu hata verir; eksik alanlar sessizce tahmin edilmez. İstenen negatif promptu ayrı tutun; hedef model desteklemiyorsa kullanmayın. Hazır stil paketlerindeki duygu önerileri yaratıcı tercihlerdir, bilimsel garanti değildir. Katalogdaki her kavram bir görsel stil değildir: kamera ayarı, renk yönetimi, ses ölçümü ve teslim formatı gibi konular ayrı üretim planlarına yönlendirilir.

## Örnek kullanım: sinematik 2B

Görsel ve hareket promptları bağımsız oluşturulur. Bir görsel üretim modeline ses miks planı veya FFmpeg ayarını doğrudan vermek yerine ilgili üretim aracına ayrı aktarın. Stil paketinin ID'lerini scene.schema.json yapısına bağlayın ve süre/özne/eylem alanlarını gerçek senaryodan belirleyin.

Ajanlar önce `workflows.json` içindeki `integration`, ardından `art-director`, `story-to-scenes` ve gerekirse `shorts-master` talimatlarını kullanabilir. Bu promptlar bir modelin kendi kendine doğru uygulama yapacağını garanti etmez; teknik ID'lerini, kaynak ve araç yeteneklerini kontrol edin.
