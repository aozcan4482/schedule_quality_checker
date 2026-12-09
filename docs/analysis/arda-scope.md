# Proje seçimi ve kapsam — Arda Özcan

Görev: ARD-R2 (P01 Mission analysis). Kaynak: Arda Özcan'ın proje seçimi sırasındaki değerlendirmesi; belge
9 Aralık 2026'da yazıldı, seçim ve kapsam ekim ayında yapılmıştı.

## 1. Başlangıç noktası

Ekibin hedefi, inşaat projelerinde dijitalleşmeye katkı veren bir araç geliştirmekti. Çalışılacak firma, bir
inşaat proje yönetimi firmasının planlama ve proje kontrol ekibiydi.

## 2. Aday fikirler

| Aday | Kısaca |
| --- | --- |
| Paydaşlar arası doküman yönetimi | Proje paydaşları arasında dokümantasyon yönetimini sağlayan araçlar |
| Program kalite kontrolü (seçilen) | Yüklenicinin gönderdiği iş programını kural tabanlı olarak denetleyen bir araç |

Aday konuların başında doküman yönetimi geliyordu; diğer fikirler de büyük ölçüde paydaşlar arası doküman
akışını destekleyen araçlar üzerine kuruluydu.

## 3. Karşılaştırma ölçütleri ve seçim

Adaylar iki ölçütle karşılaştırıldı:

1. **Firmanın en büyük sorununa çözüm olması.** Firmanın kolaylaştırmak istediği en büyük iş, yüklenici iş
   programlarının (scheduling) incelenmesiydi. 12 Ekim görüşmesinde de bu açıkça görüldü: bir programın elle
   kontrolü yarım günden bir tam güne kadar sürüyor, iki mühendis aynı programı farklı sayabiliyor ve
   yükleniciye yazılan yorumların hangi kurala dayandığı belli olmuyor (`docs/customer/2026-10-12-meeting.md`).
2. **Elde olan veri ve deneyim.** Firmanın sağladığı geçmiş veri ve bilgi birikimi en verimli biçimde bu konuda
   kullanılabiliyordu.

Program kalite kontrolü iki ölçütte de öne çıktığı için seçildi.

## 4. Kapsam

Proposal'daki üç kapsam alanı:

| Alan | Yer | Başlangıç |
| --- | --- | --- |
| Şablon okuma | `reader/` | Bugün otomatik okunan program yok |
| Program grafiği ve kurallar | `graph/`, `shapes/` | Bugün kural olarak yazılmış kontrol yok |
| Rapor ve komut satırı | `report/`, `cli/` | Bugün üretilen rapor yok |

Ürün: Excel'e aktarılmış bir programı okuyan, DCMA 14 noktasının on iki kontrolüne (1–11 ve BEI) göre SHACL
kurallarıyla denetleyen ve bulguları aktivite bazında listeleyen üç sayfalı bir Excel raporu üreten Python aracı;
tek dosya ve klasör modu.

## 5. Kapsam dışı ve gerekçeleri

Proposal'daki kapsam dışı maddeler değişmedi; proje boyunca başka bir madde eklenmedi ya da çıkarılmadı.

| Kapsam dışı | Gerekçe |
| --- | --- |
| Programın yeniden hesaplanması (CPM), kritik yol testi ve kritik yol uzunluk indeksi (kontrol 12 ve 13) | Planlama yazılımının hesap motorunu gerektirir; dışa aktarılan değerler diğer on iki kontrol için yeterlidir |
| XER, MPP ya da MS Project XML dosyalarının doğrudan okunması | Her biçim ayrı bir okuyucu ister; P6 ve MS Project aktivite tablosunu Excel'e aktarabiliyor |
| Revizyon karşılaştırma, trend grafikleri, web arayüzü ve veritabanı | Dosyaları tek tek kontrol etmek ihtiyacı karşılıyor; aracı tek mühendis tek bilgisayarda çalıştırıyor |
| Programı düzeltmek ya da programa geri yazmak | İnceleyen bağımsız kalmalı; düzeltme yüklenicinin işi |
| Gecikme analizi ve süre uzatımı değerlendirmesi | Kural kontrolünün ötesinde uzman ve sözleşmesel yargı gerektirir |
| Gerçek proje programlarının repoda tutulması | Programlar gizli; repo yalnızca sentetik dosyalar içerir |

Kapsam ölçümü O4 ile izlendi: kapsam alanları dışında dosya değiştiren commit sayısı 0 (K-004,
`docs/reports/test-report.md`).
