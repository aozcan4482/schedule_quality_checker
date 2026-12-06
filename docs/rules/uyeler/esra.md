# Üye dosyası — Esra Kaya (`esra`)

Kural seti sürüm 1.1 · 2026-12-06

Bu dosyanın tek amacı: **Esra'nın** rolünü, kapsamını, kurulumunu ve görevlerini tanımlamak.
Yalnızca Esra ile çalışan araç bu dosyayı uygular.

## 1. Roller

| | |
| --- | --- |
| İdari rol | Work-log steward: work log zincirini ve kayıt kurallarını haftalık denetler |
| Geliştirme rolü | Back-end developer |
| Lider olduğu process'ler | P07 Implementation, P12 Operation |
| Sahip olduğu modül | **Command line and folder mode** (`cli/`; E3, story S7, S2'nin kullanıcıya görünen kısmı) |
| İkincisi olduğu modül | Template reader (`reader/`) — Aysu'nun PR'larını inceler |
| Planlanan iş payı | %14 |
| Sorumlu olduğu ara teslim | 8 Aralık 12:00 (K-011): klasör modu (Arda Özcan'la birlikte) |

## 2. Kapsam

**Senin yolların:** `cli/`, `tests/test_cli.py`, `tests/test_s7_*.py`, `docs/analysis/esra-*.md`,
`docs/worklog/esra.md`.

**Dokunmayacakların:** diğer bütün yollar. CLI üç modülü sırayla çağırır ve başka bir şey yapmaz:
`reader.read_programme` → `graph.audit.audit_programme` → `report.write_report` (`02` bölüm 2'deki şema).
Kontrol çalıştırma, rapor biçimlendirme ya da değer temizleme CLI'nin işi değildir.

**Mevcut durum.** PR #1 (`esra/cli-inputs`, 18 Kas): `cli/__main__.py` içinde `select_workbooks` ve
`tests/test_cli.py`. Branch PR #2'den önce açıldığı için GitHub'da birçok dosya "silinmiş" gibi görünebilir;
gerçek fark yalnızca bu iki dosyadır ve merge temizdir.

## 3. Ek kurulum

`06_KURULUM.md` tamamlandıktan sonra ek kurulum yok (`pathlib`, `argparse`, `concurrent.futures` standart
kütüphanededir). Klasör modunu elle denemek için repo dışında bir klasöre üreteçle üç şablon yazdır (MMS-2'den sonra).

## 4. Görevler

### 4.1 Önce: proposal'da yapılmış görünen işler

| No | Görev | Çıktı ve kabul ölçütü | Eski kayıt | Bitiş |
| --- | --- | --- | --- | --- |
| ESR-R1 | Story'lerin ve kabul kriterlerinin incelemesi | `docs/analysis/esra-story-review.md`: S1–S7'nin her biri için kabul kriteri, belirsiz noktalar (ör. S2'de hücre hatasında durulur mu — K-010 ile cevaplandı; S7'de bir dosya hatalıysa ne olur), testin adı ve sahibi. Ekip grubunda paylaşılmış | #5 | 1 Ara |

Proposal kaydı #6 (pathlib ve ThreadPoolExecutor çalışması) PR #1'in koduyla ve klasör modu görevleriyle
kanıtlanır; ayrıca yeniden yapılmaz.

Bu görev de branch → PR → `main` yolundan geçer (`Task: ESR-R1 (done)`). Work log'a iki kayıt girilir
(`04_GIT_AKISI.md` bölüm 9.1): kanıtlı bir **Work** kaydı ve "Corrects entry no. 5" olan bir **Correction** kaydı.

### 4.2 Modül görevleri

| No | Görev | Kabul ölçütü | Bağımlılık | Bitiş |
| --- | --- | --- | --- | --- |
| ESR-1 | PR #1'i tamamla: Arda Özcan'ın review'una göre aynı branch'te düzelt; `main(argv)` imzası (`02` bölüm 5.6) | PR #1 `main`'de; `tests/test_cli.py` yeşil; `esra/cli-inputs` silinmiş | ARD-1 | 30 Kas |
| ESR-2 | Tek dosya akışı: `python -m cli <dosya.xlsx> [--out]` → reader → audit → rapor; rapor yolu ekrana | `tests/test_cli.py`'ye: sorunsuz dosya → `<out>/<ad>_audit.xlsx` ve çıkış 0; `TemplateError` → eksik sütun adı ekranda, rapor yok, çıkış 1 (S2'nin CLI tarafı); olmayan yol → çıkış 2 | ESR-1; reader ve rapor için `SQC-STUB` | 4 Ara |
| ESR-3 | Klasör modu ve `cli/summary.py` (`write_folder_summary`, `FolderRow`) | `tests/test_s7_folder.py`: üç şablonlu klasör → üç rapor ve `folder_summary.xlsx` üçünü listeler (S7); biri eksik sütunluysa iki rapor, özette o dosyanın `error`'u, çıkış 1. Dosyalar `ThreadPoolExecutor` ile işlenir, sonuç sırası dosya adına göre | ESR-2, MMS-2 | 8 Ara |
| ESR-4 | `--shapes` ve `--workers`; gerçek modüllere bağlanma (sahteleri silme) | `--shapes` ile verilen kopyada düşürülen eşik raporda görünür (S5'in CLI tarafı); `cli/_stubs.py` silinmiş; uçtan uca test yeşil | ESR-3, AYS-2, ARD-4 | 7 Ara |
| ESR-5 | Kullanım metni (P12 Operation) | `python -m cli --help` açıklayıcı; kullanım ve hata mesajları Aysu'nun kılavuzuna (`docs/guide/`) metin olarak iletilmiş | ESR-4 | 8 Ara 12:00 |

**Tasarım notları (aracın uyacağı):**

- Her thread tek bir dosyayı baştan sona işler (oku → kontrol et → yaz) ve bir `FolderRow` döndürür;
  thread'ler arasında paylaşılan değiştirilebilir liste ya da sözlük yok. Sonuçlar ana thread'de toplanır.
- Bir dosyadaki hata (`TemplateError` ya da beklenmeyen hata) yalnızca o dosyanın satırına yazılır; diğer
  dosyalar devam eder. Beklenmeyen hata sessizce yutulmaz: özetin `error` sütununda ve ekranda görünür.
- Ekrana her dosya için bir ilerleme satırı (`[2/3] programme_b.xlsx ... Fail (checks 1, 6)`), sonunda özetin yolu.
- Girdi dosyasına ve klasörüne rapor dışında hiçbir şey yazılmaz; `~$` ile başlayan Excel kilit dosyaları atlanır (PR #1).
- Gerçek modüller `main`'e girene kadar `cli/_stubs.py` içinde `SQC-STUB` işaretli sahte `read_programme` ve
  `write_report` kullan; imzaları `02` bölüm 5.4 ve 5.5 ile birebir aynı.

## 5. Başkalarına sağladıkların

| Kime | Ne | Ne zaman |
| --- | --- | --- |
| Herkes | `python -m cli` (uçtan uca çalışan araç) | 4 Ara tek dosya, 9 Ara klasör |
| Arda Özcan | Doğrulama oturumu için çalışan araç | 7 Ara |
| Aysu | Kılavuz için kullanım ve hata metinleri | 8 Ara 12:00 |

## 6. Başkalarından beklediklerin

| Kimden | Ne | Hazır değilse |
| --- | --- | --- |
| Aysu | `reader.read_programme`, `reader.errors.TemplateError` | `SQC-STUB` |
| Burak | `graph.audit.audit_programme`, `SHAPES_FILES` (hazır) | — |
| Arda Özcan | `report.write_report`; PR #1 review'u | `SQC-STUB`; review 48 saati geçtiyse başka bir üyeden iste |
| Mehmet | `tests.synthetic.write_template` (klasör testinin şablonları) | Testte openpyxl ile kurulan şablon |

## 7. İdari görevler

- **Work-log steward:** her cuma Workbench'te `proposal/proposal.json`'ı aç ve log denetimine bak: zincir sağlam mı,
  "five entries within ten minutes", aynı açıklama, 12 saati aşan gün var mı; her üyenin bu hafta kaydı var mı.
  Sonucu ekip grubuna tek satırla yaz; sorun varsa ilgili üyeye ve Arda Özcan'a.
- **Reviewer:** Aysu'nun `reader/` PR'larında ikinci reviewer'sın.

## 8. Work log için tipik process'ler

P07 (CLI kodu), P12 (kullanım, işletim), P09 (CLI testleri). En az iki farklı process'te kayıt gir.
