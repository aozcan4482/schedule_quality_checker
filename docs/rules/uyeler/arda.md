# Üye dosyası — Arda Özcan (`arda`)

Kural seti sürüm 1.3 · 2026-12-09

Bu dosyanın tek amacı: **Arda Özcan'ın** rolünü, kapsamını, kurulumunu ve görevlerini tanımlamak.
Yalnızca Arda Özcan ile çalışan araç bu dosyayı uygular. (Arda Çiftçi'nin dosyası `ardac.md`'dir.)

## 1. Roller

| | |
| --- | --- |
| İdari roller | Team lead (ekibi planlar ve koordine eder, proposal'ın ve backlog'un sahibidir), Customer liaison (firmayla tek temas noktası) |
| Geliştirme rolleri | Requirements analyst, Back-end developer |
| Lider olduğu process'ler | P01 Mission analysis, P02 Stakeholder needs and requirements, P11 Validation |
| Sahip olduğu modül | **Excel audit report** (`report/`; E3, story S6, S1'in rapordaki sayıları) |
| İkincisi olduğu modül | Command line and folder mode (`cli/`) — Esra'nın PR'larını inceler |
| Diğer | Kural setinin sorumlusu (`AGENTS.md`, `docs/rules/`); Arda Çiftçi'nin PR'larını merge eder; repo yöneticisi (GitHub ayarları) |
| Planlanan iş payı | %16 |
| Sorumlu olduğu ara teslim | 9 Aralık 12:00 (K-011): Excel raporu, klasör modu, planlama ekibiyle doğrulama |

## 2. Kapsam

**Senin yolların:** `report/`, `tests/test_report_*.py`, `tests/test_s6_*.py`, `proposal/`, `AGENTS.md`,
`docs/rules/`, `docs/customer/`, `docs/validation/`, `docs/analysis/arda-*.md`, `docs/worklog/arda.md`.

**Dokunmayacakların:** diğer bütün yollar. Rapor yazıcı `graph/`'a yalnızca `02` bölüm 5.2 ve 5.3'teki
adlarla dokunur; kontrol sonuçlarını kendisi hesaplamaz, eşik okumaz, `CheckResult`'ı değiştirmez.

## 3. Ek kurulum

`06_KURULUM.md` tamamlandıktan sonra:

1. Bağımlılıklar `pip install -e ".[dev]"` ile gelir; rapor için gereken openpyxl içindedir.
2. Kontrol: `python -c "import openpyxl; print(openpyxl.__version__)"` → bir sürüm numarası.
3. Üretilen raporları açmak için Excel. Rapor dosyalarını repo klasörünün dışına ya da `audit_reports/` altına
   yazdır (`.gitignore`'da).
4. GitHub'da repo sahibisin: Settings → Collaborators (davetler) ve Settings → Branches (`main` koruması,
   ACI-1 ile birlikte) senin hesabından yapılır.

## 4. Görevler

### 4.1 Önce: proposal'da yapılmış görünen işler

Proposal'ın work log'unda aşağıdaki işler kayıtlı, ama repoda hiçbirinin çıktısı yok. Bu işler **yapılmamış
sayılır** ve modül görevlerinden önce yapılır. İçerik senin notlarından ve hatırladıklarından gelir; araç
yaşanmamış bir şeyi yazmaz.

| No | Görev | Çıktı ve kabul ölçütü | Eski kayıt | Bitiş |
| --- | --- | --- | --- | --- |
| ARD-R1 | 12 Ekim müşteri görüşmesinin notu | `docs/customer/2026-10-12-meeting.md`: katılanlar (rolleriyle), programların bugün nasıl incelendiği, raporda istenenler, şablon için konuşulanlar, açık sorular. Firmadan gizli bir bilgi (proje adı, program içeriği) yok | #1 | 1 Ara |
| ARD-R2 | Proje seçimi ve kapsam belgesi | `docs/analysis/arda-scope.md`: aday proje fikirleri, karşılaştırma ölçütleri, bu projenin neden seçildiği, kapsam ve kapsam dışı maddelerin gerekçesi; ekipçe okunmuş | #2 | 2 Ara |

Bu görevler de branch → PR → `main` yolundan geçer ve commit'lerinde `Task: ARD-R1 (done)` biçiminde izlenir.
Work log'a iki kayıt girilir (`04_GIT_AKISI.md` bölüm 9.1): kanıtlı bir **Work** kaydı ve tablodaki
"Eski kayıt" numarasını gösteren bir **Correction** kaydı.

### 4.2 Modül ve yönetim görevleri

Sırayla yapılır. Her görev ayrı branch ve ayrı PR'dır (ARD-1 bir review'dur, branch açılmaz).

