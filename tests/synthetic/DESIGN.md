# Sentetik program üreteci — tasarım

Sahip: Mehmet Mert Seyhan (`mehmet`) · İkinci: Arda Çiftçi (`ardac`) · Görev: MMS-R2
Kaynak: `docs/rules/02_MIMARI_SOZLESMELER.md` bölüm 3, 4, 5.7 ve 7; `tests/TEST_PLAN.md` bölüm 4 ve 6

Bu belge `tests/synthetic/generator.py`'nin (MMS-1) nasıl bir program üreteceğini ve kontrol 1–11 ile 14 için
hataları nasıl tohumlayacağını tanımlar. Üreteç projenin "hatasız program" ve "hangi hata nerede" bilgisinin tek
kaynağıdır. Diğer üyelerin kabul testleri ve O1 ölçümü (MMS-5) ona dayanır. Bu yüzden her kural aşağıda,
kontrollerin bugünkü tanımına (`shapes/*.ttl`, `shapes/queries/*.rq`, `graph/metrics.py`) göre yazılmıştır.

Kurallar 29 Kasım'da scratchpad'de bir prototiple denendi. 200 aktiviteli hatasız program on iki kontrolün
hepsinden geçti, bulgu çıkmadı. Bölüm 4'teki her hata biçimi, 3 seed'de, yalnızca kendi kontrolünde tam bir
bulgu verdi. Kontrol 14'ün beklentisi (bölüm 5) de aynı prototipte doğrulandı.

## 1. Arayüz (sözleşme, `02` bölüm 5.7)

```python
@dataclass(frozen=True)
class SeededDefect:
    check_number: int       # 1–11 ya da 14
    target_id: str          # Finding.target_id ile aynı biçim

def generate_programme(n_activities: int = 200, *, seed: int = 0,
                       defects: dict[int, int] | None = None) -> tuple[Project, list[SeededDefect]]
```

- `n_activities` programdaki **bütün** aktivitelerin sayısıdır: milestone'lar, LOE ve summary dahil. En az 20.
  Daha azı `ValueError` verir.
- `defects` `{kontrol numarası: hata sayısı}` biçimindedir. `None` ya da `{}` hatasız program üretir.
  Anahtarlar 1–11 ve 14 olabilir. Başka bir anahtar, negatif bir sayı ya da uygun hedefi yetmeyen bir istek
  `ValueError` verir. Üreteç sessizce daha az hata tohumlamaz.
- Dönen `SeededDefect` listesi **beklenen bulgu listesinin kendisidir.** `(check_number, target_id)` ile
  sıralıdır, yani `audit_programme`'ın `findings` sırasıyla aynıdır. Test iki listeyi doğrudan karşılaştırır:
  `[(f.check_number, f.target_id) for f in report.findings] == [(d.check_number, d.target_id) for d in defects]`.
- Kontrol 12 ve 13 kapsam dışıdır (`01` bölüm 5). İstenirse `ValueError` verir.

## 2. Belirlenimcilik (aynı seed → aynı program)

- Global `random` kullanılmaz. Hatasız program `random.Random(seed)` ile üretilir.
- Her kontrolün hata seçimi kendi akışıyla yapılır: `random.Random(f"{seed}:{check_number}")`. Böylece:
  - Aynı `seed` ile hatasız taban program `defects`'ten bağımsız olarak her zaman aynıdır. Hatalar yalnızca
    seçilen hedefleri değiştirir.
  - Kontrol 3'e hata eklemek kontrol 5'in seçtiği hedefleri değiştirmez. Bu, O1 ölçümünde (MMS-5) sonuçları
    karşılaştırılabilir tutar.
- Hatalar kontrol numarası sırasıyla tohumlanır. Bir hedef bir kez kullanılır (bölüm 4.3).
- Tarih hesabı sabit bir data date'ten başlar, sistem saatine bakmaz (bölüm 3.2).

## 3. Hatasız program

### 3.1 Ağ

- **Başlangıç milestone'u** `M0000` ("Synthetic start") ve **bitiş milestone'u** `M9999` ("Synthetic finish").
- **Paralel zincirler.** Task'lar yaklaşık 10'arlı zincirlere bölünür, zincir sayısı `max(2, task sayısı // 10)`.
  Her zincir `M0000 → A… → A… → M9999` biçimindedir ve bütün bağlantılar `FS`, lag `0`'dır.
  Zincirler arasında çapraz bağlantı yoktur. Bu, bölüm 4'teki "tek hata tek bulgu" kuralını basit tutar.
  Gerekirse MMS-1'de eklenir, ama o zaman 4.1'deki kontrol 1 kuralları yeniden denenir.
