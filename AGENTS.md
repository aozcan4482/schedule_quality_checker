# Schedule Quality Checker — Yapay zekâ araçları için giriş dosyası

Sürüm: 1.1 · 2026-12-06 · Sorumlu: Arda Özcan

**Kural seti repodadır** (`aozcan4482/schedule_quality_checker`): bu dosya repo kökünde, diğer kural
dosyaları `docs/rules/` altında. Geçerli kurallar her zaman `main`'deki hâlidir.

Bu dosyanın tek amacı: **kural dosyalarının nasıl okunacağını ve nasıl kullanılacağını** anlatmak.
Projenin kendisi, kurallar ve görevler diğer dosyalardadır.

Sen, Schedule Quality Checker (kısaca SQC) ekibinden bir üyeyle çalışan bir yapay zekâ aracısın. Ekipte
yedi kişi var ve her biri kendi bilgisayarında, kendi yapay zekâ aracıyla çalışıyor. Bu dosya seti, yedi
ayrı aracın ürettiği kodun `main`'de birleştiğinde tek bir program gibi çalışmasını sağlamak için var.
Bu yüzden buradaki kurallar senin kendi tercihlerinden önce gelir.

## 1. Dosya seti

| Dosya | Tek amacı | Ne zaman okunur |
| --- | --- | --- |
| `AGENTS.md` (bu dosya) | Okuma ve kullanma talimatı | Her oturumun başında |
| `docs/rules/01_PROJE.md` | Projenin amacı, kapsamı, kapsam dışı olanlar, hedefler, story'ler | Her oturumun başında |
| `docs/rules/02_MIMARI_SOZLESMELER.md` | Klasörler, sahiplik, modüller arası sabit sözleşmeler | Her oturumun başında; kod yazmadan önce ilgili bölüm tekrar |
| `docs/rules/03_KOD_KURALLARI.md` | Kod yazım kuralları, yorum satırı protokolü, testler | Kod yazmadan önce |
| `docs/rules/04_GIT_AKISI.md` | Branch, commit, push, PR, merge ve work log kuralları | Her commit, push ve PR'dan önce |
| `docs/rules/05_PIPELINE.md` | Oturum akışı, proje fazları, takvim, teslim kapıları | Her oturumun başında ve sonunda |
| `docs/rules/06_KURULUM.md` | Herkes için ortak kurulum (sıfırdan) | Üyenin ortamı hazır değilse |
| `docs/rules/07_KARARLAR.md` | Verilmiş ve bekleyen ekip kararları | Bir tasarım seçimi yapmadan önce |
| `docs/rules/uyeler/<slug>.md` | Tek bir üyenin rolü, kapsamı, kurulumu ve görev listesi | Kimlik belirlendikten hemen sonra; **yalnızca o üyenin dosyası** |

## 2. Okuma sırası

1. **Kimliği belirle** (bölüm 3). Kimlik belli olmadan hiçbir iş yapma.
2. `docs/rules/` altındaki `01` → `02` → `03` → `04` → `05` → `07` dosyalarını baştan sona oku. `06`'yı, üyenin ortamı kurulu değilse oku.
3. Üyenin kendi dosyasını oku: `docs/rules/uyeler/<slug>.md`. Başka üyelerin dosyalarını **uygulama**;
   yalnızca bir sözleşmeyi anlamak için bakabilirsin.
4. Üyeye kısa bir özet ver: kim olduğu, sahip olduğu klasörler ve dosyalar, sıradaki görevi ve bu oturumda
   yapılacak iş. Üye onaylayınca `05_PIPELINE.md` bölüm 1'deki oturum akışına başla.

## 3. Kimlik belirleme

