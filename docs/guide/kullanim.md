# Schedule Quality Checker — Kullanım kılavuzu

Sahip: Aysu Akdüzen (`aysu`) · Görev: AYS-5 · Okuyucu: planlama mühendisi ve proje müdürü

Bu kılavuz, yüklenicinin programını Excel şablonuna aktarmayı, aracı çalıştırmayı, raporu okumayı ve
eşikleri firmanıza göre değiştirmeyi anlatır. Kurulum için `README.md`'ye bakın.

Şablon başlıkları ve rapor dili firmanın planlama ekibiyle teyit edilmiştir (K-005, K-006; 6 Aralık 2026).

---

## 1. Araç ne yapar, ne yapmaz

Araç, Excel'e aktarılmış bir programı okur ve DCMA 14 noktalı değerlendirmenin on iki kontrolüne göre denetler:

| No | Kontrol | Eşik (varsayılan) | Ne sayılır |
| --- | --- | --- | --- |
| 1 | Logic | ≤ %5 | Öncülü ya da ardılı olmayan tamamlanmamış işler |
| 2 | Leads | %0 | Negatif lag'li ilişkiler |
| 3 | Lags | ≤ %5 | Pozitif lag'li ilişkiler |
| 4 | Relationship types | ≥ %90 | FS ilişkilerin oranı |
| 5 | Hard constraints | ≤ %5 | Sert kısıtlı tamamlanmamış işler (Must Start/Finish On, Start/Finish No Later Than, Mandatory Start/Finish) |
| 6 | High Float | ≤ %5 | Toplam bolluğu 44 iş gününden fazla olan işler |
| 7 | Negative Float | %0 | Toplam bolluğu negatif olan işler |
| 8 | High Duration | ≤ %5 | Süresi 44 iş gününden uzun işler |
| 9 | Invalid Dates | %0 | Data date'e göre geçersiz tarihler (gelecekte gerçekleşen, geçmişte planlanan) |
| 10 | Resources | %0 | Kaynağı olmayan işler |
| 11 | Missed Activities | ≤ %5 | Baseline'a göre geç biten ya da bitmesi gerekip bitmeyen işler |
| 14 | BEI | ≥ 0,95 | Baseline Execution Index |

Araç **yapmaz**: programı yeniden hesaplamaz (kritik yol, CPM; kontrol 12 ve 13 bu yüzden yoktur), programı
düzeltmez, XER/MPP dosyası okumaz, hiçbir veriyi bilgisayarın dışına göndermez. Değerler dışa aktarıldığı gibi
alınır: programı dışa aktarmadan önce planlama yazılımında güncelleyin (schedule/F9).

---

## 2. Programı şablona aktarmak

### 2.1 Boş şablon

Boş bir şablon üretmek için (proje klasöründe, sanal ortam açıkken):

```
python -m reader.make_template C:\Programlar\bos_sablon.xlsx
```

Şablonda üç sayfa vardır: **Project**, **Activities**, **Relationships**. Başlıklar 1. satırdadır, veriler 2. satırdan
başlar. Sütunların sırası önemli değildir; fazladan sütunlar ve sayfalar yok sayılır.

| Sayfa | Sütun | Boş olabilir mi |
| --- | --- | --- |
| Project | Project Name, Data Date | hayır |
| Activities | Activity ID, Activity Name, Activity Type, Status, Duration | hayır |
| Activities | Start, Finish, Actual Start, Actual Finish, Total Float, Constraint Type, Baseline Finish, Resource | evet |
| Relationships | Predecessor, Successor, Relationship Type | hayır |
| Relationships | Lag | evet (boş = 0) |

19 sütunun **hepsinin başlığı** bulunmalıdır; "boş olabilir" yazan sütunların yalnızca hücreleri boş kalabilir.
Project sayfası iki biçimde olabilir: 1. satırda başlıklar, 2. satırda değerler; ya da A sütununda başlıklar,
B sütununda değerler. Ayrıntılar ve bütün kabul edilen yazımlar: `reader/TEMPLATE.md`.

### 2.2 Primavera P6'dan

