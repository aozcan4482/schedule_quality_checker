# O2 ölçümü: reader'ın kabul ettiği gerekli şablon sütunları

Sahip: Aysu Akdüzen (`aysu`) · Görev: AYS-4 · Hedef: proposal O2 (G2), başlangıç 0, hedef 19 · Tarih: 2026-12-05, K-005 sonrası yeniden çalıştırma 2026-12-06

## Sonuç

**19/19.** Reader, üreteçle yazılmış şablonlarda gerekli 19 sütunun hepsini iki başlık biçiminde de doğru okuyor
ve her biri eksik olduğunda onu adıyla bildiriyor.

| Sayfa | Sütun | Denenen farklı değer | Okuma (default) | Okuma (aliases) | Eksikse bildirilir | Kabul |
| --- | --- | ---: | --- | --- | --- | --- |
| Project | Project Name | 5 | evet | evet | evet | evet |
| Project | Data Date | 5 | evet | evet | evet | evet |
| Activities | Activity ID | 200 | evet | evet | evet | evet |
| Activities | Activity Name | 200 | evet | evet | evet | evet |
| Activities | Activity Type | 4 | evet | evet | evet | evet |
| Activities | Status | 3 | evet | evet | evet | evet |
| Activities | Duration | 38 | evet | evet | evet | evet |
| Activities | Start | 203 | evet | evet | evet | evet |
| Activities | Finish | 215 | evet | evet | evet | evet |
| Activities | Actual Start | 61 | evet | evet | evet | evet |
| Activities | Actual Finish | 56 | evet | evet | evet | evet |
| Activities | Total Float | 57 | evet | evet | evet | evet |
| Activities | Constraint Type | 7 | evet | evet | evet | evet |
| Activities | Baseline Finish | 218 | evet | evet | evet | evet |
| Activities | Resource | 12 | evet | evet | evet | evet |
| Relationships | Predecessor | 197 | evet | evet | evet | evet |
| Relationships | Successor | 197 | evet | evet | evet | evet |
| Relationships | Relationship Type | 4 | evet | evet | evet | evet |
| Relationships | Lag | 14 | evet | evet | evet | evet |

O2: 19/19 gerekli sütun kabul edildi (hedef 19).

## Yöntem

Ölçüm `tests/test_reader_o2.py` içindedir ve iki yolla çalışır:

```
python -m tests.test_reader_o2                 # tabloyu yazar; 19/19 değilse çıkış kodu 1
python -m pytest -q tests/test_reader_o2.py    # aynı ölçüm, her sütun ayrı bir test
```

Bir sütun ancak iki koşulun ikisi de sağlanırsa kabul edilmiş sayılır:

1. **Okuma.** Mehmet'in üreteci (`tests.synthetic.generate_programme`) bir `Project` üretir, `write_template` onu
   şablona yazar, `read_programme` geri okur. Sütunun bütün değerleri (her aktivite, her ilişki ya da proje)
   üretecin değerleriyle aynı olmalıdır.
2. **Denetim.** Sütun şablondan çıkarıldığında (`drop_columns`) reader durmalı ve `TemplateError.missing_columns`
   içinde o sütunu adıyla bildirmelidir.

Kapsam:

- 5 seed × 200 aktivite. Her seed için iki program: hatasız program ve tohumlanabilen her kontrolden (1–11, 14)
  3 hata içeren program. Hatalı program, hatasız programda tek değerli kalan sütunlara farklı değerler getirir
  (dört ilişki türü, negatif ve pozitif lag, sert ve diğer kısıtlar). Üreteç her seed'de aynı data date'i
  verdiği için data date seed kadar gün kaydırılır.
- İki başlık biçimi: varsayılan başlıklar (`Column.header`) ve her sütunun ilk diğer yazımı (`aliases[0]`).
  Toplam 5 × 2 × 2 = 20 şablon okunur, ayrıca 19 eksik sütunlu şablon.
- "Denenen farklı değer" sütunu, ölçümde o sütunda kaç farklı dolu değerin okunduğunu gösterir. Her sütun en
  az iki farklı değerle denenir; tek değerle denenen bir sütun ölçümü zayıflatırdı ve test bunu da kontrol eder.
- Ölçümün kendisi de sınanır: reader bir sütunu yanlış okusaydı ölçüm onu "kabul edilmedi" saymalıdır
  (`test_o2_measurement_notices_a_wrongly_read_column`).

Bütün veriler sentetiktir; şablonlar geçici bir klasöre yazılır ve silinir.

## Sınırlar

- Başlıklar ve diğer yazımlar firmanın onayıyla kesindir (K-005, 6 Aralık); onayda değişiklik istenmediği için
  ölçüm aynı `COLUMNS` ile geçerlidir ve 6 Aralık'ta yeniden çalıştırıldı: 19/19.
- Üreteç değerleri Python türleriyle yazar (tarih hücresi, sayı). `12 gün`, `01.11.2026`, `01-Nov-26 A` gibi
  metin biçimleri bu ölçümde değil, `tests/test_reader_clean.py` ve `tests/test_s1_read_template.py`'de sınanır.
- Gerçek bir program ölçüme girmez (gizlilik). Anonimleştirilmiş bir programla doğrulama, firma oturumunda
  repo dışında yapılır.

## Test raporu için

Mehmet'in test raporuna (`tests/TEST_PLAN.md`, Mehmet'in dosyası) önerilen satır:

| O2: üreteçle yazılmış şablonlarda (varsayılan ve diğer başlıklarla) reader'ın kabul ettiği gerekli sütun sayısı = 19/19 | `python -m tests.test_reader_o2` | AYS-4 |
