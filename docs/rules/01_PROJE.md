# 01 — Proje: amaç, kapsam, hedefler

Kural seti sürüm 1.3 · 2026-12-09

Bu dosyanın tek amacı: Schedule Quality Checker'ın **ne olduğunu, ne yaptığını ve ne yapmadığını**
tanımlamak. Kaynak: `proposal/proposal.json` (SEN0414 Advanced Programming, 2026-2027 Güz, proposal).
Bu dosya ile proposal çelişirse proposal geçerlidir; çelişkiyi üyeye bildir.

## 1. Tek cümleyle

Schedule Quality Checker, yüklenicinin Excel şablonuna aktarılmış iş programını okuyan, onu bir RDF
grafiğine çeviren, DCMA 14 noktalı değerlendirmenin on iki kontrolünü SHACL kuralları ve SPARQL
sorgularıyla uygulayan ve planlama mühendisine her bulguyu aktivite aktivite listeleyen bir Excel raporu
üreten bir Python komut satırı aracıdır.

## 2. Kimin için

| Kim | Ne yapar |
| --- | --- |
| **Müşteri:** Entegre Project Management, planlama ve proje kontrol ekibi (12 Ekim 2026 yüz yüze görüşme) | Aracı ister; şablonu ve raporun biçimini onaylar |
| **Planning engineer** (planlama mühendisi) | Yüklenicinin programını şablona aktarır, aracı bir dosyada ya da klasörde çalıştırır, bulguları inceleyip yükleniciye yanıt yazar (ayda bir, ofis bilgisayarı) |
| **Project manager** (proje yöneticisi) | Raporun Summary sayfasını okuyup programı kabul eder ya da geri gönderir (ayda bir, ofis bilgisayarı) |

Çözülen sorun: bugün her güncel program gözle incelenir; mühendis aktivite tablosunu filtreleyip
bağlantısız işleri, sert kısıtları, negatif float'ı ve açıklanmamış lag'leri elle arar. DCMA oranlarını
büyük bir programda elle saymak yavaştır, hataya açıktır ve iki mühendis aynı şekilde saymaz.

## 3. Sistem ne yapar

Proposal'daki aktivite ve sıra modeli. Her adımın sahibi `02_MIMARI_SOZLESMELER.md` bölüm 2'dedir.

1. Planlama mühendisi programı şablona (`Project`, `Activities`, `Relationships` sayfaları) aktarır ve
   aracı bir dosyaya ya da bir klasöre çalıştırır. Klasörde her dosya kendi thread'inde işlenir.
2. Reader çalışma kitabını açar. Gerekli bir sayfa ya da sütun yoksa durur ve **eksikleri adıyla** söyler;
   rapor yazılmaz.
3. Reader her değeri temizler (`12`, `12d`, `12 gün` gibi biçimler kabul edilir). Okunamayan hücre
   sayfası ve satırıyla bildirilir.
4. Satırlar bir RDF grafiğine çevrilir (Mapper, RDFLib).
5. pySHACL grafiği shape'lere göre doğrular: her ihlal bir bulgudur (Finding).
6. SPARQL sorguları her kontrolün oranını ve Baseline Execution Index'i (BEI) hesaplar. Baseline finish
   sütunu boşsa kontrol 11 ve 14 **Not Applicable** olur, "Pass" olmaz.
7. Rapor yazıcı Excel raporunu üretir: Summary, Findings, Method sayfaları. Klasör verildiyse ayrıca
   bir klasör özet tablosu yazılır.
8. Araç raporun yolunu ekrana yazar.

On iki kontrol: 1 Logic, 2 Leads, 3 Lags, 4 Relationship types, 5 Hard constraints, 6 High float,
7 Negative float, 8 High duration, 9 Invalid dates, 10 Resources, 11 Missed activities, 14 BEI.
12 (Critical path test) ve 13 (Critical path length index) kapsam dışıdır (bölüm 5).

## 4. Kapsamdakiler (deliverable'lar)