1. Activities görünümünde bir layout açın ve şu sütunları ekleyin: Activity ID, Activity Name, Activity Type,
   Activity Status, Original Duration, Start, Finish, Actual Start, Actual Finish, Total Float, Primary Constraint,
   BL Project Finish, Resources.
2. Süre ve bolluk birimini **gün** yapın (Edit → User Preferences → Time Units). Saat cinsinden süreler okunmaz.
3. Tabloyu seçip Excel'deki **Activities** sayfasına yapıştırın. P6 başlıkları (ör. "Activity Status",
   "Primary Constraint", "BL Project Finish") olduğu gibi kabul edilir; yeniden adlandırmanız gerekmez.
4. Relationships görünümünden Predecessor, Successor, Relationship Type ve Lag sütunlarını **Relationships**
   sayfasına yapıştırın. `PR_FS` gibi P6 yazımları kabul edilir.
5. **Project** sayfasına proje adını ve data date'i yazın.

P6'nın tarihlere eklediği "A" (gerçekleşen) ve "*" (kısıtlı) işaretleri sorun değildir: `01-Nov-26 A` okunur.

### 2.3 MS Project'ten

1. Görev tablosuna şu sütunları ekleyin: Unique ID, Name, Duration, Start, Finish, Actual Start, Actual Finish,
   Total Slack, Constraint Type, Baseline Finish, Resource Names.
2. MS Project'te **tür** ve **durum** sütunu yoktur. Activities sayfasında `Activity Type` (Task, Milestone,
   Level of Effort, Summary) ve `Status` (Not Started, In Progress, Complete) sütunlarını doldurun.
3. MS Project öncülleri tek bir sütunda verir (`12FS+2 days`). Relationships sayfasına her ilişkiyi ayrı bir
   satır olarak yazın: Predecessor, Successor, Relationship Type, Lag.
4. Boş tarihler için MS Project'in yazdığı `NA` sorun değildir, boş sayılır.

### 2.4 Kabul edilen değerler

| Ne | Kabul edilen | Kabul edilmeyen |
| --- | --- | --- |
| Süre, bolluk, lag | `12`, `12.5`, `12,5`, `12d`, `12 days`, `12 gün`, `12 iş günü`; bolluk ve lag için `-3` | Saat (`12h`), takvim günü (`12 ed`), hafta, ay, tahmini süre (`12 days?`), negatif süre |
| Tarih | Excel tarih hücresi, `2026-11-01`, `01.11.2026`, `01-Nov-26`, `01-Nov-26 A` | `01/11/2026` (gün/ay sırası belirsiz) |
| Tür | Task, Task Dependent, Resource Dependent, Milestone, Start/Finish Milestone, Level of Effort, LOE, Summary, WBS Summary, Görev, Kilometre Taşı, Özet | Diğerleri |
| Durum | Not Started, In Progress, Started, Complete, Completed, Başlamadı, Devam Ediyor, Tamamlandı | Diğerleri |
| İlişki türü | FS, SS, FF, SF, PR_FS, Finish to Start … | Diğerleri |
| Activity ID | Harf, rakam, `_`, `-`, `.` (boşluklar silinir) | Türkçe harf, `/`, `#`, `&` |

Büyük/küçük harf fark etmez. Araç emin olmadığı bir değeri **tahmin etmez**: okunamayan hücreyi bildirir.

---

## 3. Aracı çalıştırmak

Bir PowerShell penceresi açın ve proje klasörüne geçin:

```
cd C:\Users\<kullanıcı>\Documents\GitHub\schedule_quality_checker
.venv\Scripts\Activate.ps1
```

Bütün seçenekleri ve örnek komutları görmek için:

```
python -m cli --help
```

### 3.1 Tek dosya

```
python -m cli C:\Programlar\proje_kasim.xlsx
```

Araç raporu dosyanın yanındaki `audit_reports` klasörüne `proje_kasim_audit.xlsx` adıyla yazar ve yolunu ekrana
basar. Başka bir klasör için `--out`:

