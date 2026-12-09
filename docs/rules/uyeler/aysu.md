# Üye dosyası — Aysu Akdüzen (`aysu`)

Kural seti sürüm 1.3 · 2026-12-09

Bu dosyanın tek amacı: **Aysu'nun** rolünü, kapsamını, kurulumunu ve görevlerini tanımlamak.
Yalnızca Aysu ile çalışan araç bu dosyayı uygular.

## 1. Roller

| | |
| --- | --- |
| İdari rol | Documentation lead: kullanıcı kılavuzu, belgelerin tutarlılığı |
| Geliştirme rolleri | Back-end developer, Data engineer |
| Lider olduğu process | P03 System/software requirements definition |
| Sahip olduğu modül | **Template reader** (`reader/`; E1, story S1, S2; O2) |
| İkincisi olduğu modül | Excel audit report (`report/`) — Arda Özcan'ın PR'larını inceler |
| Planlanan iş payı | %14 |
| Sorumlu olduğu ara teslim | 13 Kasım: reader ve Excel'den RDF'e eşleme (**gecikmiş**; yeni hedef 4 Aralık) |

## 2. Kapsam

**Senin yolların:** `reader/`, `tests/test_reader_*.py`, `tests/test_s1_*.py`, `tests/test_s2_*.py`,
`docs/guide/`, `docs/analysis/aysu-*.md`, `docs/worklog/aysu.md`.

