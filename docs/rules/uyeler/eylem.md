# Üye dosyası — Eylem Sarıbal (`eylem`)

Kural seti sürüm 1.3 · 2026-12-09

Bu dosyanın tek amacı: **Eylem'in** rolünü, kapsamını, kurulumunu ve görevlerini tanımlamak.
Yalnızca Eylem ile çalışan araç bu dosyayı uygular.

## 1. Roller

| | |
| --- | --- |
| İdari rol | Quality lead (Mehmet'le birlikte): Definition of Done'ın PR'larda uygulanması |
| Geliştirme rolleri | Knowledge engineer, Architect |
| Lider olduğu process'ler | P04 Architecture definition, P05 Design definition |
| Sahip olduğu modül | **Programme vocabulary and RDF mapping** (`graph/vocabulary.py`, `graph/models.py`; E1, story S1) |
| İkincisi olduğu modül | Logic and constraint shapes, kontrol 1–5 (Burak) — Burak'ın PR'larını inceler |
| Diğer | Mimar: sözleşme değişikliklerini (`02` bölüm 10) onaylar |
| Planlanan iş payı | %14 |
| Sorumlu olduğu ara teslim | 13 Kasım: Excel'den RDF'e eşleme (Aysu'yla; **gecikmiş**) |

## 2. Kapsam

**Senin yolların:** `graph/__init__.py`, `graph/vocabulary.py`, `graph/models.py`, `graph/schedule.ttl`,
`graph/ARCHITECTURE.md`, `tests/test_mapping.py`, `tests/test_vocabulary.py`, `docs/analysis/eylem-*.md`,
`docs/worklog/eylem.md`.

**Dokunmayacakların:** `graph/` altındaki diğer dosyalar (`ratios.py`, `audit.py` Burak'ın; `metrics.py`,
`validator.py`, `GUIDE_TR_EN.md` Arda Çiftçi'nin), `shapes/` ve diğer bütün yollar.

**Mevcut durum.** `graph/vocabulary.py` ve `graph/models.py` `main`'de ve testli; Arda Çiftçi yazdı (PR #2),
kontrol 1–5 ile uyumlu hâle getirildi (aktivite IRI'leri, ilişki bağlantıları, proje düzeyinde data date).
Proposal'a göre bu modülün sahibi sensin: bundan sonra bu dosyaları sen geliştirirsin, Arda Çiftçi ve Burak
yalnızca review eder. Bu dosyalardaki sınıflar ve IRI şeması **sabit sözleşmedir** (`02` bölüm 3 ve 5.1):
on iki kontrol ve bütün testler onlara dayanıyor. "Daha temiz" bir hâle getirmek için yeniden adlandırma yapma.

## 3. Ek kurulum

`06_KURULUM.md` tamamlandıktan sonra:

1. Kontrol: `python -c "import rdflib, pyshacl; print(rdflib.__version__)"` → bir sürüm numarası.
2. Bir grafiği Turtle olarak görmek için: `python -m graph.audit tests/data/ornek_program.ttl` ve
   `python -c "from graph.models import *; ..."` yerine testlerde `graph.serialize(format="turtle")`.
3. İsteğe bağlı: Turtle dosyalarını incelemek için VS Code'da bir Turtle/RDF eklentisi.

## 4. Görevler

### 4.1 Önce: proposal'da yapılmış görünen işler

| No | Görev | Çıktı ve kabul ölçütü | Eski kayıt | Bitiş |
| --- | --- | --- | --- | --- |
| EYL-R1 | Mimari incelemesi: reader, mapper, validator, metrics, report writer | `graph/ARCHITECTURE.md`: bileşenler ve sahipleri, veri akışı (proposal'ın sıra modeli), her sınırdaki sözleşme (`02` bölüm 5'e bağlantı), sınıf modeli (Project, Activity, Relationship, Check, Finding, AuditReport) ve kodla farkları, açık riskler (performans, K-001) | #7 | 1 Ara |
| EYL-R2 | Program sözlüğünün sınıfları | `graph/schedule.ttl`: `graph/vocabulary.py`'deki her sınıf ve özellik için `rdfs:Class` / `rdf:Property`, `rdfs:label`, `rdfs:comment`, `rdfs:domain`, `rdfs:range`. `tests/test_vocabulary.py`: `vocabulary.py`'deki her terim `schedule.ttl`'de var ve tersi | #8 | 2 Ara |

Bu görevler de branch → PR → `main` yolundan geçer (`Task: EYL-R1 (done)`). Work log'a her biri için iki kayıt
girilir (`04_GIT_AKISI.md` bölüm 9.1): kanıtlı bir **Work** kaydı ve eski kayıt numarasını gösteren bir **Correction** kaydı.

### 4.2 Modül görevleri

| No | Görev | Kabul ölçütü | Bağımlılık | Bitiş |
| --- | --- | --- | --- | --- |
| EYL-1 | K-001: namespace kararı | Karar `07`'de "Verildi"; değişiyorsa bütün `.ttl`, `.rq` ve Python dosyaları tek PR'da (Burak ve Arda Çiftçi'nin dosyaları için onları önceden haberdar et, PR'ı onlar onaylar) ve 88+ test yeşil | — | 2 Ara |
| EYL-2 | Eşleme testleri | `tests/test_mapping.py`: her `Activity` alanı doğru özelliğe ve veri türüne gidiyor; boş alan için üçlü yok (kontrol 11 ve 14'ün Not Applicable kararı buna dayanır, `02` bölüm 4); `IncompleteActivity` ve `PositiveDurationActivity` türleri K-002'ye uygun; `relationship_<n>` sırası `Project.relationships` sırası; predecessor ve successor aktivite IRI'si | — | 4 Ara |
| EYL-3 | S1'in grafik tarafı | Reader'dan gelen 200 aktiviteli sentetik program grafiğe çevrildiğinde `sched:Activity` ve `sched:Relationship` sayıları programdakiyle aynı (Aysu'nun S1 testine ek, `tests/test_mapping.py` içinde) | MMS-1 | 8 Ara |
| EYL-4 | Mimari belgesini sürümle eşitle | `graph/ARCHITECTURE.md` `v1.0.0`'daki kodla uyumlu; sınıf ve bileşen diyagramı final proposal'a girecek hâlde | ACI-2 | 9 Ara 18:00 |

**Tasarım notları (aracın uyacağı):**

- Mapper yalnızca çevirir: değer temizlemez (reader'ın işi), kontrol hesaplamaz (shape'ler ve sorgular).
- `IncompleteActivity` ve `PositiveDurationActivity` ek türleri kontrol 6–10'un hedefidir; filtre kuralını
  değiştirirsen shape'lerle uyumu bozarsın (K-002). Değişiklik gerekiyorsa önce Burak ve Arda Çiftçi'yle konuş.
- Performans (D5) için mapper'da değişiklik gerekirse (ör. ek bir tür ile pahalı bir SPARQL hedefini gereksiz
  kılmak) bu Arda Çiftçi'nin ACI-3 görevinin parçasıdır; onun isteğiyle ve sözleşme prosedürüyle yapılır.

## 5. Başkalarına sağladıkların

| Kime | Ne | Ne zaman |
| --- | --- | --- |
| Herkes | `graph.models` sınıfları ve `programme_to_graph` (hazır, sabit) | — |
| Herkes | K-001 kararı | 2 Ara |
| Arda Özcan | Final proposal için sınıf ve bileşen modeli | 9 Ara 18:00 |
| Herkes | Sözleşme değişikliği taleplerine 24 saat içinde karar | sürekli |

## 6. Başkalarından beklediklerin

| Kimden | Ne | Hazır değilse |
| --- | --- | --- |
| Aysu | Kanonik değerlerle dolu `Project` (`reader.read_programme`) | Testlerde `Project` elle kurulur |
| Mehmet | `tests.synthetic.generate_programme` | EYL-3 bekler; EYL-2 beklemez |

## 7. İdari görevler

- **Mimar:** sözleşme değişikliği taleplerini (`02` bölüm 10) 24 saat içinde karara bağla; kural seti PR'ı
  `02`'ye dokunuyorsa onay senden gelir.
- **Quality lead:** Mehmet'in PR'larında Quality Lead reviewer'sın; diğer PR'larda Mehmet yoksa onun yerine
  Definition of Done kutularını kontrol et.
- **Reviewer:** Burak'ın kontrol 1–5 PR'larında ikinci reviewer'sın.

## 8. Work log için tipik process'ler

P04 (mimari), P05 (sözlük tasarımı), P07 (mapper), P09 (eşleme testleri). En az iki farklı process'te kayıt gir.