```
python -m cli C:\Programlar\proje_kasim.xlsx --out C:\Raporlar
```

### 3.2 Bir klasördeki bütün programlar

```
python -m cli C:\Programlar\Kasim
```

Klasördeki her `.xlsx` dosyası ayrı denetlenir ve kendi raporunu alır; `folder_summary.xlsx` bütün dosyaları
tek tabloda listeler (dosya, proje, data date, rapor, başarısız kontroller, hata). Hatalı bir dosya diğerlerini
durdurmaz; özette hatasıyla görünür. Excel'in açık dosyalar için bıraktığı `~$` ile başlayan dosyalar atlanır.

Varsayılan iş parçacığı sayısı dosya sayısına göre en fazla 4'tür; `--workers N` ile değiştirilir:

```
python -m cli C:\Programlar\Kasim --workers 2
```

Dosyaların okunması ve raporların yazılması paralel yürür; denetim adımı dosyalar arasında sırayla çalışır.
Araç her dosya bittikçe ilerlemeyi ekrana yazar (`[1/3] proje_a.xlsx ...`) ve en sonda `folder_summary.xlsx`'in
yolunu basar.

### 3.3 Çıkış kodları

| Kod | Anlamı |
| --- | --- |
| 0 | Denetim tamamlandı, rapor yazıldı (klasörde: bütün dosyalar). Kontroller `Fail` verse bile kod 0'dır: `Fail` programın kusuru, aracın hatası değildir |
| 1 | Şablon okunamadı, kural dosyası bulunamadı ya da bozuk, ya da klasörde en az bir dosya hatalı; tek dosyada **rapor yazılmaz** |
| 2 | Yol yok, `.xlsx` değil ya da komut yanlış yazıldı (ör. `--workers 0`) |

---

## 4. Hata mesajları

Şablonda bir sorun varsa araç durur, **bütün sorunları birlikte** listeler ve rapor yazmaz. Yanlış bir rapor,
hiç rapor olmamasından kötüdür.

**Eksik sayfa ya da sütun.** Araç hiçbir satırı okumadan durur:

```
The programme template cannot be read; no report was written.
Missing column: Predecessor (sheet Relationships)
```

Ne yapmalı: başlığı ekleyin ya da yazımını bölüm 2.4 ve `reader/TEMPLATE.md` bölüm 3 ile karşılaştırın.