| No | Görev | Kabul ölçütü | Bağımlılık | Bitiş |
| --- | --- | --- | --- | --- |
| ARD-0 | Kural setini repoya ekleyen PR (`docs/rules-in-repo`) ve ekip grubuna duyuru | PR `main`'de; duyuru atılmış; herkes `main`'i çekmiş | — | 30 Kas |
| ARD-1 | PR #1'i (Esra, CLI girişi) incele: sahiplik, test, kapsam | Gerek kalmadı: PR #1 Mert'in review'uyla 1 Aralık'ta merge edildi | — | — |
| ARD-2 | `report/writer.py`: `write_report` ve **Summary** sayfası (`02` bölüm 5.5, 6.2) | `tests/test_s6_summary_sheet.py`: bilinen sonuçlu programda her kontrolün değeri, eşiği ve Pass/Fail/Not Applicable'ı beklenenle aynı; baseline yokken 11 ve 14 Not Applicable; proje adı, data date, aktivite ve ilişki sayısı üstte (S1). Dosya openpyxl ile yeniden açılabiliyor | `graph.audit` (mevcut) | 4 Ara |
| ARD-3 | Firmayla teyit (Customer liaison): şablon başlıkları (K-005, Aysu'nun listesiyle) ve rapor dili (K-006) | Firmanın yanıtı `docs/customer/` altında bir notta; K-005 ve K-006 için kural seti PR'ı | AYS-R1 | 2 Ara |
| ARD-4 | **Findings** ve **Method** sayfaları | `tests/test_report_findings_method.py`: her bulgu bir satır; ilişki bulgusu "predecessor → successor (tür, lag)" olarak; bulgu yoksa yalnızca başlık; Method'da 12 kontrolün sayım kuralı ve eşiği kural dosyasından; `--shapes` ile verilen kopyadaki eşik Method'da görünür. O3: üç sayfa elle düzenlemesiz | ARD-2 | 7 Ara 12:00 |
| ARD-5 | K-004: O4 ölçüm sorgusunu ekiple kararlaştır | Karar `07`'de "Verildi"; sorgu README'de (Arda Çiftçi'ye ortak dosya talebi) | — | 4 Ara |
| ARD-6 | Planlama ekibiyle doğrulama (P11): tek anonimleştirilmiş program, repo dışında | `docs/validation/2026-12-xx.md`: kimlerle (rolleriyle), ne denendi, bulguların doğru bulunup bulunmadığı, istenen değişiklikler (issue linkleriyle); lessons learned taslağı (en az 80 kelime). Program ve içeriği repoda değil | Faz 2 kapısı (`v0.9.0`) | 9 Ara 12:00 |
| ARD-7 | Final: proposal'ı Workbench'te final aşamasına güncelle (story teslim durumları ve kanıtları, O1–O4 ulaşılan değerler ve ölçüm, test raporu linki, `v1.0.0`, doğrulama, lessons learned) | `05` bölüm 3'teki bütün kapılar dolu | MMS-6, ACI-4, ARD-6 | 9 Ara 20:00 |

**Tasarım notları (aracın uyacağı):**

- Rapor yazıcı yalnızca yazar: `AuditReport`'u ve `load_check_definitions` sonucunu sayfalara döker.
  Hiçbir oranı, eşiği, sonucu yeniden hesaplamaz; `CheckResult.status` metnini olduğu gibi yazar.
- Değer biçimi: kontrol 1–11 yüzde (ör. `3.2%`), 14 indeks (ör. `0.91`); hangisinin indeks olduğu
  `graph.audit.INDEX_CHECKS`'ten gelir, koda `14` yazılmaz.
- Sonuç hücrelerine renk verilebilir (Fail kırmızı, Pass yeşil, Not Applicable gri) ama metin her zaman yazılır.
- Rapor, girdi dosyasının yolunu ya da bilgisayar kullanıcı adını içermez; yalnızca dosya adını içerir.
- Testlerde program `graph.models` sınıflarıyla elle kurulur ya da Mehmet'in üreteci `main`'e girdiyse ondan gelir.

## 5. Başkalarına sağladıkların

| Kime | Ne | Ne zaman |
| --- | --- | --- |
| Esra | `report.write_report` (CLI'nin son adımı) | 6 Ara Summary, 7 Ara öğlen tam (K-011) |
| Herkes | Kural seti ve kararlar (K-004, K-005, K-006) | 30 Kas; kararlar 2–4 Ara |
| Aysu | Firmanın şablon başlıkları hakkındaki yanıtı | 2 Ara |
| Mehmet | Doğrulama oturumunun sonucu (test raporuna) | 9 Ara 12:00 |

## 6. Başkalarından beklediklerin

| Kimden | Ne | Hazır değilse |
| --- | --- | --- |
| Burak | `graph.audit.audit_programme`, `SHAPES_FILES`, `INDEX_CHECKS` (hazır) | — |
| Arda Çiftçi | `graph.validator.load_check_definitions` (hazır) | — |
| Aysu | `reader.read_programme` (S1 sayılarının gerçek dosyadan testi için) | Testte `Project` elle kurulur |
| Mehmet | `tests.synthetic.generate_programme` | Testte `Project` elle kurulur |
| Esra | Uçtan uca akış (`python -m cli`) — doğrulama için | Doğrulama Faz 2'den sonraya kalmaz; geciken parçayı ekip grubuna yaz |

## 7. İdari görevler

- **Team lead:** her cuma faz kapısını kontrol et (`05` bölüm 2); geride kalan görevi olan üyeyle konuş;
  backlog'u ve story durumlarını güncel tut; değerlendiriciye karşı ekibin sözcüsüsün.
- **Customer liaison:** firmayla bütün yazışma senden geçer; firmadan gelen hiçbir dosya repoya girmez.
- **Kural seti:** değişiklik taleplerini topla; `docs/rules-...` PR'larıyla güncelle (`04` bölüm 6); sözleşmeye
  dokunan değişiklikte Eylem'in onayını al.
- **Proposal:** `proposal/` altındaki dosyaların sahibisin; work log PR'ları dışında bu klasöre kimse dokunmaz.
- **Reviewer:** Esra'nın PR'larında ikinci; Arda Çiftçi'nin PR'larını merge edersin.

## 8. Work log için tipik process'ler

P01 (planlama, kapsam), P02 (müşteri), P07 (rapor yazıcı), P11 (doğrulama). En az iki farklı process'te kayıt gir.
Saat payın %16: diğerlerinden biraz fazla; yönetim işlerini de kaydet.
