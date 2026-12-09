# 07 — Kararlar

Kural seti sürüm 1.3 · 2026-12-09

Bu dosyanın tek amacı: **ekibin verdiği ve vermesi gereken tasarım kararlarını** tek yerde tutmak.
Bir tasarım seçimi yapmadan önce buraya bak. "Verildi" durumundaki bir kararı kod yazarken değiştirme;
"Açık" durumundaki bir kararda geçici değerle çalış ve koda `# SQC-DECISION(K-0xx)` yaz.

Yeni karar eklemek ya da bir kararı değiştirmek: `02_MIMARI_SOZLESMELER.md` bölüm 10.

| No | Karar | Durum | Sahibi | Son tarih |
| --- | --- | --- | --- | --- |
| K-001 | Namespace IRI'si | Verildi (2 Aralık): `http://example.org/schedule#` kalıyor | eylem, arda | — |
| K-002 | Hangi aktiviteler sayılır | Verildi | burak, ardac | — |
| K-003 | Eşikler yalnızca kural dosyalarında | Verildi | burak, ardac | — |
| K-004 | O4'ün ölçüm sorgusu | Verildi (geçici değerle, 8 Aralık 20:00) | arda | — |
| K-005 | Şablon başlıkları ve kabul edilen diğer yazımlar | Verildi (6 Aralık, firmanın onayı): `02` bölüm 6.1'deki başlıklar | aysu, arda | — |
| K-006 | Rapor ve mesaj dili | Verildi (6 Aralık, firmanın onayı): İngilizce | arda | — |
| K-007 | Gerçek programlar | Verildi | arda, mehmet | — |
| K-008 | İki oran modülü | Verildi | burak, ardac | — |
| K-009 | Kural setinin yeri | Verildi | arda | — |
| K-010 | Okuma hatasında davranış | Verildi | aysu, esra | — |
| K-011 | Son teslim 9 Aralık 23:59 | Verildi (6 Aralık, dersin hocası) | arda | — |
| K-012 | Kural dosyası okunamazsa CLI davranışı | Verildi (6 Aralık, mevcut kodun davranışı) | esra, burak | — |

## K-001 — Namespace IRI'si