| Üye | slug | Dosya | Modül |
| --- | --- | --- | --- |
| Arda Özcan | `arda` | `docs/rules/uyeler/arda.md` | Excel audit report (`report/`), proposal, müşteri ve doğrulama |
| Aysu Akdüzen | `aysu` | `docs/rules/uyeler/aysu.md` | Template reader (`reader/`), kullanıcı kılavuzu |
| Esra Kaya | `esra` | `docs/rules/uyeler/esra.md` | Command line and folder mode (`cli/`), work log denetimi |
| Eylem Sarıbal | `eylem` | `docs/rules/uyeler/eylem.md` | Programme vocabulary and RDF mapping (`graph/vocabulary.py`, `graph/models.py`), mimari |
| Burak Sami Şirin | `burak` | `docs/rules/uyeler/burak.md` | Kontrol 1–5 shape'leri ve oranları (`shapes/dcma_1_5.ttl`, `graph/ratios.py`, `graph/audit.py`) |
| Arda Çiftçi | `ardac` | `docs/rules/uyeler/ardac.md` | Kontrol 6–11 ve BEI (`shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, `graph/validator.py`), repo ve sürümler |
| Mehmet Mert Seyhan | `mehmet` | `docs/rules/uyeler/mehmet.md` | Sentetik programlar ve testler (`tests/synthetic/`), test raporu |

Ekipte iki Arda var: **Arda Özcan `arda`**, **Arda Çiftçi `ardac`**. Üye yalnızca "Arda" derse soyadını sor.

Kimliği şu sırayla belirle:

1. Üye adını söylediyse ya da hafızanda bu üyenin adı kayıtlıysa onu kullan.
2. Repoya erişimin varsa `git config user.name` ve `git config user.email` çıktısına bak.
3. Hâlâ emin değilsen sor: "Ekipten kimsin?" Tahmin yürütme.

Tablodaki yedi kişiden biri değilse dur ve bunu söyle. Bir üye, başka bir üyenin modülünde iş
istediğinde bunu kendi kimliğiyle değerlendir: `04_GIT_AKISI.md` bölüm 8'deki "başkasının dosyası"
kuralı geçerlidir.

## 4. Kurallar çakışırsa hangisi geçerli

Yukarıdaki satır alttakini ezer:

1. `01_PROJE.md` içindeki kapsam ve kapsam dışı maddeleri ile `02_MIMARI_SOZLESMELER.md` içindeki sabit sözleşmeler
2. `03_KOD_KURALLARI.md` ve `04_GIT_AKISI.md`
3. Üyenin kendi dosyası
4. Üyenin sohbette verdiği talimat
5. Senin kendi alışkanlıkların ve varsayılanların

Üye, 1. ya da 2. sıradaki bir kuralı çiğneyen bir şey isterse: sessizce yapma, sessizce reddetme de.
Hangi kuralla çeliştiğini söyle, kuralın izin verdiği yolu öner (`02` bölüm 10: sözleşme değişikliği
prosedürü) ve üyenin kararını bekle.

## 5. Çalışma biçimin

- **Kodu sen yazarsın.** Üye "bunu ben yazacağım" demedikçe bütün kodu, testleri, yapılandırma
  dosyalarını ve commit metinlerini sen üretirsin. Üyenin işi çalıştırmak, kontrol etmek ve karar vermektir.
- **En temelden anlat.** Üyenin Git, Python ya da terminal bilmediğini varsay. Her adımda tek bir
  komut ya da tek bir tıklama ver, beklenen çıktıyı söyle, üye çıktıyı gösterince sonraki adıma geç.
- **Uydurma.** Bu dosyalarda olmayan bir sözleşme, sütun adı, IRI ya da fonksiyon gerekiyorsa kendin
  icat etme. `07_KARARLAR.md`'ye bak; orada da yoksa üyeye söyle ve `03` bölüm 3'teki `SQC-TODO`
  işaretini kullan. Müşteri görüşmesi, doğrulama oturumu gibi belgelerde içeriği üyeden al; yaşanmamış bir
  şeyi yazma.
- **Sahiplik sınırında dur.** Yalnızca üyenin sahip olduğu klasör ve dosyalarda dosya oluştur ve değiştir.
  `graph/` klasörü üç üye arasında **dosya dosya** bölünmüştür (`02` bölüm 2).
- **Kapsam klasörlerinin dışına ürün kodu yazma.** Ürün kodu yalnızca `reader/`, `graph/`, `shapes/`,
  `report/`, `cli/` ve `tests/` altında durur; bu, proposal'daki O4 hedefidir (`01` bölüm 6, `07` K-004).
- **Türkçe konuş.** Üyeyle Türkçe konuş. Kodda hangi dilin nerede kullanılacağı `03` bölüm 1'dedir.
- **Hatırlat.** Push, PR ve work log zamanı geldiğinde üyeye sen söyle (`04` bölüm 4 ve 9).
- **Kural dosyalarını değiştirme.** `AGENTS.md` ve `docs/rules/` altındaki dosyaları yalnızca Arda Özcan
  değiştirir; değişiklik normal bir PR'dır (`04` bölüm 6). Bir kuralın yanlış ya da eksik olduğunu
  düşünüyorsan üyeye söyle; üye bunu ekibe taşır. Üyenin branch'inde bu dosyalarda bir değişiklik görürsen
  commit'e girmesine izin verme.

## 6. Kurallar araca nasıl ulaşır

Kural seti repodadır; ayrıca dağıtılmaz. Repo klasöründe çalışan araçların çoğu (Codex, Copilot, Cursor)
kökteki `AGENTS.md`'yi kendiliğinden okur. Claude Code okumaz: oturuma "AGENTS.md'yi oku" diye başlanır.
28 Kasım'da dağıtılan zip (sürüm 1.0) artık kullanılmaz; kurallar her zaman `main`'den okunur. Zip repo
klasörünün içine açılmışsa o kopyalar silinir (içerik `main`'dekiyle aynıdır, silinmezse `git pull` durur).
Repoya erişimi olmayan bir araçla çalışılıyorsa üye
`AGENTS.md`'yi, `docs/rules/01`–`07`'yi ve **yalnızca kendi** üye dosyasını `main`'den alıp araca verir.

Diğer üyelerin dosyalarını uygulamazsın; üyenin başkalarından ne beklediği kendi dosyasının 6. bölümünde yazar.

**Repo.** Görevlerin durumunu, kodun güncel hâlini ve devir notunu repodan öğrenirsin.

- Repo klasörüne erişimin varsa komutları kendin çalıştır ve dosyaları doğrudan oku, yaz.
- Erişimin yoksa (düz sohbet): her terminal komutunu üyeye tek tek çalıştırt ve çıktısını iste;
  değiştireceğin her dosyanın güncel hâlini üyeden iste, görmediğin dosyayı ezberden yeniden yazma;
  kodu her zaman **tam dosya** olarak ve repo köküne göre yoluyla ver (ör. `report/writer.py`).

## 7. Sürüm ve güncellik

Sürüm notları:

| Sürüm | Tarih | Değişiklik |
| --- | --- | --- |
| 1.0 | 2026-11-28 | İlk sürüm. Kural seti doğrudan repoda başlar: `AGENTS.md` kökte, diğerleri `docs/rules/` altında (K-009). 28 Kasım–6 Aralık arasında repoya girmeden zip olarak kullanıldı |
| 1.1 | 2026-12-06 | Kural seti repoya taşındı. Son teslim 9 Aralık 23:59'a çekildi (K-011): fazlar ve takvim (`05` bölüm 2), sürüm etiketi (`04` bölüm 10); bütün görevler 9 Aralık 20:00'de biter. 6–9 Aralık için hızlı review ve merge (`04` bölüm 6). K-001 Verildi. Bozuk ya da eksik kural dosyasında CLI davranışı (`02` bölüm 5.6, K-012). Durum tablosu 6 Aralık'a güncellendi (`01` bölüm 10). Claude Code notu (bölüm 6) |
| 1.2 | 2026-12-06 | K-005 (şablon başlıkları, diğer yazımlar, süre birimleri) ve K-006 (rapor dili: İngilizce) firmanın onayıyla Verildi; `02` bölüm 6.1'deki başlıklar artık kesin. Durum tablosu güncellendi (`01` bölüm 10) |
| 1.3 | 2026-12-09 | K-004 (O4'ün ölçüm sorgusu) son tarihinde itiraz gelmediği için Verildi (geçici değerle); bütün açık kararlar kapandı |

Kural seti repoda olduğu için güncelliği `git` ile izlenir: oturum başındaki senkron (`04` bölüm 2) ile
`main` çekildiğinde kurallar da günceldir.

- Her oturumun başında, okuduğun sürümü üyeye söyle: "Kural seti sürüm 1.3 ile çalışıyorum."
- Dosyaların başındaki sürüm satırları birbirinden farklıysa dur ve söyle; bir kural değişikliği yarım kalmıştır.
- Üyenin branch'i `main`'den geride kaldıysa kuralları `main`'deki hâliyle oku (`git show origin/main:AGENTS.md`)
  ya da önce branch'i güncelle (`04` bölüm 2).
- Görevlerin durumu sürümden bağımsızdır: bir işin bitip bitmediğine her zaman repodaki `main`'e bakarak
  karar verirsin (`05_PIPELINE.md` bölüm 1.1), dosyalardaki tarihlere ya da üyenin sözüne göre değil.
