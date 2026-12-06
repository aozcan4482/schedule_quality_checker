# Test planı — Schedule Quality Checker

Sahip: Mehmet Mert Seyhan (`mehmet`) · İkinci: Arda Çiftçi (`ardac`) · Görev: MMS-R1
Kaynak: `docs/rules/01_PROJE.md` bölüm 7 ve 8, `02_MIMARI_SOZLESMELER.md` bölüm 2 ve 9

Bu belge her story'nin (S1–S7), proposal'ın dört test senaryosunun ve D5 performans hedefinin hangi testle
doğrulanacağını gösterir: test vakası, test verisi, dosya ve fonksiyon adı, sahibi ve bugünkü durumu.
Test dosyalarının sahipliği `02` bölüm 2'deki tablodadır; bu plan sahipliği değiştirmez, yalnızca eşleştirir.

Durum değerleri: **var** (`main`'de ve geçiyor) · **PR'da** (açık PR'da, `main`'de değil) · **kısmen** (testin bir
parçası var, kabul kriterinin bir kısmı eksik) · **yok** (henüz yazılmadı).

Başlangıç ölçümü: `main` (`2a4ff1e`, 29 Kasım 2026) üzerinde `python -m pytest -q` → **88 passed**.
Son güncelleme: `main` (`aae3c94`, 5 Aralık 2026) üzerinde `python -m pytest -q` → **492 passed**, 2 subtests passed.

## 1. Story'ler

Testin adında story geçer (`01` bölüm 8, Definition of Done madde 2).

| Story | Test vakası (Given → Then) | Test verisi | Dosya :: fonksiyon | Sahibi | Durum |
| --- | --- | --- | --- | --- | --- |
| S1 | Bütün gerekli sütunları olan şablon → her aktivite ve ilişki okunur, sayılar beklenenle aynı, ilişki sırası korunur | Dosyadaki `write_workbook` ile `tmp_path` altında kurulan 200 aktiviteli şablon. Üreteçle yazılan şablonun okunması ayrıca `test_write_template.py` :: `test_write_template_round_trip`'te (MMS-2) | `tests/test_s1_read_template.py` :: `test_s1_200_activity_template_counts_match`, `test_s1_relationship_order_is_kept`, `test_s1_every_field_is_read_and_cleaned` (AYS-2, #16) | aysu | var |
| S1 (grafik) | Aynı program grafiğe çevrilince `sched:Activity` ve `sched:Relationship` sayıları programdakiyle aynı | `generate_programme(200)` | `tests/test_mapping.py` :: `test_s1_graph_has_one_activity_node_per_programme_activity`, `test_s1_graph_has_one_relationship_node_per_programme_relationship`, `test_s1_graph_relationships_keep_the_programme_order` (EYL-3, #36) | eylem | var |
| S1 (rapor) | Summary sayfasında aktivite ve ilişki sayıları görünür | Elle kurulan `Project` ya da üreteç | `tests/test_report_*.py` / `tests/test_s6_*.py` (ARD) | arda | yok (`report/` henüz yalnızca `__init__.py`; CLI `cli._stubs` yazıcısını kullanıyor) |
| S2 | Relationships sayfasında Predecessor sütunu yok → `TemplateError`, `missing_columns` içinde `("Relationships", "Predecessor")`; okunamayan hücre → sayfa ve satırıyla `CellError`; olmayan Activity ID'yi gösteren ilişki → `CellError` | `tmp_path` altında eksik sütunlu ya da bozuk hücreli şablon | `tests/test_s2_missing_column.py` :: `test_s2_missing_predecessor_column_is_named`, `test_s2_unreadable_cell_is_reported_with_sheet_row_and_column`, `test_s2_relationship_to_unknown_activity_is_a_cell_error`, `test_s2_no_partial_project_and_no_file_written` (AYS-2, #16) | aysu | var |
| S2 (CLI) | Aynı şablonla `python -m cli` → çıkış kodu 1, eksik sütun adıyla yazılır, rapor dosyası oluşmaz | Aynı | `tests/test_cli.py` :: `test_s2_names_missing_predecessor_column` (ESR-2, #40); ayrıca `test_scenarios.py` :: `test_rejection_missing_predecessor_column_writes_no_report` | esra | var |
| S3 | Bir aktivitenin ardılı yok, bir bağlantının lag'i negatif → kontrol 1 ve 2 Fail ve tam olarak bu iki öğeyi listeler | Elle kurulan 6 aktiviteli program | `tests/test_s3.py` :: `test_s3_missing_successor_and_negative_lag_fail_checks_1_and_2`, `test_s3_no_other_check_reports_anything`, `test_s3_fixed_programme_passes_checks_1_to_4`, `test_s3_each_defect_alone_fails_only_its_own_check` (#3) | burak | var |
| S4 | 61 gün total float'lı aktivite ve Must Finish On kısıtlı aktivite → kontrol 6 ve 5 bu aktiviteleri değerleriyle listeler | Elle kurulan program | `tests/test_s4.py` :: `test_s4_high_float_and_must_finish_on_constraint` (#9), `test_s4_float_duration_date_resource_and_bei_checks` | ardac | var |
| S5 | High float eşiği kural dosyasında 44'ten 30'a düşürülür, 35 gün float'lı aktivite → kontrol 6 onu listeler | Elle kurulan program, `tmp_path` altında değiştirilmiş `.ttl` kopyası | `tests/test_s5.py` :: `test_s5_change_threshold_in_rules_file`, `test_s5_change_ratio_threshold_in_rules_file` | ardac | var |
| S5 (kontrol 1–5) | Kontrol 1–5'in oran eşiği kural dosyasında değişince sonuç değişir | Elle kurulan program, kural dosyasının `tmp_path` altındaki kopyası | `tests/test_s5_checks_1_5.py` :: `test_s5_raising_threshold_in_rules_copy_turns_fail_into_pass`, `test_s5_tightening_threshold_in_rules_copy_turns_pass_into_fail`, `test_s5_changed_threshold_affects_only_that_check`, `test_s5_working_on_a_copy_leaves_original_rules_unchanged` (BRK-2, #12); ayrıca `test_ratios.py` :: `test_esik_kural_dosyasinda_degisince_sonuc_degisir` | burak | var (eşiği değiştirilen kontroller 1 ve 3) |
| S5 (CLI) | `python -m cli ... --shapes <kopya>` değiştirilmiş eşikle çalışır | Üreteçle yazılmış şablon | `tests/test_cli.py` (ESR) | esra | yok (CLI'da `--shapes` seçeneği yok) |
| S6 | Kontrol edilmiş program → Summary her kontrolü değeri, eşiği ve Pass / Fail / Not Applicable ile gösterir | Sonuçları önceden bilinen program (elle ya da üreteçle) | `tests/test_s6_*.py` (ARD) | arda | yok |
| S7 | Üç şablonlu klasör → her dosyanın kendi raporu, `folder_summary.xlsx` üçünü listeler; biri eksik sütunluysa iki rapor, özette hata satırı, çıkış 1 | `write_template` ile `tmp_path` altında üç şablon | `tests/test_s7_folder.py` :: `test_s7_audits_each_file_and_lists_failures` (ESR-3) | esra | PR'da (#55) |

## 2. Proposal'ın dört senaryosu (zorunlu)

Dört senaryonun tamamı `tests/test_scenarios.py`'de toplanır (MMS-3, #49). Dördü de Excel'den başlar
(üreteç → şablon → `read_programme` → `audit_programme`); Rejection ayrıca CLI üzerinden çalışır (`02` bölüm 9).

| Senaryo | Beklenen | Test (`tests/test_scenarios.py`) | Destekleyen test | Bağımlılık | Durum |
| --- | --- | --- | --- | --- | --- |
| Nominal | Hatasız 200 aktiviteli sentetik program → on iki kontrolün hepsi Pass, Findings boş | `test_nominal_200_activities_all_checks_pass` | `test_uctan_uca.py` :: `test_hatalar_duzeltilince_on_iki_kontrolun_hepsi_gecer` (14 aktivite, Excel'siz) | MMS-1, MMS-2, AYS-2 | var |
| Rejection | Relationships'te Predecessor sütunu yok → araç durur, eksik sütunu adıyla söyler, rapor yazmaz | `test_rejection_missing_predecessor_column_raises_template_error` (reader), `test_rejection_missing_predecessor_column_writes_no_report` (`cli.__main__.main`: çıkış 1, rapor klasöründe dosya yok) | — | MMS-2, AYS-2, ESR-2 | var |
| Boundary | Total float tam 44 iş günü → kontrol 6 bulgu vermez; 45 günde verir | `test_boundary_float_44_no_finding_45_finding` (`audit_programme` üzerinden) | `test_s4.py` :: `test_boundary_float_44_passes_and_45_fails` (`run_float_date_resource_audit` üzerinden) | — | var |
| Absent | Baseline finish sütunu boş → kontrol 11 ve 14 Not Applicable, Pass değil | `test_absent_baseline_checks_11_and_14_not_applicable` (`audit_programme` üzerinden) | `test_s4.py` :: `test_absent_baseline_marks_check_11_and_14_not_applicable` (metrik fonksiyonları üzerinden, tek aktivite) | MMS-1 | var |

## 3. D5 — performans

| Hedef | Test | Veri | Ölçülen | Durum |
| --- | --- | --- | --- | --- |
| 1.000 aktiviteli program 30 saniyenin altında kontrol edilir | `tests/test_performance.py` :: `test_d5_audit_1000_activities_under_30_seconds`, `@pytest.mark.slow` (MMS-4) | `generate_programme(1000, seed=0)` | Yalnızca `audit_programme` süresi (`time.perf_counter`); üretim süresi dahil değil. Aktivite ve ilişki sayısı test çıktısına yazılır | var. 28 Kas ölçümü yaklaşık 80 sn; ACI-3 (#33) sonrası yaklaşık 6 sn, xfail #44'te kaldırıldı |

Yavaş testler yerelde `python -m pytest -q -m "not slow"` ile atlanabilir; CI'da çalışır.

## 4. Üreteç, O1 ve O2 testleri (MMS-1, MMS-2, MMS-5, AYS-4)

| Test vakası | Dosya :: fonksiyon | Görev | Durum |
| --- | --- | --- | --- |
| Aynı seed → aynı program; farklı seed → farklı program | `tests/test_generator.py` :: `test_same_seed_same_programme` | MMS-1 (#27) | var |
| Activity ID'ler benzersiz, her ilişki var olan aktiviteleri gösterir, ağ döngüsüz | `test_generated_programme_is_consistent` | MMS-1 (#27) | var |
| `defects=None`, 200 aktivite → `audit_programme` on iki kontrolün hepsi Pass, bulgu yok | `test_clean_programme_of_200_activities_passes_all_checks` | MMS-1 (#27) | var |
| Her kontrol için tek tohumlanmış hata → bulgular tam olarak `SeededDefect` listesi (başka kontrolde bulgu yok) | `test_single_defect_is_found_by_its_own_check_only` (kontrol numarasıyla parametreli), `test_single_defect_is_found_by_its_own_check_only_other_seeds` | MMS-1 (#27) | var |
| `write_template` → `read_programme` aynı `Project`'i verir | `tests/test_write_template.py` :: `test_write_template_round_trip`, `test_write_template_round_trip_with_seeded_defects` | MMS-2 (#31) | var |
| `drop_columns=[("Relationships", "Predecessor")]` → `TemplateError` | `test_write_template_drop_columns_raises_template_error` | MMS-2 (#31) | var |
| `header_style="aliases"` ile yazılan şablon da okunur | `test_write_template_alias_headers_are_read` | MMS-2 (#31) | var |
| O1: en az 20 seed × her kontrol, tohumlanan hataların Findings'te görünme oranı ≥ %95; kontrol başına sonuç ayrı | `python -m tests.synthetic.measure` (ölçümün testleri `tests/test_measure.py`) | MMS-5 (#32) | var. 5 Ara ölçümü (`aae3c94`): her kontrol %100, O1 karşılandı |
| O2: üreteçle yazılmış şablonlarda (varsayılan ve diğer başlıklarla) reader'ın kabul ettiği gerekli sütun sayısı = 19/19 | `python -m tests.test_reader_o2` (`tests/test_reader_o2.py`) | AYS-4 | PR'da (#56): 19/19 |

Beklenen bulgular üretecin `SeededDefect` listesinden gelir; kontrol modüllerinin çıktısından türetilmez.

## 5. Kontrol başına mevcut kapsam

Story testlerinin dışındaki mevcut testler (hepsi `main`'de, geçiyor).

| Kontrol | Pozitif örnek (bulgu var) | Negatif örnek / sınır | Dosya |
| --- | --- | --- | --- |
| 1 Logic | Ardılı yok, öncülü yok | Milestone ve tamamlanmış işler sayılmaz; iki eksiği olan task bir kez sayılır | `test_dcma_1_5.py`, `test_ratios.py` |
| 2 Leads | Negatif lag | Ardılı milestone olan bağlantı sayılmaz | `test_dcma_1_5.py` |
| 3 Lags | Pozitif lag | Sıfır lag sorun değil | `test_dcma_1_5.py` |
| 4 Relationship types | SS, FF, SF | Pay FS sayısı | `test_dcma_1_5.py`, `test_ratios.py` |
| 5 Hard constraints | Sert kısıt | Yumuşak kısıt sorun değil | `test_dcma_1_5.py` |
| 6 High float | 61 gün | 44 geçer, 45 kalır; eşik 30'a inince 35 kalır | `test_s4.py`, `test_s5.py` |
| 7 Negative float | -4 gün | — | `test_s4.py` |
| 8 High duration | 50 gün | — | `test_s4.py` |
| 9 Invalid dates | Gelecekte gerçek başlangıç, geçmişte tahmini başlangıç | Data date'e eşit tarih geçerli; devam eden işin geçmiş başlangıcı geçerli | `test_review_6_11.py`, `test_s4.py` |
| 10 Resources | Kaynaksız task | — | `test_s4.py` |
| 11 Missed activities | Baseline bitişi geçmiş, bitmemiş iş | Baseline yok → N/A; vadesi gelen iş yok → N/A; LOE/Summary sayılmaz | `test_s4.py`, `test_review_6_11.py` |
| 14 BEI | Değer 0.5 | Baseline yok → N/A; pay ve payda aynı küme; LOE sayılmaz | `test_s4.py`, `test_review_6_11.py` |
| 1–11 birlikte | Her kontrolde tam bir hata; tek hata yalnızca kendi kontrolünü bozar | Düzeltilince on iki kontrol geçer | `test_uctan_uca.py`, `test_audit.py` |

SHACL ile SPARQL'ın aynı öğeleri saydığı: `test_ratios.py` :: `test_shacl_ve_sparql_ayni_sayida_oge_bulur`,
`test_review_6_11.py` :: `test_kontrol6_11_shacl_ve_sparql_ayni_sayida_oge_bulur`. `advanced=True` olmadan hiçbir
şeyin bulunmadığı: `test_dcma_1_5.py` :: `test_advanced_mod_olmadan_hicbir_sey_bulunmaz`.

## 6. Açık noktalar

1. **Tek bulgu ≠ Fail (S3 ve üreteç).** Oran eşiği %0 olmayan kontrollerde tek bir hata, büyük bir programda kontrolü
   Fail yapmaz. Örneğin kontrol 1'de 200 task içinde 1 hata %0,5'tir, eşik %5'tir. Eşikler: 1, 3, 5, 6, 8, 11 → %5;
   2, 7, 9, 10 → %0; 4 → FS ≥ %90; 14 → ≥ 0,95. `test_s3.py` küçük bir programla (4 task, %25) bu sorunu yaşamaz.
   Üreteç testlerinde "tek hata" testi **bulguları** doğrular; Fail beklentisi yalnızca eşiği %0 olan kontroller
   için ya da eşiği aşacak sayıda hata tohumlanınca yazılır. O1 bulgu sayısıyla ölçülür, kontrol sonucuyla değil.
2. **Kontrol 14 (BEI) bulgu üretmez.** `graph/metrics.py` BEI için yalnızca `CheckResult` döndürür, `Finding`
   yazmaz. `SeededDefect` sözleşmesi (`02` bölüm 5.7) ise kontrol 14'ü kabul ediyor ve `target_id`'nin `Finding`
   biçiminde olmasını istiyor. Kontrol 14 için tohumlanan hatanın nasıl doğrulanacağı (ör. `check_results[14]`
   değeri ve sonucu) MMS-R2'de (`tests/synthetic/DESIGN.md`) önerilecek. Sözleşme değişikliği gerekirse
   `02` bölüm 10'daki yoldan gidilecek.
   **Kapandı:** kontrol 14 bulgu yerine `check_results[14]` sonucuyla doğrulanıyor (`tests/synthetic/DESIGN.md`
   bölüm 5; `test_generator.py` :: `test_bei_defect_fails_check_14_with_check_11_findings`,
   `test_measure.py` :: `test_bei_is_measured_by_fail_per_seed`). Sözleşme değişmedi.
3. **S4'te kontrol 5 eksik.** **Kapandı:** `test_s4.py` :: `test_s4_high_float_and_must_finish_on_constraint`
   (#9) kontrol 6 ve 5'i birlikte doğruluyor. `test_s4.py`'deki S4 testi 61 günlük float'ı (kontrol 6) içeriyor, Must Finish On'u
   (kontrol 5) içermiyor. Kontrol 5 başka testlerde doğrulanıyor (`test_dcma_1_5.py` :: `test_kontrol5_sert_kisiti_bulur`,
   `test_uctan_uca.py`), ama story'nin kabul kriteri ikisini birlikte istiyor. Dosyanın sahibi ardac; not iletilecek.
4. **Kanonik olmayan durum değeri.** `test_s4.py` ve `test_s5.py` `status="Incomplete"` kullanıyor; reader bu değeri
   hiçbir zaman üretmez (`02` bölüm 3: `Not Started`, `In Progress`, `Complete`). Kontroller büyük/küçük harfe
   duyarsız "Complete değil" diye baktığı için testler doğru çalışıyor; bilgi olarak ardac'a iletilecek.
   **Kapandı:** iki dosya da artık kanonik değerleri kullanıyor (`64fa32c`).
5. **Kontrol 11 ile BEI etkileşimi.** Kontrol 11 için tohumlanan "baseline bitişi geçti, bitmedi" hatası BEI'nin
   paydasını da etkiler. Üreteç, tek bir kontrol 11 hatası BEI'yi 0,95'in altına düşürmeyecek kadar vadesi gelmiş ve
   tamamlanmış iş içermelidir. Ayrıntısı MMS-R2'de.
   **Kapandı:** `test_generator.py` :: `test_check_11_defects_do_not_fail_bei`.
6. **19 sütunun kesin başlıkları** K-005 ile açık. Testler başlık metnini kendisi yazmaz; `reader.template.COLUMNS`'tan
   alır. Böylece başlıklar değişince testler değişmez.
7. **Bozuk `.xlsx` dosyası `TemplateError` vermiyor.** `.xlsx` uzantılı ama geçerli olmayan bir dosya (boş, bozuk
   ya da adı değiştirilmiş başka bir dosya) `read_programme`'de ham `zipfile.BadZipFile` verir. Tek dosya modunda
   `python -m cli` traceback ile durur. Klasör modunda (#55) hata özet satırına yazılır. Reader tarafında
   düzeltilecek (aysu/esra); düzeltmeyle birlikte S2'ye bir test eklenmeli.
