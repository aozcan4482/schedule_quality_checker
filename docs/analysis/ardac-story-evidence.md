# S4 ve S5 — teslim durumu ve kanıt (Arda Çiftçi)

Bu belge, final teslim kapısındaki "her story'nin teslim durumu ve kanıtı var" maddesi için S4'ü ve
S5'in kontrol 6 (float eşiği) kısmını kanıtlarıyla listeler (`05_PIPELINE.md` bölüm 3). Proposal'ı
Workbench'te güncelleyen Arda Özcan buradaki İngilizce metni doğrudan kullanabilir. Bütün testler
sentetik veriyle çalışır.

Denetlenen kod: `main`, `df67d99` (7 Aralık 2026). Bütün testler yerelde ve CI'da yeşil.

## S4 — Float, tarih, kaynak ve BEI kontrolleri (E2)

**Kabul ölçütü (`01` bölüm 5):** Bir aktivitede "Must Finish On" kısıtı, bir diğerinde 60 gün total
float, bir üçüncüsünde kaynak yok → kontrol 5, 6 ve 10 kalır ve ilgili aktiviteleri listeler.

**Durum:** Teslim edildi.

| Kanıt | Ne gösteriyor | Sonuç |
| --- | --- | --- |
| `tests/test_s4.py` ([#2](https://github.com/aozcan4482/schedule_quality_checker/pull/2), [#9](https://github.com/aozcan4482/schedule_quality_checker/pull/9)) | Kabul ölçütündeki program (Must Finish On kısıtı, 60 gün float, kaynaksız aktivite → kontrol 5, 6 ve 10 kalır ve ilgili aktiviteleri listeler); negatif float (kontrol 7), yüksek süre > 44 gün (kontrol 8), geçersiz tarihler (kontrol 9, devam eden işlerde başlangıç kontrolü dahil), kaçırılan aktiviteler (kontrol 11, LOE/Summary hariç) ve BEI (kontrol 14, `PASS`/`FAIL`/`NOT_APPLICABLE`) | 8 passed |
| `tests/test_integration_compat.py` ([#2](https://github.com/aozcan4482/schedule_quality_checker/pull/2)) | `shapes/float_date_resource_shapes.ttl` ve `graph/metrics.py` / `graph/validator.py` imzalarının ortak `audit_programme` hattıyla uyumu | 3 passed |
| `tests/test_scenarios.py` ([#49](https://github.com/aozcan4482/schedule_quality_checker/pull/49), Mehmet) | Proposal'ın dört senaryosu (uçtan uca Excel girişinden rapora) | 5 passed |
| `tests/test_performance.py` ([#33](https://github.com/aozcan4482/schedule_quality_checker/pull/33), [#44](https://github.com/aozcan4482/schedule_quality_checker/pull/44)) | D5 performans hedefi: 1.000 aktiviteli programda `audit_programme` < 30 sn (SHACL hedef optimizasyonu, bulgular birebir aynı) | passed (< 30 s) |

Kod: `shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, `graph/validator.py`
([#2](https://github.com/aozcan4482/schedule_quality_checker/pull/2),
[#9](https://github.com/aozcan4482/schedule_quality_checker/pull/9),
[#33](https://github.com/aozcan4482/schedule_quality_checker/pull/33)).

**Proposal'a girecek metin (EN):** Delivered. Checks 6–11 and Check 14 (BEI) are implemented via
SHACL shapes and SPARQL metrics in `shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, and
`graph/validator.py`, and meet the D5 performance target (under 30 seconds for 1,000 activities).
`tests/test_s4.py` (8 passed) verifies that a "Must Finish On" constraint, 60 days of total float,
and a missing resource fail checks 5, 6, and 10 and list the exact offending activities, alongside
coverage of checks 7, 8, 9, 11, and BEI; `tests/test_scenarios.py` (5 passed) verifies the same
end to end from Excel templates.
Evidence: https://github.com/aozcan4482/schedule_quality_checker/pull/9 and
https://github.com/aozcan4482/schedule_quality_checker/pull/33

## S5 — Kural dosyasında eşik değiştirme (E2), kontrol 6 kısmı

**Kabul ölçütü (`01` bölüm 5):** High float eşiği 44'ten 30 güne düşürülür, programda 35 gün float'lı
aktivite var → kontrol 6 o aktiviteyi listeler.

**Durum:** Teslim edildi (kontrol 1–5 kısmı Burak'ın `docs/analysis/burak-story-evidence.md`
belgesindedir).

| Kanıt | Ne gösteriyor | Sonuç |
| --- | --- | --- |
| `tests/test_s5.py` ([#2](https://github.com/aozcan4482/schedule_quality_checker/pull/2)) | `shapes/float_date_resource_shapes.ttl` dosyasının geçici bir kopyasında High Float eşiği 44'ten 30 güne düşürüldüğünde, Python koduna dokunmadan 35 gün float'lı aktivite kontrol 6'da listelenir; varsayılan 44 gün eşiğinde geçer | 2 passed |

**Proposal'a girecek metin (EN):** Delivered. `tests/test_s5.py` (2 passed) lowers the High Float
threshold from 44 to 30 days in a temporary copy of `shapes/float_date_resource_shapes.ttl` without
changing any Python code and verifies that an activity with 35 days of float is flagged by Check 6
(while passing under the default 44-day threshold). Combined with `tests/test_s5_checks_1_5.py` by
Burak Sami Şirin, threshold configurability is verified across all rule files.
Evidence: https://github.com/aozcan4482/schedule_quality_checker/pull/2
