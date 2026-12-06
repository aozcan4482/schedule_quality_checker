# Girdi şablonu — reader'ın kabul ettiği sayfalar, sütunlar ve değerler

Sahip: Aysu Akdüzen (`aysu`) · İkinci: Esra Kaya (`esra`) · Görev: AYS-R1, AYS-3 · Karar: K-005 (Verildi, 6 Aralık)
Sözleşme: `docs/rules/02_MIMARI_SOZLESMELER.md` bölüm 3, 5.4 ve 6.1

Bu belge, Schedule Quality Checker'ın okuduğu Excel şablonunu tanımlar. `reader/template.py` ve
`reader/clean.py` bu belgeye birebir uyar; bir yazım burada yoksa reader onu kabul etmez.

Başlıklar, diğer yazımlar ve değer biçimleri firmanın planlama ekibi tarafından **olduğu gibi onaylandı**
(K-005, 6 Aralık 2026; `docs/customer/2026-12-06-template-and-language.md`). `field` adları (dataclass alanları)
değişmez. Bölüm 6, firmaya sorulan soruları ve onayın bunlar için ne anlama geldiğini kaydeder.

## 1. Genel kurallar

- Çalışma kitabında üç sayfa olmalıdır: `Project`, `Activities`, `Relationships`. Başka sayfalar varsa yok sayılır.
- Başlık eşleme büyük/küçük harfe ve baştaki/sondaki boşluklara duyarsızdır: `total float`, `TOTAL FLOAT ` ve
  `Total Float` aynı sütundur. Kabul edilen diğer yazımlar her sütunun "Diğer yazımlar" satırındadır.
- `Activities` ve `Relationships` sayfalarında başlıklar **1. satırdadır**, veriler 2. satırdan başlar.
  Sütunların sırası önemli değildir; fazladan sütunlar yok sayılır.
- 19 sütunun **hepsinin başlığı** şablonda bulunmalıdır. "Boş olabilir" yazan sütunların hücreleri boş kalabilir,
  ama başlığı yine de bulunmalıdır.