| No | Deliverable | Alan | Tür |
| --- | --- | --- | --- |
| D1 | Sütun kontrollü ve düzenli ifadelerle değer temizleyen Excel şablonu ve reader | A1 Template reading | İşlevsel |
| D2 | Hata tohumlanmış sentetik program üreteci ve otomatik testler | A1 Template reading | İşlevsel olmayan |
| D3 | Program sözlüğü ve Excel'den RDF'e eşleme | A2 Programme graph and rules | İşlevsel |
| D4 | On bir kontrol için SHACL shape'leri; oranlar ve BEI için SPARQL sorguları | A2 Programme graph and rules | İşlevsel |
| D5 | 1.000 aktiviteli bir program 30 saniyenin altında kontrol edilir | A2 Programme graph and rules | İşlevsel olmayan |
| D6 | Summary, Findings ve Method sayfalı Excel audit raporu | A3 Report and command line | İşlevsel |
| D7 | Tek dosyayı ya da bütün bir klasörü kontrol eden komut satırı aracı | A3 Report and command line | İşlevsel |
| D8 | Her bulgu kuralına ve aktivitesine ya da bağlantısına kadar izlenir | A3 Report and command line | İşlevsel olmayan |

Alanlar ve klasörleri: A1 `reader/`, A2 `graph/` ve `shapes/`, A3 `report/` ve `cli/`. Testler `tests/`.

## 5. Kapsam dışı — bunları yapma, üye istese de önce uyar

| Yapılmayacak | Neden |
| --- | --- |
| Programı yeniden hesaplamak (CPM), kritik yol testi (kontrol 12) ve kritik yol uzunluk indeksi (kontrol 13) | Planlama yazılımının hesap motoru gerekir; diğer on iki kontrol için dışa aktarılan değerler yeter |
| XER, MPP ya da MS Project XML dosyalarını doğrudan okumak | Her biçim ayrı bir parser ister; P6 de MS Project de aktivite tablosunu Excel'e aktarabilir |
| Revizyon karşılaştırma, trend grafikleri, web arayüzü, veritabanı | Tek seferde bir dosya kontrol etmek ihtiyacı karşılıyor; aracı tek bir mühendis tek bir bilgisayarda çalıştırır |
| Programı düzeltmek ya da ona geri yazmak | İnceleyen bağımsız kalmalı; düzeltme yüklenicinin işidir |
| Gecikme analizi, süre uzatımı değerlendirmesi | Kural kontrolünün ötesinde uzman ve sözleşmesel yargı ister |
| Gerçek proje programlarını repoya koymak | Programlar gizlidir; repoda yalnızca sentetik dosyalar durur |

Bu maddelerden türeyen, her modül için geçerli yasaklar:

- Kod programın tarihlerini, float'ını ya da kritik yolunu **hesaplamaz**; değerleri dışa aktarıldığı gibi alır.
- Araç **bilgisayarın dışına veri göndermez**: ağ çağrısı, telemetri, bulut servisi, dil modeli çağrısı yok.
- Girdi dosyasına hiçbir şey yazılmaz; rapor her zaman ayrı bir dosyadır.
- Gerçek bir programın kendisi, ekran görüntüsü, aktivite adları ya da firma adıyla bir parçası repoya,
  test verisine, commit mesajına, PR'a ya da issue'ya girmez. Doğrulama için tek bir anonimleştirilmiş
  program yalnızca yerelde kullanılır (`07` K-007).
- On iki kontrolün dışında yeni kontrol, puanlama, düzeltme önerisi ya da "otomatik onay" eklenmez.
  Araç kabul ya da ret kararı vermez; kararı proje yöneticisi verir.
- Ürün kodu yalnızca `reader/`, `graph/`, `shapes/`, `report/`, `cli/` ve `tests/` altında durur (O4).

## 6. Hedefler ve ölçüler