**Dokunmayacakların:** diğer bütün yollar. Reader'ın çıktısı `graph.models.Project`'tir (Eylem'in dosyası);
o sınıfları kullanırsın, değiştirmezsin. RDF'e eşleme (`programme_to_graph`) Eylem'indir.

Reader projenin en önündedir: okunmayan ya da yanlış okunan bir sütun bulgu gizler ya da uydurur (G2).
Bu yüzden iki şey senden beklenir: her temizleme kuralının testi olsun, ve emin olmadığın bir değeri
tahminle doldurma; `CellError` üret (K-010).

## 3. Ek kurulum

`06_KURULUM.md` tamamlandıktan sonra:

1. Bağımlılıklar `pip install -e ".[dev]"` ile gelir (openpyxl dahil).
2. Kontrol: `python -c "import openpyxl, re, pathlib; print('ok')"` → `ok`.
3. Deneme şablonlarını repo klasörünün dışında tut; testlerde şablonlar `tmp_path` altında üretilir.

## 4. Görevler

### 4.1 Önce: proposal'da yapılmış görünen işler

| No | Görev | Çıktı ve kabul ölçütü | Eski kayıt | Bitiş |
| --- | --- | --- | --- | --- |
| AYS-R1 | Reader'ın kabul edeceği şablon sütunlarının listesi | `reader/TEMPLATE.md`: üç sayfa, 19 gerekli sütun (`02` bölüm 6.1), her sütunun türü, boş olabilir mi, kabul edilen diğer başlık yazımları (P6, MS Project, Türkçe), kabul edilen değer biçimleri (`12`, `12d`, `12 gün`; tarih biçimleri; kanonik tür, durum, ilişki türü, kısıt adları). Arda Özcan'ın firmaya teyidi için hazır (K-005) | #4 | 1 Ara |

Proposal kaydı #3 (proposal'ın Workbench'e girilmesi) `proposal/` commit'leriyle kanıtlıdır; yeniden yapılmaz.

Bu görev de branch → PR → `main` yolundan geçer (`Task: AYS-R1 (done)`). Work log'a iki kayıt girilir
(`04_GIT_AKISI.md` bölüm 9.1): kanıtlı bir **Work** kaydı ve "Corrects entry no. 4" olan bir **Correction** kaydı.

### 4.2 Modül görevleri

| No | Görev | Kabul ölçütü | Bağımlılık | Bitiş |
| --- | --- | --- | --- | --- |
| AYS-1 | `reader/template.py` (`SHEETS`, `Column`, `COLUMNS`) ve `reader/clean.py` (`02` bölüm 5.4) | `tests/test_reader_clean.py`: `12`, `12d`, `12 d`, `12 days`, `12 gün` → 12.0; negatif float; Excel tarihi ve metin tarih; kanonik tür, durum, ilişki türü; altı sert kısıtın birebir yazımı (`02` bölüm 3); bilinmeyen değer → `ValueError`. `COLUMNS` 19 gerekli sütun içeriyor | AYS-R1 | 2 Ara |
| AYS-2 | `reader/errors.py` ve `reader/read.py`: `read_programme(path) -> Project` | `tests/test_s1_read_template.py`: bütün sütunları olan şablon → aktivite ve ilişki sayıları beklenenle aynı, ilişki sırası korunmuş. `tests/test_s2_missing_column.py`: predecessor sütunu olmayan şablon → `TemplateError`, `missing_columns` içinde `("Relationships", "Predecessor")`; okunamayan hücre → `CellError` sayfa ve satırıyla; olmayan Activity ID'yi gösteren ilişki → `CellError` (K-010) | AYS-1 | 4 Ara |
| AYS-3 | Başlık varyantları ve Project sayfasının iki biçimi; `python -m reader.make_template` | Firmanın onayladığı diğer yazımlarla (K-005) yazılmış şablon aynı `Project`'i verir; boş şablon üç sayfa ve 19 başlıkla açılır. O2: 19/19 | AYS-2, ARD-3 | 8 Ara |
| AYS-4 | O2 ölçümü | Üreteçle yazılmış şablonlarda (varsayılan ve diğer başlıklarla) reader'ın kabul ettiği gerekli sütun sayısı; sonuç ve yöntem Mehmet'in test raporuna | AYS-3, MMS-2 | 9 Ara 12:00 |
| AYS-5 | Kullanıcı kılavuzu (Documentation lead) | `docs/guide/kullanim.md` (Türkçe): P6 ve MS Project'ten şablona aktarma, aracı tek dosya ve klasörle çalıştırma, raporu okuma, eşiği değiştirme (S5), sık hatalar ve mesajları. Doğrulama oturumunda kullanılmış | AYS-3, ESR-3 | 9 Ara 12:00 |

**Tasarım notları (aracın uyacağı):**

- Başlık eşleme büyük/küçük harfe ve baştaki/sondaki boşluklara duyarsızdır; diğer yazımlar `Column.aliases`'tadır,
  kodun içine dağılmaz.
- Temizleme kuralları düzenli ifadelerle yazılır ve her kural `clean.py`'de tek bir fonksiyondadır.
- Tarih hücresi Excel tarihi (openpyxl `datetime` döndürür) ya da metin olabilir; ikisi de `date` olur.
- Hatalar toplanır, ilk hatada durulmaz: kullanıcı bütün sorunları tek seferde görür (K-010).
- Reader girdi dosyasını `read_only=True, data_only=True` ile açar; dosyaya yazmaz.
- `make_template` yalnızca başlıkları yazar; örnek satır gerekiyorsa sentetik ve açıkça "örnek" olarak.

## 5. Başkalarına sağladıkların

| Kime | Ne | Ne zaman |
| --- | --- | --- |
| Mehmet | `reader.template.COLUMNS` (üretecin `write_template`'i için) | 2 Ara |
| Esra | `reader.read_programme`, `reader.errors.TemplateError` | 4 Ara |
| Arda Özcan | Başlık listesi (firmaya teyit için) | 1 Ara |
| Herkes | Kullanıcı kılavuzu | 9 Ara 12:00 |

## 6. Başkalarından beklediklerin

| Kimden | Ne | Hazır değilse |
| --- | --- | --- |
| Eylem | `graph.models.Project`, `Activity`, `Relationship` (hazır) | — |
| Arda Özcan | Firmanın başlık yanıtı (K-005) | Verildi (6 Aralık): `02` bölüm 6.1 ve `reader/template.py`'deki diğer yazımlar onaylandı |
| Mehmet | `tests.synthetic.write_template` | Testte şablonu doğrudan openpyxl ile kur |

## 7. İdari görevler

- **Documentation lead:** `docs/guide/` senin; README'deki kullanım bölümü için Arda Çiftçi'ye metin önerirsin
  (ortak dosya talebi). Rapor ve proposal metinlerinin İngilizcesine son okuma.
- **Reviewer:** Arda Özcan'ın `report/` PR'larında ikinci reviewer'sın.

## 8. Work log için tipik process'ler

P03 (şablon ve gereksinimler), P07 (reader kodu), P09 (reader testleri). En az iki farklı process'te kayıt gir.
