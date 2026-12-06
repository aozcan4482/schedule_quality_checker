# 03 — Kod kuralları ve yorum satırı protokolü

Kural seti sürüm 1.1 · 2026-12-06

Bu dosyanın tek amacı: **kodun nasıl yazılacağını** ve yedi ayrı aracın ürettiği kodun birbirini
tanıması için **yorum satırlarının nasıl kullanılacağını** tanımlamak.

## 1. Dil

| Yer | Dil |
| --- | --- |
| Değişken, fonksiyon, sınıf, dosya, klasör, RDF terimi adları | İngilizce |
| Yorum satırları ve docstring'ler | Türkçe (mevcut İngilizce docstring'ler olduğu gibi kalır) |
| Kullanıcının gördüğü metinler: CLI mesajları, rapor başlıkları, bulgu mesajları | İngilizce, K-006 kapanana kadar |
| Commit mesajları ve PR başlıkları | İngilizce |
| `docs/` altındaki belgeler | Türkçe (test raporu ve proposal metinleri İngilizce) |

## 2. Dosya başlığı

Yeni oluşturduğun her kaynak dosyanın en üstüne bu başlığı koy. Başka bir aracın dosyayı açtığında ilk
okuyacağı şey budur: dosyanın kime ait olduğunu, hangi sözleşmeyi uyguladığını ve neye bağlı olduğunu söyler.