| Goal | Objective | Nasıl ölçülür | Şimdi | Hedef |
| --- | --- | --- | --- | --- |
| G1 Hatalı programlar kabul edilmeden yakalanır | O1 Seeded defects detected | Sentetik test programlarına tohumlanan hatalardan Findings sayfasında görünenlerin oranı | %0 | ≥ %95 |
| G2 Kontrollerin ihtiyaç duyduğu her şablon sütunu güvenilir okunur | O2 Template columns read without manual editing | Örnek dosyalarda reader'ın kabul ettiği gerekli sütun sayısı, 19 sütun üzerinden | 0 | 19 |
| G3 Planlama mühendisi yükleniciye gönderilmeye hazır bir rapor alır | O3 Report sheets produced automatically | Aracın elle düzenleme olmadan yazdığı rapor sayfaları (Summary, Findings, Method) | 0 | 3 |
| G4 Üç kapsam alanının dışında iş yapılmaz | O4 Commits outside the scope areas | Kapsam klasörleri dışındaki dosyaları değiştiren commit'leri sayan `git log` sorgusu (kesin hâli `07` K-004) | 0 | 0 (korunur) |

Ölçümün sahipleri: O1 Mehmet, O2 Aysu, O3 Arda Özcan, O4 Arda Özcan (sorgu) ve Arda Çiftçi (repo).

## 7. Story'ler

Proposal'daki sırayla numaralandırılır. Testler ve commit'ler bu numaraları kullanır.

| No | Epic | Rol | İstek | Kabul kriteri (Given / When / Then) |
| --- | --- | --- | --- | --- |
| S1 | E1 | Planning engineer | Şablona aktarılmış programı düzenlemeden yüklemek | Bütün gerekli sütunları olan bir şablon → araç çalışınca her aktivite ve ilişki okunur, sayıları raporda görünür |
| S2 | E1 | Planning engineer | Gerekli sütun eksikse ya da hücre okunamıyorsa açık bir mesaj | Predecessor sütunu olmayan şablon → araç durur, eksik sütunu adıyla söyler, rapor yazmaz |
| S3 | E2 | Planning engineer | Mantık kontrolleri (eksik bağlantı, lead, lag, ilişki türü) her aktiviteye uygulansın | Bir aktivitenin ardılı yok, bir bağlantının lag'i negatif → kontrol 1 ve 2 kalır ve tam olarak bu iki öğeyi listeler |
| S4 | E2 | Planning engineer | Float, süre, kısıt, tarih ve kaynak kontrolleri uygulansın | 61 gün total float'lı bir aktivite ve Must Finish On kısıtlı bir aktivite → kontrol 6 ve 5 bu aktiviteleri değerleriyle listeler |
| S5 | E2 | Planning engineer | Kural dosyasında bir eşiği değiştirebilmek | High float eşiği 44'ten 30 güne düşürülür, programda 35 gün float'lı aktivite var → kontrol 6 o aktiviteyi listeler |
| S6 | E3 | Project manager | Her kontrol için geçti/kaldı gösteren bir Summary sayfası | Kontrol edilmiş program → raporu açınca Summary her kontrolü değeri, eşiği ve Pass, Fail ya da Not Applicable ile gösterir |
| S7 | E3 | Planning engineer | Bir klasördeki bütün programları tek seferde kontrol etmek | Üç şablonlu klasör → her dosyanın kendi raporu olur, tek bir özet tablo üçünü listeler |

Epic'ler: E1 "Read the programme reliably" (O2), E2 "Check the programme against the DCMA rules" (O1),
E3 "Report the findings to the planning engineer" (O3).

Proposal'daki test senaryoları (testleri zorunlu):

| Tür | Senaryo |
| --- | --- |
| Nominal | Hatasız 200 aktiviteli sentetik program → on iki kontrolün hepsi geçer, Findings sayfası boş |
| Rejection | Relationships sayfasında predecessor sütunu yok → araç durur, eksik sütunu adıyla söyler, rapor yazmaz |
| Boundary | Total float'ı tam 44 iş günü olan aktivite → kontrol 6 bulgu vermez; 45 günde verir |
| Absent | Baseline finish sütunu boş → kontrol 11 ve 14 "Not Applicable" raporlanır, "Pass" değil |

## 8. Definition of Done

Bir iş, aşağıdakilerin hepsi doğruysa bitmiştir:

1. Bütün testler CI'da geçer (her push'ta GitHub Actions). CI `main`'e girene kadar `04` bölüm 6'daki yerel test kuralı geçerlidir.
2. Story'nin kabul kriterinin geçen bir testi vardır ve testin adında story geçer (`test_s3_...`).
3. Örnek grafik shape'lere uyar (pySHACL raporu test çıktısında) ve rapor Excel'de açılır (bir örnek rapor sürüme eklenir).