**Okunamayan hücre.** Sayfa, satır ve sütunla bildirilir (satır numarası Excel'deki satırdır):

```
Unreadable cell: Activities!Duration row 37: Value '12h' is in hours; export durations in working days.
Unreadable cell: Activities!Start row 52: Date '01/11/2026' is ambiguous (day/month order); use 2026-11-01 or 01.11.2026.
Unreadable cell: Relationships!Successor row 14: Activity ID 'Z9999' is not on the Activities sheet.
```

| Mesaj | Sebep | Çözüm |
| --- | --- | --- |
| `is in hours` | Süre saat cinsinden | P6/MS Project'te süre birimini gün yapıp yeniden aktarın |
| `is ambiguous (day/month order)` | Eğik çizgili metin tarih | Hücreyi tarih biçimine çevirin ya da `01.11.2026` yazın |
| `is not on the Activities sheet` | İlişki, Activities'te olmayan bir işe bağlı | Eksik işi ekleyin ya da ilişkiyi silin |
| `appears more than once` | Aynı Activity ID iki satırda | Kimlikleri tekilleştirin |
| `Unknown status` / `Unknown activity type` | Listede olmayan değer | Bölüm 2.4'teki değerlerden birini kullanın |
| `both mean 'Duration'` | Aynı alan için iki sütun (ör. Duration ve Original Duration) | Birini silin |
| `Date is empty` (Data Date) | Project sayfasında data date yok | Data date'i yazın; tarih kontrolleri ona göre yapılır |

---

## 5. Raporu okumak

Rapor üç sayfalık bir Excel dosyasıdır.

**Summary** (proje müdürü için). Üstte proje adı, data date, aktivite ve ilişki sayısı, kullanılan kural
dosyaları ve raporun tarihi. Altında her kontrol için bir satır:

| Sütun | Anlamı |
| --- | --- |
| Check, Name | Kontrol numarası ve adı |
| Value | Ölçülen değer: 1–11'de yüzde, 14'te indeks |
| Threshold | Eşik (kural dosyasından) |
| Result | `Pass`, `Fail` ya da `Not Applicable` |
| Offending | Bulgu sayısı |
| Applicable | Kontrolün bu programa uygulanıp uygulanamadığı |

`Not Applicable` bir başarı değildir: kontrol için veri yoktur. Örneğin Baseline Finish sütunu boşsa kontrol
11 ve 14 uygulanamaz.

**Findings** (planlama mühendisi için). Her bulgu bir satır: kontrol, hedef türü (Activity ya da Relationship),
hedef (Activity ID ve adı, ya da "öncül → ardıl (tür, lag)"), ölçülen değer ve mesaj. Bu sayfayı yükleniciye
yorum olarak gönderebilirsiniz. Bulgu yoksa yalnızca başlık satırı vardır.

**Method.** Her kontrolün eşiği, karşılaştırması ve sayma kuralı; altında değerlerin dışa aktarıldığı gibi
alındığı ve programın yeniden hesaplanmadığı notu.

---

## 6. Eşikleri değiştirmek

Eşikler kodda değil, `shapes/` klasöründeki kural dosyalarındadır. Firmanızın kendi eşikleri için dosyaların
**kopyasıyla** çalışın; asıl dosyaları değiştirmeyin.

1. `shapes\dcma_1_5.ttl` ve `shapes\float_date_resource_shapes.ttl` dosyalarını örneğin `C:\Esikler\` altına
   kopyalayın.
2. Kopyayı bir metin düzenleyiciyle (Not Defteri, VS Code) açın.
   - **Oran eşiği** (ör. kontrol 1'in %5'i): ilgili `sched:CheckN` düğümündeki `sched:thresholdPercent 5.0`
     değerini değiştirin. Kontrol 14 için `sched:thresholdIndex 0.95`.
   - **Gün sınırı** (kontrol 6 ve 8'in 44 günü): ilgili shape'teki `sh:maxInclusive 44` değerini değiştirin.
3. Aracı kopyayla çalıştırın:

   ```
   python -m cli C:\Programlar\proje_kasim.xlsx --shapes C:\Esikler\dcma_1_5.ttl C:\Esikler\float_date_resource_shapes.ttl
   ```

Raporun Method sayfası kullanılan eşikleri gösterir; Summary'deki kural dosyası adları hangi kopyanın
kullanıldığını belli eder.

Kopyada on iki kontrolün tanımlarının hepsi bulunmalıdır. Kural dosyası bulunamazsa, geçerli bir Turtle dosyası
değilse ya da gerekli kontrol tanımları eksikse araç bir hata mesajı yazar, **rapor yazmaz** ve `1` ile çıkar
(K-012). Klasör modunda o dosyanın satırı `folder_summary.xlsx`'te hatasıyla görünür. Bu yüzden kopyada yalnızca
sayıları değiştirin, satır silmeyin.

---

## 7. Sık sorulanlar

**Rapor yazılmadı, ekranda "Missing column" var.** Şablonda bir başlık eksik ya da tanınmayan bir yazımla. Bölüm 4.

**Kontrol 11 ve 14 Not Applicable.** Baseline Finish sütunu boş. Programı baseline ile aktarın.

**Kontrol 9 beklenmedik bulgular veriyor.** Data date'i ve gerçekleşen tarihleri kontrol edin; program dışa
aktarılmadan önce güncellenmemiş olabilir.

**Bir P6/MS Project başlığı tanınmıyor.** `reader/TEMPLATE.md` bölüm 3'teki yazımlardan birini kullanın ya da
ekibe bildirin; yeni yazımlar ekip kararıyla eklenir (K-005).

**Gerçek programlar repoya konur mu?** Hayır. Programlar gizlidir; repoda yalnızca sentetik dosyalar bulunur.
Raporları da repoya koymayın.