- Tamamen boş satırlar atlanır; satırların sırası korunur (ilişkilerin sırası IRI'lerini belirler).
- Reader dosyayı yalnızca okur (`read_only=True, data_only=True`); formüllerin **son hesaplanmış değeri** okunur.
  Dosya Excel'de hiç kaydedilmeden üretildiyse formül hücreleri boş görünebilir.
- Hata davranışı (K-010): eksik sayfa ya da başlık varsa reader hiçbir satırı okumadan durur ve **eksiklerin hepsini
  birden** adıyla bildirir. Okunamayan hücreler sayfa, satır ve sütunla toplanır; en az biri varsa reader yine durur
  ve listenin tamamını bildirir. Reader hiçbir değeri tahminle doldurmaz; kısmi bir program kontrol edilmez.

## 2. Sayfalar ve 19 gerekli sütun

| # | Sayfa | Başlık | `field` | Tür | Boş olabilir mi |
| --- | --- | --- | --- | --- | --- |
| 1 | Project | Project Name | `name` | metin | hayır |
| 2 | Project | Data Date | `data_date` | tarih | hayır |
| 3 | Activities | Activity ID | `id` | kimlik (bölüm 4.5) | hayır |
| 4 | Activities | Activity Name | `name` | metin | hayır |
| 5 | Activities | Activity Type | `activity_type` | kanonik tür (4.3) | hayır |
| 6 | Activities | Status | `status` | kanonik durum (4.3) | hayır |
| 7 | Activities | Duration | `duration` | iş günü, ≥ 0 (4.1) | hayır |
| 8 | Activities | Start | `start` | tarih (4.2) | evet |
| 9 | Activities | Finish | `finish` | tarih (4.2) | evet |
| 10 | Activities | Actual Start | `actual_start` | tarih (4.2) | evet |
| 11 | Activities | Actual Finish | `actual_finish` | tarih (4.2) | evet |
| 12 | Activities | Total Float | `total_float` | iş günü, negatif olabilir (4.1) | evet → değer yok |
| 13 | Activities | Constraint Type | `constraint_type` | kısıt adı (4.4) | evet → kısıt yok |
| 14 | Activities | Baseline Finish | `baseline_finish` | tarih (4.2) | evet → kontrol 11 ve 14 için değer yok |
| 15 | Activities | Resource | `resource` | metin | evet → kaynak yok |
| 16 | Relationships | Predecessor | `predecessor` | Activities'teki bir Activity ID | hayır |
| 17 | Relationships | Successor | `successor` | Activities'teki bir Activity ID | hayır |
| 18 | Relationships | Relationship Type | `relationship_type` | kanonik ilişki türü (4.3) | hayır |
| 19 | Relationships | Lag | `lag` | iş günü, negatif olabilir (4.1) | evet → 0 |

Boş hücre için grafiğe hiçbir değer yazılmaz (ör. baseline finish yoksa kontrol 11 ve 14 "Not Applicable" olur).
Reader boş hücreyi `0` ya da boş metin yapmaz; yalnızca Lag'in boşu sözleşme gereği 0'dır.

### 2.1 Project sayfasının iki biçimi

İkisi de kabul edilir; reader hangisi olduğunu kendisi anlar:

| Biçim | Görünüm |
| --- | --- |
| Yatay | 1. satır başlık (`Project Name`, `Data Date`), 2. satır değer |
| Dikey | A sütununda başlık, B sütununda değer (`A1 = Project Name`, `B1 = …`; `A2 = Data Date`, `B2 = …`) |

Ayırt etme kuralı: A1 bir Project başlığıysa ve B1 de bir Project başlığıysa yatay; B1 bir başlık değilse dikey.

## 3. Kabul edilen diğer başlık yazımları

P6 ve MS Project sütunları, bu programların aktivite tablosunu Excel'e aktarırken **görünen başlıklarıdır**.
Ham P6 dışa aktarımındaki alan kodları (`task_code`, `total_float_hr_cnt` gibi) kabul edilmez.

| `field` | P6 | MS Project | Türkçe |
| --- | --- | --- | --- |
| Project `name` | Project Name | Project Title, Title | Proje Adı |
| `data_date` | Data Date | Status Date, Current Date | Veri Tarihi, Durum Tarihi |
| `id` | Activity ID | Unique ID, Task ID, ID | Aktivite No, Aktivite Kodu |
| Activity `name` | Activity Name | Task Name, Name | Aktivite Adı, Görev Adı |
| `activity_type` | Activity Type | Type | Aktivite Türü, Tür |
| `status` | Activity Status | Status | Durum |
| `duration` | Original Duration, Remaining Duration, At Completion Duration | Duration | Süre |
| `start` | Start | Start | Başlangıç, Başlangıç Tarihi |
| `finish` | Finish | Finish | Bitiş, Bitiş Tarihi |
| `actual_start` | Actual Start | Actual Start | Gerçekleşen Başlangıç, Fiili Başlangıç |
| `actual_finish` | Actual Finish | Actual Finish | Gerçekleşen Bitiş, Fiili Bitiş |
| `total_float` | Total Float | Total Slack | Toplam Bolluk, Toplam Serbestlik |
| `constraint_type` | Primary Constraint | Constraint Type | Kısıt Türü, Kısıt |
| `baseline_finish` | BL Project Finish, BL1 Finish, Baseline Finish | Baseline Finish | Temel Plan Bitişi, Baseline Bitiş |
| `resource` | Resources, Primary Resource | Resource Names | Kaynak, Kaynaklar |
| `predecessor` | Predecessor | Predecessor | Öncül |
| `successor` | Successor | Successor | Ardıl |
| `relationship_type` | Relationship Type | Type | İlişki Türü, Bağlantı Türü |
| `lag` | Lag | Lag | Gecikme, Bekleme, Lag |

Aynı sayfada iki sütun aynı alana eşlenirse (ör. hem `Duration` hem `Original Duration`) bu bir şablon hatasıdır
ve reader ikisini de adıyla bildirir; birini kendisi seçmez.

## 4. Kabul edilen değer biçimleri

### 4.1 Süre, total float ve lag (iş günü)

| Hücre | Sonuç | Not |
| --- | --- | --- |
| `12` (sayı), `12.5` (sayı) | 12.0, 12.5 | |
| `"12"`, `"12.5"`, `"12,5"` | 12.0, 12.5, 12.5 | Ondalık ayırıcı nokta ya da virgül |
| `"12d"`, `"12 d"`, `"12 day"`, `"12 days"` | 12.0 | İngilizce birimler, büyük/küçük harfe duyarsız |
| `"12 gün"`, `"12 iş günü"` | 12.0 | Türkçe birimler |
| `"-3"`, `"-3d"`, `"-3 gün"` | -3.0 | Yalnızca total float ve lag için; **negatif süre okunamayan hücredir** |
| `"12h"`, `"96 hours"`, `"12 saat"` | okunamayan hücre | Saatten güne çevirmek takvim ister; araç takvim hesabı yapmaz (kapsam dışı) |
| `"12 ed"`, `"12 edays"`, `"12w"`, `"1 mo"` | okunamayan hücre | Takvim günü, hafta, ay: iş gününe çevrilemez |
| `"12?"`, `"12 days?"` | okunamayan hücre | MS Project'in tahmini süre işareti |
| boş | Duration: okunamayan hücre · Total Float: değer yok · Lag: 0 | |

### 4.2 Tarihler

| Hücre | Sonuç | Not |
| --- | --- | --- |
| Excel tarih hücresi (saatli ya da saatsiz) | o gün | Saat atılır |
| `"2026-11-01"` | 1 Kasım 2026 | ISO |
| `"01.11.2026"`, `"1.11.2026"` | 1 Kasım 2026 | Türkiye biçimi (gün.ay.yıl) |
| `"01-Nov-26"`, `"01-Nov-2026"`, `"01-Nov-26 08:00"` | 1 Kasım 2026 | P6 görünümü |
| `"01-Nov-26 A"`, `"01-Nov-26*"` | 1 Kasım 2026 | P6'nın "gerçekleşen" (A) ve "kısıtlı" (*) işaretleri atılır |
| `"01/11/2026"`, `"11/01/2026"` | okunamayan hücre | Gün/ay sırası belirsiz; tahmin edilmez |
| `"NA"`, `"N/A"`, `"-"` | boş | MS Project boş tarihleri "NA" yazar |
| boş | değer yok | |

Data Date boş ya da okunamıyorsa okunamayan hücredir: tarih kontrolleri (9, 11, 14) data date'e göre yapılır.

### 4.3 Kanonik tür, durum ve ilişki türü

Karşılaştırma büyük/küçük harfe ve boşluklara duyarsızdır. Listede olmayan bir değer **okunamayan hücredir**.

| Kanonik değer | Kabul edilen yazımlar |
| --- | --- |
| `Task` | Task, Task Dependent, Resource Dependent, Görev |
| `Milestone` | Milestone, Start Milestone, Finish Milestone, Kilometre Taşı |
| `Level of Effort` | Level of Effort, LOE, Çaba Düzeyi |
| `Summary` | Summary, WBS Summary, Özet |
| `Not Started` | Not Started, Başlamadı |
| `In Progress` | In Progress, Started, Devam Ediyor |
| `Complete` | Complete, Completed, Tamamlandı (K-002: "Completed" tamamlanmış sayılır) |
| `FS` | FS, PR_FS, Finish to Start, BB (Bitiş-Başlangıç) |
| `SS` | SS, PR_SS, Start to Start, BaBa (Başlangıç-Başlangıç) |
| `FF` | FF, PR_FF, Finish to Finish, BiBi (Bitiş-Bitiş) |
| `SF` | SF, PR_SF, Start to Finish, BaBi (Başlangıç-Bitiş) |

Türkçe adlar ve ilişki kısaltmaları (BB, BaBa, BiBi, BaBi) firmanın onayıyla kabul edilir (K-005).

### 4.4 Kısıtlar

Kontrol 5 (hard constraints) aşağıdaki altı adı **birebir bu yazımla** arar; reader diğer yazımları bunlara çevirir.

| Kanonik sert kısıt | Kabul edilen diğer yazımlar |
| --- | --- |
| `Must Start On` | Start On (P6), Başlamalı |
| `Must Finish On` | Finish On (P6), Bitmeli |
| `Start No Later Than` | Start On or Before (P6), En Geç Başlangıç |
| `Finish No Later Than` | Finish On or Before (P6), En Geç Bitiş |
| `Mandatory Start` | Mandatory Start |
| `Mandatory Finish` | Mandatory Finish |

Diğer kısıtlar (ör. `Start On or After`, `As Soon As Possible`) dışa aktarıldığı gibi, baştaki ve sondaki boşluklar
silinerek alınır; kontrol 5 onları saymaz. Boş hücre, `None` ya da `"NA"` → kısıt yok.

### 4.5 Activity ID

- Baştaki, sondaki ve aradaki boşluklar silinir: `" A 1020 "` → `A1020`.
- Sayı olarak girilmiş kimlik metne çevrilir: `1020` (ya da `1020.0`) → `"1020"`.
- İzin verilen karakterler: harf (A–Z, a–z), rakam, `_`, `-`, `.`. Diğer karakterler (Türkçe harfler, `/`, `#`, `&` …)
  okunamayan hücredir, çünkü kimlik RDF IRI'sinin parçasıdır (`sched:activity_A1020`).
- Aynı Activity ID iki satırda varsa ikinci satır okunamayan hücredir.
- Relationships'teki Predecessor ve Successor aynı biçimde temizlenir ve Activities'te bulunmalıdır; bulunmazsa okunamayan hücredir.

## 5. Boş şablon

`python -m reader.make_template <çıktı.xlsx>` üç sayfayı ve 19 başlığı (bölüm 2'deki başlıklar) yazar.
Veri satırı yazmaz. Örnek satır gerekirse sentetik ve açıkça "örnek" olarak işaretlenir.

## 6. Planlama ekibine sorular ve firmanın yanıtı (K-005)

Arda Özcan bu soruları ve aracın mevcut davranışını yazılı bir öneri olarak firmaya götürdü (ARD-3). Firmanın
planlama ekibi sorumlusu öneriyi 6 Aralık'ta değişiklik istemeden onayladı. Bu yüzden her sorunun yanıtı
aşağıdaki **mevcut davranıştır**; reader'da değişiklik gerekmedi.

1. **[S1]** Start ve Finish boş olabilir mi (ör. tamamlanmış işlerde yalnızca gerçekleşen tarihler), yoksa her zaman dolu mu?
2. **[S2]** P6'dan Excel'e hangi yolla aktarıyorsunuz: görünen başlıklarla (layout'u Excel'e kopyalama) mı, File → Export → Spreadsheet
   ile mi? İkincisinde başlıklar alan kodudur (`task_code`) ve süreler saattir; bunu desteklememiz gerekiyor mu?
3. **[S3]** MS Project'ten gelen programlarda kimlik olarak `ID` mi, `Unique ID` mi kullanılmalı? (`ID` satır sırası değişince değişir.)
4. **[S4]** MS Project'te "tür" ve "durum" sütunu yoktur (kilometre taşı bir bayrak, durum `% Complete`'tir). Bu sütunları şablona
   elle mi dolduruyorsunuz? P6'daki `Task Dependent` ve `Resource Dependent` türlerinin ikisinin de `Task` sayılması doğru mu?
5. **[S5]** Duration için hangi süre: Original, Remaining ya da At Completion? Birden fazlası şablona gelirse hangisi?
6. **[S6]** MS Project öncülleri tek bir sütunda (`12FS+2 days`) verir. İlişkileri Relationships sayfasına satır satır kim açıyor?
   Bu sütunu araç ayrıştırmalı mı? (Şu an kapsamda değil.)
7. **[S7]** Sayılarda binlik ayırıcı kullanılıyor mu? (`1.200` → 1200 mü 1,2 mi belirsiz olduğu için şu an kabul edilmiyor.)
8. **[S8]** Süre ya da float saat olarak geliyor mu? Gelirse günde kaç saat kabul edilecek, yoksa reddedilmesi doğru mu?
9. **[S9]** MS Project'teki tahmini süreler (`12 days?`) reddedilmeli mi, yoksa `?` atılıp okunmalı mı?
10. **[S10]** Metin olarak girilmiş eğik çizgili tarihler (`01/11/2026`) hangi sırada: gün/ay mı ay/gün mü?
11. **[S11]** Türkçe arayüzlü MS Project ya da P6 kullanılıyor mu? Kullanılıyorsa tür, durum ve ilişki adlarının bire bir yazımı.
12. **[S12]** P6 `Start On` → `Must Start On`, `Start On or Before` → `Start No Later Than` eşlemesi doğru mu?
    Ekibinizin sert kısıt saydığı başka bir kısıt var mı?
13. **[S13]** Activity ID'lerde harf, rakam, `_ - .` dışında karakter (Türkçe harf, `/`, boşluk) kullanılıyor mu?
14. **[S14]** Sayfa adları `Project`, `Activities`, `Relationships` olarak kalabilir mi, yoksa Türkçe adlar da (`Proje`, `Aktiviteler`, `İlişkiler`) kabul edilmeli mi?

### Onaylanan davranış (soru başına)

| Soru | Onaylanan davranış |
| --- | --- |
| S1 | Start ve Finish boş olabilir |
| S2 | Görünen başlıklarla aktarım; ham P6 alan kodları (`task_code`) kabul edilmez |
| S3 | `Unique ID`, `Task ID` ve `ID` kabul edilir |
| S4 | Tür ve durum şablonda doldurulur; `Task Dependent` ve `Resource Dependent` `Task` sayılır |
| S5 | Original, Remaining ve At Completion Duration kabul edilir; ikisi birden gelirse şablon hatası |
| S6 | İlişkiler Relationships sayfasına satır satır yazılır; tek sütunlu MS Project öncülleri kapsam dışı |
| S7 | Binlik ayırıcı kabul edilmez; ondalıkta nokta ya da virgül, en çok iki hane |
| S8 | Saat cinsinden süre ve float okunamayan hücredir; firma iş günü olarak aktarır (K-005 c) |
| S9 | Tahmini süre (`12 days?`) okunamayan hücredir |
| S10 | Eğik çizgili metin tarih okunamayan hücredir |
| S11 | Türkçe yazımlar bölüm 3 ve 4.3'teki gibi kabul edilir |
| S12 | `Start On` → `Must Start On`, `Start On or Before` → `Start No Later Than` eşlemesi geçerlidir |
| S13 | Activity ID'de yalnızca harf, rakam, `_ - .`; diğer karakterler okunamayan hücredir |
| S14 | Sayfa adları `Project`, `Activities`, `Relationships` olarak kalır (büyük/küçük harf duyarsız) |