## 9. Sözlük

| Terim | Anlamı |
| --- | --- |
| Programme | Yüklenicinin iş programı; şablonun üç sayfasındaki satırlar |
| Template | Üç sayfalı Excel girdi şablonu: `Project`, `Activities`, `Relationships` |
| Activity | İş kalemi: türü, durumu, süresi, tarihleri, total float'ı, kısıtı, baseline finish'i, kaynağı olan satır |
| Relationship | İki aktivite arasındaki predecessor–successor bağlantısı; türü (FS, SS, FF, SF) ve lag'i var |
| Check | Kural dosyasındaki bir DCMA kuralı; eşiği ve sayım kuralı var |
| Finding | Bir kontrolün bir aktivite ya da bağlantı için sonucu: ölçülen değer ve mesaj |
| Data date | Programın güncellendiği tarih; tarih kontrolleri buna göre yapılır |
| Incomplete task | Türü Task olan ve durumu Complete olmayan aktivite; çoğu oranın paydası |
| BEI | Baseline Execution Index: tamamlanan işlerin, baseline'a göre bitmiş olması gerekenlere oranı |
| Not Applicable | Gereken veri olmadığı için hesaplanamayan kontrol sonucu (ör. baseline yok) |
| Seeded defect | Sentetik programa bilerek konmuş, hangi kontrolün yakalaması gerektiği bilinen hata |

## 10. 6 Aralık 2026 itibarıyla durum

Bir işin bitip bitmediğine her zaman `main`'e bakılır (`05` bölüm 1.1); bu tablo yalnızca bir başlangıç noktasıdır.
Son teslim 9 Aralık'tır (K-011).

| Parça | Durum (6 Aralık, `main`) |
| --- | --- |
| Kontrol 1–5 (Burak) | `main`'de; S3 kabul testi (#3), S5 eşik testleri (#12), kural dosyası hataları (#14) |
| Kontrol 6–11, BEI (Arda Çiftçi) | `main`'de; S4 (#9); D5 performansı 1.000 aktivitede 3,2 sn (#33) |
| Sözlük ve mapper (Eylem) | `main`'de; `graph/schedule.ttl` (#20), eşleme testleri (#29, #36); mimari belgesi (#19, #51); K-001 Verildi |
| `reader/` (Aysu) | `main`'de: `read_programme` (#16), boş şablon üretici (#38), O2 = 19/19 (#56). Başlıklar firmaca onaylandı (K-005 Verildi) |
| Sentetik program üreteci (Mehmet) | `main`'de: `generate_programme` (#27), `write_template` (#31), O1 ölçümü (#32), dört proposal senaryosu (#49), performans testi (#28, #44) |
| `cli/` (Esra) | `main`'de: tek dosya (#40) ve klasör modu (#55). Rapor yerine geçici yazıcı (`cli/_stubs.py`) kullanıyor |
| `report/` (Arda Özcan) | `main`'de: `write_report` ve Summary (#66); Findings ve Method PR #68'de. Rapor dili İngilizce (K-006 Verildi) |
| `README.md`, `pyproject.toml`, `.gitignore`, CI, PR şablonu (Arda Çiftçi) | `main`'de (#10, #11, #21) |
| Kural seti (Arda Özcan) | Repoda (#64); sürüm 1.2. 28 Kasım–6 Aralık arasında zip olarak kullanıldı |

`main`'de `python -m pytest -q` (6 Aralık, `aae3c94`): **492 passed**.

Proposal'ın work log'unda yapılmış görünen bazı işlerin repoda çıktısı yoktu (şablon sütun listesi, README,
mimari incelemesi, test planı, üreteç taslağı, müşteri görüşmesi notu, kapsam belgesi, story incelemesi).
Bunlar ilgili üyenin dosyasında bölüm 4.1'de `XXX-R1`, `XXX-R2` görevleri olarak yer alır; çoğu `main`'e girdi,
Arda Özcan'ın iki görevi (ARD-R1, ARD-R2) sürüyor.