- **Kapsam dışı türler.** Bir `Level of Effort` (`L0001`) ve bir `Summary` (`S0001`) eklenir. Bağlantıları yoktur,
  durumları `In Progress`'tir. Kontrol 1 ve 6–10 yalnızca `Task` saydığı, kontrol 11 ve 14 de LOE ile Summary'yi
  dışarıda bıraktığı için bulgu vermemeleri gerekir. Böylece hatasız program bu dışlamaları da sınar.
- **Kimlikler** sıfırla doldurulmuş 4 hanelidir (`A0001`…). Metin sıralamasıyla sayı sıralaması aynı olur, bu da
  `findings` sırasıyla karşılaştırmayı kolaylaştırır. Kimlikler `reader.clean.clean_activity_id`'den geçer
  (`[A-Za-z0-9_.-]`).
- **Adlar** açıkça sentetiktir: `Synthetic activity 0001`, proje `Synthetic programme (seed 0)`. Gerçek bir projeye,
  firmaya ya da yere benzeyen ad kullanılmaz (`01` gizlilik kuralı).

### 3.2 Tarihler ve durum

- **Data date** sabittir: `2026-06-01` (pazartesi). Proje başlangıcı data date'ten 60 iş günü öncedir.
- **İş günü.** Tarihler hafta içi günlerle ilerler, tatil yoktur. Bu yalnızca makul tarih üretmek içindir. Araç
  takvim hesabı yapmaz (`01` bölüm 5).