Verildi (2 Aralık 2026). Adres `http://example.org/schedule#` olarak kalır (`graph/vocabulary.py`, bütün
`.ttl` ve `.rq` dosyaları, `graph/validator.py`'deki sorgu). Eylem 1 Aralık'ta ekip grubunda önerdi; 2 Aralık
21:00'e kadar itiraz gelmedi; PR #42 ile `graph/ARCHITECTURE.md`'ye işlendi. Gerekçe: grafik hiçbir yere
yayımlanmıyor, adres yalnızca bir etiket; değiştirmek 16 dosyayı ve dört üyenin onayını gerektirir, ürüne bir
şey katmaz. `example.org` örnekler için ayrılmış bir alan adı olduğundan "geçici" görünür; gerekçe burada
yazılıdır. Yeni kod adresi `graph.vocabulary.SCHED`'den alır, metin olarak tekrar yazmaz.

## K-002 — Hangi aktiviteler sayılır

Verildi (26 Kasım, PR #2 review'u). Kontrol 1, 5, 6, 7, 8 ve 10: türü Task olan ve durumu Complete olmayan
aktiviteler; Milestone, Level of Effort, Summary ve tamamlanmış aktiviteler sayılmaz. Bağlantı kontrolleri
(2, 3, 4): ardılı yukarıdaki gibi sayılan bir task olan bağlantılar. Kontrol 9: tamamlanmamış işlerin tahmini
tarihleri ve bütün işlerin gerçekleşen tarihleri. Kontrol 11 ve 14 (BEI): Level of Effort ve Summary sayılmaz,
Milestone sayılır. Durum karşılaştırması büyük/küçük harfe duyarsızdır; "Complete" ve "Completed" tamamlanmış sayılır.
Kaynak: DCMA 14 noktalı değerlendirme (Mosaic WP1088, Deltek Acumen açıklamaları).

## K-003 — Eşikler yalnızca kural dosyalarında

Verildi. Bütün eşikler `shapes/*.ttl` dosyalarındadır: oran eşikleri `sched:CheckN` düğümlerinde, kontrol 6
ve 8'in gün sınırı (44) shape'lerin `sh:maxInclusive` değerinde. Python'da eşik sabiti yoktur. Gerekçe: S5 —
planlama mühendisi eşiği kodu açmadan değiştirebilmeli. Firma kendi eşikleri için kural dosyalarının bir
kopyasını kullanır (`python -m cli ... --shapes`).

## K-004 — O4'ün ölçüm sorgusu

Verildi (geçici değerle). Son tarih olan 8 Aralık 20:00'ye kadar itiraz gelmediği için aşağıdaki önerilen sorgu
kesinleşti (K-011'deki kural). Kesinleşirken yönetim yollarına `submission/` eklendi: hocanın Project Submission
sayfası final teslim dosyalarını bu klasöre koyar; bu bir ürün kodu değildir. Ölçüm: 7 Aralık'ta `66f43d1` üzerinde çıktı boş, **O4 = 0**
(`docs/reports/test-report.md`). Sorgunun README'ye eklenmesi Arda Çiftçi'den istendi (ortak dosya).

Kararın ilk metni: Proposal O4'ü "reader/, graph/, shapes/, report/, cli/ ve tests/ dışındaki dosyaları değiştiren commit
sayısı, hedef 0" olarak tanımlıyor. Bu sorgu harfiyen uygulanırsa 28 Kasım'da sonuç zaten **5**'tir: proposal'ın
kendi commit'leri (`proposal/`) bu klasörlerin dışındadır. Work log kayıtları (`proposal/proposal.json`),
Definition of Done'ın istediği CI (`.github/`), README ve bu kural seti de dışarıda kalır. O4'ün amacı ise
kapsam dışı ürün işini (CPM, XER/MPP parser'ı, web arayüzü, veritabanı) engellemektir.

Önerilen ölçüm (geçici olarak kullanılıyor): ürün klasörleri ve aşağıdaki yönetim yolları dışında dosya
değiştiren, merge olmayan commit'lerin sayısı.

```
git log origin/main --oneline --no-merges -- . \
  ':(exclude)reader' ':(exclude)graph' ':(exclude)shapes' ':(exclude)report' ':(exclude)cli' ':(exclude)tests' \
  ':(exclude)proposal' ':(exclude)docs' ':(exclude)AGENTS.md' ':(exclude)README.md' \
  ':(exclude).github' ':(exclude)pyproject.toml' ':(exclude).gitignore' ':(exclude).gitattributes' \n  ':(exclude)submission'
```

Çıktı boşsa O4 = 0. 28 Kasım'da boştur. Yönetim yollarına **ürün kodu** konmaz (`docs/` altında Python dosyası,
`.github/` altında kontrol mantığı yok). Bu listeye yeni bir yol eklemek bu kararın değişmesidir.
Karar verilecek: bu ölçüm finalde proposal'ın "How exactly it is measured" alanına bu hâliyle mi yazılacak.
Arda Özcan sorgunun kesin hâlini ve neden genişletildiğini final proposal'da açıkça yazar; sapma gizlenmez.

## K-005 — Şablon başlıkları ve kabul edilen diğer yazımlar

Verildi (6 Aralık 2026). Firmanın planlama ekibi sorumlusu, ekibin önerisini olduğu gibi onayladı
(`docs/customer/2026-12-06-template-and-language.md`):

- (a) Kesin başlıklar `02` bölüm 6.1'deki 19 başlıktır.
- (b) Kabul edilen diğer yazımlar `reader/template.py`'deki `aliases` listeleridir (P6, MS Project, Türkçe).
  Büyük/küçük harf ve fazla boşluk farkı önemsizdir. Project sayfası iki biçimde okunur.
- (c) Süreler, total float ve lag iş günüdür: `12`, `12d`, `12 days`, `12 gün`, `12 iş günü`; negatif total
  float ve lag kabul edilir. Saat, takvim günü, hafta ve ay birimleri kabul edilmez; okunamayan hücre olarak
  mesajla bildirilir (araç takvim hesabı yapmaz).

Kodda değişiklik gerekmez; `reader/TEMPLATE.md`'deki "geçici" notlarını ve `SQC-DECISION(K-005)` işaretlerini
Aysu kaldırır (AYS-3).

Kararın ilk metni: Karar verilecek: (a) şablondaki kesin başlıklar, (b) kabul edilecek
diğer yazımlar (P6 ve MS Project dışa aktarımındaki adlar, Türkçe adlar: ör. "Toplam Bolluk", "Öncül"),
(c) süre birimleri ("d", "days", "gün", "iş günü"). Proposal'ın risk planı şablonun planlama ekibiyle ilk hafta
kararlaştırılmasını istiyordu; bu gecikmiştir. Aysu başlık listesini çıkarır (AYS-R1), Arda Özcan firmaya teyit
ettirir (ARD-3), sonuç `reader/TEMPLATE.md`'ye ve `02` bölüm 6.1'e yazılır. `field` adları değişmez.

## K-006 — Rapor ve mesaj dili

Verildi (6 Aralık 2026). Rapor ve mesajlar **İngilizce** kalır; firmanın planlama ekibi sorumlusu onayladı
(`docs/customer/2026-12-06-template-and-language.md`). Gerekçe: shape mesajları ve sayım kuralı metinleri kural
dosyalarında İngilizce; yalnızca başlıkları çevirmek karışık dilde bir rapor verirdi, rapor yükleniciye de
gönderiliyor. Türkçe ya da iki dilli rapor bir sonraki sürüm için not edildi.

Kararın ilk metni: Geçici: İngilizce (sayfa adları `Summary`, `Findings`, `Method`; sonuçlar `Pass`, `Fail`, `Not Applicable`;
shape mesajları ve `sched:countingRule` metinleri zaten İngilizce). Raporu okuyacak ekip Türkçe çalışıyor ve rapor
yükleniciye gönderiliyor. Karar verilecek: rapor İngilizce mi, Türkçe mi, iki dilli mi. Arda Özcan firmaya sorar.
Türkçe seçilirse yalnızca görünen metinler değişir; `PASS`/`FAIL`/`NOT_APPLICABLE` sabitlerinin değerleri ve
sayfa sırası değişmez, çeviri `report/` içinde yapılır.

## K-007 — Gerçek programlar

Verildi (proposal: exclusions ve riskler). Gerçek programlar gizlidir ve repoya hiçbir biçimde girmez: dosya,
ekran görüntüsü, aktivite adı, proje ya da firma adı içeren test verisi, issue ya da commit mesajı yok.
Doğrulama için tek bir anonimleştirilmiş program kullanılır; repo klasörünün dışında, doğrulamayı yapan üyenin
bilgisayarında durur ve doğrulama bitince silinir (Mehmet, P14, silindiğini test raporunda not eder).
`.gitignore` bütün Excel ve planlama dosyası uzantılarını dışarıda tutar.

## K-008 — İki oran modülü

Verildi (Burak, PR #2). Kontrol 1–5'in oranları `graph/ratios.py`'de (`shapes/queries/*.rq`), 6–11 ve BEI
`graph/metrics.py`'de. Farklı zamanlarda, farklı kalıplarla yazıldılar; teslimden önce birleştirmek risklidir.
Dışarıya tek arayüz (`graph/audit.py`) ve tek sonuç sınıfı (`CheckResult`) görünür. Birleştirme `v1.0.0`
öncesinde yapılmaz.

## K-009 — Kural setinin yeri

Verildi (28 Kasım). Kural seti repodadır: `AGENTS.md` kökte, diğer dosyalar `docs/rules/` altında. Zip ile
dağıtım yapılmaz. Gerekçe: proje açıkça yapay zekâ destekli yürüyor; kuralların repoda olması herkesin aynı
sürümle çalışmasını `git` ile sağlıyor, değişiklikleri PR review'una bağlıyor ve repo klasöründe çalışan
araçların kökteki `AGENTS.md`'yi kendiliğinden okumasını sağlıyor. Bu yollar K-004'teki yönetim yollarındandır.
Kural setinin sorumlusu Arda Özcan'dır; değişiklikleri yalnızca o yapar (`04` bölüm 6).

## K-010 — Okuma hatasında davranış

Verildi (28 Kasım; S2 ve proposal'ın aktivite modeli). Eksik sayfa ya da gerekli sütun varsa reader hiçbir satırı
okumadan durur ve eksiklerin hepsini birden adıyla bildirir. Okunamayan hücreler sayfa ve satırıyla toplanır;
en az biri varsa reader yine durur ve listenin tamamını bildirir. Kısmi bir program kontrol edilmez ve rapor
yazılmaz: yanlış bir rapor, hiç rapor olmamasından kötüdür ("I fix the export instead of trusting a wrong result").
Klasör modunda hatalı dosya diğerlerini durdurmaz; klasör özetinde hata mesajıyla görünür.

## K-011 — Son teslim 9 Aralık 23:59

Verildi (6 Aralık 2026). Dersin hocası projenin son teslimini 9 Aralık Çarşamba 23:59'a çekti. Proposal'daki 11
ve 18 Aralık tarihleri artık geçerli değildir. Fazlar `05` bölüm 2'de yeniden yazıldı: bütün görevler, work log
kayıtları ve `v1.0.0` etiketi **9 Aralık 20:00**'de biter; 20:00–23:59 arası yalnızca teslim ve son kontrol
içindir. Üye dosyalarında 9 Aralık'tan sonraya düşen her bitiş tarihi 9 Aralık 20:00 sayılır. Açık kararların
(K-004, K-005, K-006) son tarihi 8 Aralık'tır; o saate kadar yanıt gelmezse geçici değer kesinleşir ve bu
belgeye "Verildi (geçici değerle)" olarak yazılır.

## K-012 — Kural dosyası okunamazsa CLI davranışı

Verildi (6 Aralık 2026; Eylem'in PR #14 review notu). `--shapes` ile verilen ya da varsayılan bir kural dosyası
bulunamazsa, geçerli Turtle değilse ya da on iki kontrolün düğümleri eksikse `graph.audit.audit_programme`
açık bir hata atar (`FileNotFoundError` ya da `ValueError`, BRK-3). CLI mesajı yazar, **rapor yazmaz** ve
`1` ile çıkar; klasör modunda dosyanın satırı özette `error` ile görünür. Bu, `main`'deki kodun bugünkü
davranışıdır; `02` bölüm 5.6'daki tabloya eklendi.