Python (başlık yorumdur, modül docstring'i hemen altından gelir):

```python
# SQC-FILE
# module:   report
# owner:    arda            second: aysu
# story:    S6, S1
# contract: 02#5.5 write_report, 02#6.2
# depends:  graph.audit.SHAPES_FILES, graph.validator.load_check_definitions
# status:   wip
"""Excel audit raporu: Summary, Findings ve Method sayfalarını yazar."""
```

Alanlar:

| Alan | Değer |
| --- | --- |
| `module` | Üst klasörün adı (`tests/synthetic/` için `tests.synthetic`) |
| `owner`, `second` | Üye slug'ları (`02` bölüm 2) |
| `story` | Hizmet ettiği story'ler; yoksa `-` |
| `contract` | Uyguladığı sözleşmenin `02` içindeki bölümü; yoksa `-` |
| `depends` | Başka modüllerden çağırdığı sözleşme adları; yoksa `-` |
| `status` | `stub` (sahte, yerine gerçeği gelecek), `wip` (yarım), `stable` (testli ve sözleşmeye uygun) |

Turtle, SPARQL, YAML ve TOML'da aynı satırlar `#` ile yazılır.

Mevcut dosyalar (`graph/`, `shapes/`, `tests/` altındakiler) başlıksızdır. Başlığı, dosyanın sahibi o dosyaya
bir sonraki dokunuşunda ekler. Başkasının dosyasına yalnızca başlık eklemek için dokunma.

## 3. Satır içi işaretler

Beş işaret vardır. Hepsi `SQC-` ile başlar; böylece `grep -rn "SQC-" .` bütün koordinasyon notlarını listeler.

| İşaret | Anlamı | Kural |
| --- | --- | --- |
| `# SQC-CONTRACT(02#5.4): ...` | Bu fonksiyon, sınıf ya da sabit `02`'deki sabit bir sözleşmedir | İmzasını, adını, dönüş biçimini değiştirme. Gövdesini yalnızca sahibi değiştirir |
| `# SQC-STUB(owner=aysu, contract=02#5.4): ...` | Başka bir üyenin modülünün geçici sahtesi | Yalnızca `tests/` altında ya da `<modül>/_stubs.py` içinde durur. Gerçek modül `main`'e girince silinir |
| `# SQC-TODO(eylem): ...` | Adı geçen üyeden bir şey bekleniyor ya da ona bir soru var | Kısa ve tek satır. Çözülünce silinir |
| `# SQC-DECISION(K-002): ...` | Bu kod `07_KARARLAR.md`'deki bir karara dayanıyor | Kararı değiştirmeden bu kodu "düzeltme" |
| `# SQC-OWNER(burak): ...` | Dosya sahibinden farklı bir üyenin sorumlu olduğu bölüm | Yalnızca `02` bölüm 2'de yazılı istisnalar için |

Bir dosyayı düzenlemeden önce içindeki `SQC-` işaretlerini oku ve onlara uy. Kod üretirken:

- Sözleşme uygulayan her fonksiyonun üstüne `SQC-CONTRACT` koy.
- Henüz `main`'de olmayan bir modüle ihtiyacın varsa onu kendin yazma; sözleşmedeki imzaya birebir uyan
  bir `SQC-STUB` yaz ve gerçek modülü çağıran kodu bu sahteyle test et.
- Bilmediğin bir şeyi varsayma; `SQC-TODO(<slug>)` bırak ve üyeye söyle.

## 4. Yorum yazımı

Mevcut kodun üslubunu sürdür (`graph/audit.py`, `shapes/dcma_1_5.ttl` iyi örneklerdir):

- Her modülün başında, ne yaptığını, kimin kullanacağını ve proposal'ın hangi adımını karşıladığını anlatan
  Türkçe bir docstring.
- Yorumlar **neden**'i anlatır: tasarım kararı, DCMA kaynağındaki karşılığı, proposal'daki story.
  Kodun zaten söylediğini tekrarlama.
- Başka bir modülle temas eden her yerde bunu yorumda adıyla söyle: "Reader'la (Aysu) sözleşme: ...".
- Öğrenci düzeyinde okunabilirlik: ekip arkadaşı bu dosyayı açıp ne yaptığını anlayabilmeli.

## 5. Python

- Yeni dosyalar `from __future__ import annotations` ile başlar; bütün fonksiyon imzalarında tip belirt.
- Yeni veri taşıyan yapılar için `@dataclass(frozen=True)`. `graph/models.py`'deki mevcut sınıflar olduğu gibi kalır.
- Paketler arası içe aktarma yalnızca `02` bölüm 5'teki adlarla. Göreli içe aktarma yalnızca aynı paket içinde.
- Bağımlılık yönü: `reader` → `graph.models`; `report` → `graph`; `cli` → `reader`, `graph.audit`, `report`.
  `graph` hiçbir zaman `reader`, `report` ya da `cli`'yi içe aktarmaz. Ürün kodu `tests`'i içe aktarmaz.
- Dosya yolları `pathlib.Path` ile kurulur; yol metni elle birleştirilmez. Kural dosyalarının yolu
  `graph/audit.py`'deki `SHAPES_FILES`'tan gelir.
- Hata durumunda sessizce boş sonuç dönme. Eksik sütun, boş sayfa, bulunamayan kural dosyası açık bir
  hata ya da açık bir mesaj üretir.
- Kontrollerin hesabı yalnızca SHACL ve SPARQL'dadır. Python kodu bir eşiği, bir sayım kuralını ya da bir
  kontrolün sonucunu kendisi hesaplamaz; `graph.audit`'in döndürdüğünü taşır.
- Excel okuma ve yazma yalnızca openpyxl ile; pandas eklenmez.
- Thread'ler arasında paylaşılan değiştirilebilir durum yok: her dosya kendi `Project`'ini, grafiğini ve
  raporunu üretir. Kural grafiği her thread'de yeniden yüklenebilir; global önbellek eklenecekse salt okunur olur.
- Satır uzunluğu yeni kodda en çok 120 karakter.
- Komut satırından çalışan her şey `python -m <paket>` ya da `python -m <paket>.<modül>` biçimindedir ve
  repo kökünden çalışır.

## 6. RDF, SHACL, SPARQL

- Turtle dosyalarında önekler `02` bölüm 3'teki gibi.
- Yeni bir shape ya da `sched:CheckN` düğümü, dosyanın başındaki açıklamalarda ve `sched:countingRule`'da
  DCMA kaynağına uygun sayım kuralını yazar.
- Oran sorguları `shapes/queries/*.rq` dosyalarında ya da mevcut `graph/metrics.py` sorgularında durur.
  Yeni bir SPARQL sorgusu Python string'ine gömülmez; `.rq` dosyasına yazılır.
- Shape'ler ve sorgular aynı aktivite kümesini saymalıdır (ör. "Task ve Complete değil"); birini değiştiren
  ötekini de aynı PR'da değiştirir ve uyumu test eder (`tests/test_integration_compat.py` örneği).

## 7. Testler

- Her story'nin kabul kriteri en az bir testtir ve adında story geçer: `test_s2_missing_predecessor_column_...`.
- Test dosyasının sahibi `02` bölüm 2'deki tablodadır. Yeni test dosyası, test ettiği modülün sahibinindir.
- Test verisi sentetiktir. Gerçek program, gerçek aktivite adı, firma adı, kişi adı içermez.
- Excel dosyaları testin içinde `tmp_path` altında üretilir (`tests.synthetic.write_template` ya da openpyxl);
  repoya `.xlsx` konmaz.
- Testler ağa çıkmaz ve birbirine bağlı değildir (sıra fark etmez).
- Yavaş testler (performans) `@pytest.mark.slow` ile işaretlenir.
- `01_PROJE.md` bölüm 7'deki dört senaryonun testi zorunludur.
- Push'tan önce repo kökünde `python -m pytest -q` çalıştır. Başarısız test varken push yapılmaz;
  yarım iş için kural `04_GIT_AKISI.md` bölüm 4'tedir.
- Bir hatayı yakalayan ama henüz düzeltilmemiş test `@pytest.mark.xfail(strict=True, reason="...")` ile
  işaretlenebilir (PR #2'deki review yöntemi); düzeltme gelince işaret kaldırılır.

## 8. Gizlilik

- Gerçek bir programın dosyası, ekran görüntüsü ya da içeriği (aktivite adları, firma adı, proje adı) repoya,
  test verisine, commit mesajına, PR'a, issue'ya ve work log açıklamasına girmez.
- Doğrulama için kullanılan anonimleştirilmiş program repo klasörünün dışında durur ve doğrulama bitince
  silinir (K-007; Mehmet'in P14 görevi).
- Hata mesajlarında ve günlüklerde hücre değeri gösterilebilir (kullanıcının kendi bilgisayarındadır), ama
  testlerin beklenen çıktılarına gerçek veriden bir değer konmaz.

## 9. Kod yazmadan önce kontrol listesi

Her kod üretiminden önce kendine şunları sor:

1. Bu dosya, üyenin sahip olduğu bir klasörde ya da dosyada mı? (`02` bölüm 2)
2. Dosya kapsam klasörlerinden birinde mi (`reader/`, `graph/`, `shapes/`, `report/`, `cli/`, `tests/`)?
3. Dokunduğum şey sabit bir sözleşme mi? Öyleyse imzası `02` ile birebir aynı mı?
4. Başka bir modüle ihtiyacım var mı? Varsa `main`'de mi, yoksa `SQC-STUB` mu gerekiyor?
5. `01_PROJE.md` bölüm 5'teki kapsam dışı maddelerden birine giriyor muyum?
6. Dosyada uymam gereken `SQC-` işaretleri var mı?
7. Bu iş için test yazdım mı, test hangi story'ye bağlı?
8. Değiştirmediğim satırları yeniden biçimlendirdim mi? (Yapma: gereksiz diff, merge çakışması üretir.)