- **Zincir başlangıcı:** proje başlangıcı + 0–20 iş günü (seed'e göre). Her task, öncülünün bitişinden sonraki iş
  günü başlar. `finish = start + duration` iş günüdür.
- **Durum tarihlerden çıkar.** Üretecin elle seçtiği bir durum yoktur:

| Koşul | Durum | Gerçekleşen tarihler | Baseline finish |
| --- | --- | --- | --- |
| `finish <= data date` | `Complete` | `actual_start = start`, `actual_finish = finish` | `finish` ile data date arasında (`<= data date`) |
| `start < data date < finish` | `In Progress` | `actual_start = start`, `actual_finish` yok | `> data date` (en az data date + 1 iş günü) |
| `start >= data date` | `Not Started` | yok | `> data date` |

  Kurallar ve nedenleri:
  - **Kontrol 9:** tamamlanmamış işlerin tahmini tarihleri data date'ten önce olamaz. Gerçekleşen tarihler
    data date'ten sonra olamaz. Data date'e eşit tarih geçerlidir.
  - **Kontrol 11:** baseline bitişi data date'te ya da öncesinde olan her iş tamamlanmış olmalı ve
    `finish <= baseline_finish` sağlamalı. Tamamlanmamış işlerin baseline'ı bu yüzden data date'ten sonradır.
  - **Kontrol 14 (BEI):** vadesi gelen (baseline `<= data date`) her iş tamamlanmış olduğu için BEI hatasız
    programda tam `1.0` olur. Payda en az 1 olmalıdır, yoksa sonuç Not Applicable çıkar. 20 aktivitelik en küçük
    programda da en az bir tamamlanmış task bulunmasını MMS-1'in testi doğrular.
- **Milestone'lar:**
  - `M0000`: `Complete`, süre 0, bütün tarihleri proje başlangıcı.
  - `M9999`: `Not Started`, süre 0, en geç bitişten 5 iş günü sonra. Baseline'ı 5 iş günü sonradır.

### 3.3 Diğer alanlar (her task için, durumundan bağımsız)

Tamamlanmış task'lar da bütün alanları temiz değerlerle alır. Kontrol 14 hatası (bölüm 5) ya da bir test bir
işi tamamlanmamışa çevirirse yeni bulgu çıkmaz.

| Alan | Hatasız değer | İlgili kontrol |
| --- | --- | --- |
| `duration` | 3–20 iş günü; yaklaşık %10'u tam `44` (sınır, bulgu vermez) | 8 (`> 44` bulgu) |
| `total_float` | 0–30; yaklaşık %10'u tam `44` (sınır) | 6 (`> 44`), 7 (`< 0`) |
| `resource` | `Crew 01`–`Crew 12` | 10 (boş ya da yok → bulgu) |
| `constraint_type` | Çoğunlukla `None`; yaklaşık %5'i `Start No Earlier Than` (yumuşak kısıt, bulgu vermez) | 5 |
| `activity_type` | `Task` (milestone, LOE, summary hariç) | 1, 5–10 |

Bütün değerler `02` bölüm 3'teki kanonik yazımdadır. Böylece `write_template` → `read_programme` gidiş-dönüşü
(MMS-2) aynı `Project`'i verir.

## 4. Hata tohumlama (kontrol 1–11)

### 4.1 Kontrol başına kural

"Sayılan task", türü `Task` ve durumu `Complete` olmayan aktivitedir. "Sayılan bağlantı", ardılı sayılan bir
task olan bağlantıdır (`dcma_1_5.ttl`). Biçim birden fazlaysa seed'e göre biri seçilir; amaç kontrolü tek bir
yazımla değil, gerçekte görülen biçimlerle sınamaktır.

| Kontrol | Hedef | Hata | Beklenen `target_id` | Neden tek bulgu |
| --- | --- | --- | --- | --- |
| 1 Logic (a) | Zincirin son task'ı (tamamlanmamış) | `T → M9999` bağlantısı silinir | `T` | `M9999` milestone'dur, sayılmaz; diğer zincirler ona bağlı kalır |
| 1 Logic (b) | `P → T` bağlantısı; `P` tamamlanmış task, `T` tamamlanmamış | Bağlantı silinir | `T` | `P` tamamlandığı için ardılsız kalması bulgu değildir |
| 2 Leads | Sayılan bağlantı | `lag` = −1…−5 | `relationship_<n>` | Negatif lag kontrol 3'e girmez |
| 3 Lags | Sayılan bağlantı | `lag` = +1…+10 | `relationship_<n>` | — |
| 4 Relationship types | Sayılan bağlantı | Tür `SS`, `FF` ya da `SF` | `relationship_<n>` | — |
| 5 Hard constraints | Sayılan task | `constraint_type` altı sert kısıttan biri, **birebir** kanonik yazımla | Activity ID | — |
| 6 High float | Sayılan task | `total_float` = 45–120 | Activity ID | Pozitif değer kontrol 7'ye girmez |
| 7 Negative float | Sayılan task | `total_float` = −1…−20 | Activity ID | — |
| 8 High duration | Sayılan task | `duration` = 45–120; tarihler **değişmez** | Activity ID | Tarih değişmediği için kontrol 9 ve 11 etkilenmez |
| 9 Invalid dates (a) | `Not Started` task | `start` = data date − 1…10 iş günü; `finish` aynı kalır | Activity ID | Yalnızca bir tarih geçersizdir (SPARQL satırı bir) |
| 9 Invalid dates (b) | `In Progress` task | `finish` = data date − 1…5 iş günü | Activity ID | Gerçek başlangıcı olan işin `start`'ı kontrol edilmez |
| 9 Invalid dates (c) | `In Progress` task | `actual_start` = data date + 1…5 iş günü | Activity ID | — |
| 10 Resources | Sayılan task (süre > 0) | `resource = None` | Activity ID | — |
| 11 Missed (a) | `Complete` task (baseline `<= data date`) | `baseline_finish` = `finish` − 1…10 iş günü | Activity ID | İş tamamlanmış kalır, BEI değişmez |
| 11 Missed (b) | `In Progress` task | `baseline_finish` = data date − 1…10 iş günü | Activity ID | Tarihler geçerli kalır; BEI'ye etkisi 4.2'de |

Notlar:
- **Kontrol 1, iki eksik:** Hem öncülü hem ardılı eksik bir task SHACL'da **iki** bulgu verir. Yukarıdaki iki
  biçim yalnızca bir eksik yaratır. Bir task'a iki kontrol 1 hatası tohumlanmaz.
- **Kontrol 8:** Süre ile tarihlerin tutarsız kalması bilerek yapılır. Araç programı yeniden hesaplamaz ve
  tutarlılığı kontrol etmez (`01` bölüm 5). Tarihi kaydırmak ise kontrol 9'u tetikleyebilir.
- **Kontrol 9:** SHACL kısıtı her geçersiz tarih için bir sonuç satırı üretir. Aynı işte iki geçersiz tarih iki
  bulgu demektir. Bu yüzden her biçim tek bir tarihi bozar.

### 4.2 Kontrol 11 (b) ile BEI

Kontrol 11 (b) vadesi gelmiş ama tamamlanmamış bir iş ekler: BEI'nin paydası 1 artar, payı aynı kalır. `P`
vadesi gelen iş sayısı ve `k` (b) biçimindeki hata sayısı ise BEI = `P / (P + k)` olur. BEI'nin 0.95'in altına
düşmemesi için `k <= P / 19` olmalıdır. Örneğin 200 aktivitede `P` prototipte 54–66 çıktı, yani `k <= 2–3`. Üreteç
(b) biçimini yalnızca bu sınırın içinde seçer, fazlası için (a) kullanır. Böylece kontrol 11 hatası kontrol 14'ü
**Fail** yapmaz. Kontrol 14'ün bulgusu yoktur, dolayısıyla bulgu listesi de değişmez.

### 4.3 Hataların bağımsızlığı

- **Bir hedef, bir hata.** Bir aktivite ya da bağlantı yalnızca bir hata alır. Kontrol 1'de silinen bağlantının iki
  ucu da "kullanıldı" sayılır: silinen bağlantının öncülü başka bir hatayla tamamlanmamışa dönmemeli.
- **Bağlantı numaraları.** `relationship_<n>`, `Project.relationships` listesindeki 1'den başlayan sıradır
  (`02` bölüm 3). Kontrol 1 bağlantı sildiği için `n` değerleri **bütün** hatalar uygulandıktan sonra, son listeden
  hesaplanır.
- **Yeterli hedef.** İstenen hata sayısı için yeterli hedef yoksa `ValueError` verilir. Örneğin kontrol 1 (a)
  için zincir sayısından fazla hata ya da kontrol 9 (b, c) için `In Progress` iş sayısından fazla hata istenirse.
- **Hata sayısı ile kontrol sonucu.** Eşiği %0 olmayan kontrollerde (1, 3, 5, 6, 8, 11 → %5; 4 → FS ≥ %90)
  tek hata kontrolü Fail yapmaz. Üreteç testleri **bulguları** doğrular. Fail beklentisi yalnızca eşiği %0 olan
  kontroller (2, 7, 9, 10) için ya da eşiği aşacak sayıda hata tohumlanınca yazılır (`TEST_PLAN.md` bölüm 6,
  madde 1).

## 5. Kontrol 14 (BEI)

Kontrol 14 `Finding` üretmez; `graph/metrics.py` yalnızca `CheckResult` döndürür (`TEST_PLAN.md` bölüm 6, madde 2).
Ayrıca kontrol 11'de bulgu yokken BEI 0.95'in altına **düşemez**:
- BEI = tamamlanmış işler / vadesi gelmiş işler.
- Kontrol 11 bulgusu yoksa vadesi gelen her iş tamamlanmıştır, yani pay ≥ payda ve BEI ≥ 1 olur.

Yani BEI hatası, tanımı gereği kontrol 11 bulguları da üretir. Bu, "bir hata yalnızca kendi kontrolünü bozar"
kuralının tek ve kaçınılmaz istisnasıdır.

**Öneri:**
- `defects={14: k}` (k ≥ 1) BEI'yi 0.95'in altına düşüren **en az sayıda** hatayı tohumlar: 11 (b) biçiminde
  `m = P // 19 + 1` iş. Hatanın birimi "BEI Fail" olduğu için `k`'nin 1'den büyük değerleri aynı programı verir.
- Dönen `SeededDefect` listesi bu `m` iş için `SeededDefect(11, <Activity ID>)` içerir, çünkü bulgular
  kontrol 11'dedir. Liste yine bulgu listesinin kendisidir. `SeededDefect(14, …)` dönmez, çünkü kontrol 14'ün
  `Finding` biçiminde bir `target_id`'si yoktur.
- Test ayrıca `report.check_results[14].status == FAIL` olduğunu doğrular. `m / (P + m)` %5'i aştığı için kontrol
  11 de Fail olur; test bunu da yazar.
- O1 ölçümü (MMS-5) kontrol 14'ü bulgu oranıyla değil, "kontrol 14 Fail oldu mu" oranıyla raporlar.

Bu öneri sözleşmeyi (`02` bölüm 5.7) değiştirmez: imza ve `SeededDefect` alanları aynı kalır, yalnızca kontrol
14'ün anlamı burada tanımlanır. Kontrol 14'ün sahibi Arda Çiftçi ve sözleşmeden sorumlu Eylem onaylamazsa
`02` bölüm 10'daki yoldan gidilir (açık soru 1).

## 6. Proposal senaryoları için kullanım (MMS-3)

| Senaryo | Üreteçle nasıl kurulur |
| --- | --- |
| Nominal | `generate_programme(200, seed=0)` → `write_template` → CLI ya da `read_programme` + `audit_programme`. On iki kontrol Pass, Findings boş |
| Rejection | Nominal program, `write_template(..., drop_columns=[("Relationships", "Predecessor")])` → `TemplateError`, rapor yok |
| Boundary | `test_s4.py`'deki 44/45 gün testine referans; ayrıca hatasız programdaki `total_float = 44` task'lar bulgu vermez |
| Absent | Hatasız programda test bütün `baseline_finish` değerlerini `None` yapar → kontrol 11 ve 14 Not Applicable. Üretece ek parametre eklenmez (sözleşme sabit) |

## 7. `write_template` (MMS-2) için notlar

- Başlıklar `reader.template.COLUMNS`'tan alınır. `header_style="default"` → `header`, `"aliases"` →
  `aliases[0]`. Üreteç başlık metnini kendisi yazmaz. AYS-1 main'de olduğu için stub gerekmez.
- Sayfalar `reader.template.SHEETS` sırasıyla yazılır. Project sayfası "ilk satır başlık, ikinci satır değer"
  biçimindedir.
- Tarihler Excel tarihi olarak yazılır, `None` boş hücre olur. Lag `0` olarak yazılır, boş bırakılmaz.
- Dosyalar yalnızca `tmp_path` altında üretilir. `tests/data/`'ya `.xlsx` konmaz.
- Gidiş-dönüş testi AYS-2'yi (`read_programme`) bekler.

## 8. Ölçüm (MMS-5) için notlar

`python -m tests.synthetic.measure [--seeds N] [--size N]` (varsayılan 20 seed, 200 aktivite):
- Kontrol 1–11 için her seed'de `defects={c: 3}` üretilir. Oran = Findings'te görünen tohumlanmış hata /
  tohumlanan hata.
- Kontrol 14 için oran = Fail olan seed / seed sayısı (bölüm 5).
- Çıktı kontrol başına bir satırdır ve sonuç ≥ %95 ya da eksik kalan kontrollerin adıdır.

## 9. MMS-1'in testleri (`tests/test_generator.py`)

`TEST_PLAN.md` bölüm 4'teki testlere bu belgeden gelen ekler:
- `test_same_seed_same_programme`: aynı seed → eşit `Project`; farklı seed → farklı. Ayrıca aynı seed ile
  `defects` verilince hata hedefleri dışındaki her şey aynıdır.
- `test_generated_programme_is_consistent`: kimlikler benzersiz ve IRI'ye uygun, bağlantılar var olan
  aktiviteleri gösteriyor, ağ döngüsüz, durumlar bölüm 3.2'deki tabloya uyuyor, en az bir vadesi gelmiş iş var.
- `test_single_defect_is_found_by_its_own_check_only`: kontrol 1–11 ile parametreli, en az 3 seed'le.
  Bulgular tam olarak `SeededDefect` listesidir.
- `test_bei_defect_fails_check_14_with_check_11_findings`: bölüm 5.
- `test_check_11_defects_do_not_fail_bei`: 4.2'deki sınırda kontrol 14 Pass kalır.
- `test_unknown_check_or_too_many_defects_raises`: `{12: 1}`, `{1: -1}`, hedef sayısını aşan istek → `ValueError`.

## 10. Açık sorular

1. **Kontrol 14'ün anlamı (bölüm 5).** Arda Çiftçi (kontrol 14'ün sahibi) ve Eylem'e (sözleşme) sorulacak. Onay
   gelmezse `02` bölüm 10.
2. **Kontrol 8'de tarihler.** Süre 45+ iş günü olurken tarihler değişmiyor (bölüm 4.1). Raporun Findings
   sayfasında bu tutarsız görünebilir. Arda Özcan (rapor) itiraz ederse tarihleri kaydırıp kontrol 9 ve 11'in
   etkilenmediğini ayrıca test etmek gerekir.
3. **Data date sabit mi?** Bugün `2026-06-01` sabit. Seed'e göre değişen bir data date daha fazla durumu sınar,
   ama O1 ölçümünü yorumlamayı zorlaştırır. MMS-1'de sabit kalır.
