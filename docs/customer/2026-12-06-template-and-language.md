# Firmayla teyit — şablon başlıkları, rapor dili, doğrulama oturumu (6 Aralık 2026)

Görev: ARD-3 (Customer liaison). Kararlar: K-005, K-006 (`docs/rules/07_KARARLAR.md`).

## Katılanlar

- Arda Özcan: ekip lideri, müşteri iletişimi (ekip)
- Firmanın planlama ekibi sorumlusu: şablon ve rapor konusunda karar veren kişi (firma)

## Nasıl yapıldı

Ekip, aracın şu an kullandığı değerleri yazılı bir öneri olarak hazırladı: Aysu'nun başlık listesi (AYS-R1,
`reader/TEMPLATE.md`), `docs/rules/02_MIMARI_SOZLESMELER.md` bölüm 6.1 ve `reader/template.py`. Öneri 6 Aralık'ta
firmanın planlama ekibi sorumlusuyla yüz yüze, madde madde gözden geçirildi. Sorumlu dört maddeyi de
değişiklik istemeden onayladı. Yazılı bir "onaylıyorum" teyidi de istendi.

## Onaylananlar

1. **Şablon başlıkları (K-005 a):** üç sayfada 19 gerekli başlık, `02` bölüm 6.1'deki gibi (Project: Project
   Name, Data Date; Activities: Activity ID … Resource; Relationships: Predecessor, Successor, Relationship
   Type, Lag). Actual Start, Actual Finish, Constraint Type, Baseline Finish ve Resource sütunları şablonda
   bulunur, ama hücreleri boş kalabilir. Boş Lag 0 sayılır.
2. **Diğer yazımlar (K-005 b):** `reader/template.py`'deki P6, MS Project ve Türkçe yazımlar (örneğin Total
   Slack, Toplam Bolluk, Öncül, Ardıl). Büyük/küçük harf ve fazla boşluk farkı önemsizdir. Project sayfası iki
   biçimde okunur: başlıklar ilk satırda ve değerler ikinci satırda, ya da başlıklar A sütununda ve değerler
   B sütununda.
3. **Süre birimleri (K-005 c):** iş günü (`12`, `12d`, `12 days`, `12 gün`, `12 iş günü`); negatif total float
   ve lag kabul edilir. Saat, takvim günü, hafta ve ay kabul edilmez. Araç bu durumda hangi hücrenin sorunlu
   olduğunu söyleyen bir mesaj verir. Firma dışa aktarımda süreleri iş günü olarak alacak.
4. **Rapor dili (K-006):** İngilizce. Sayfa adları Summary, Findings, Method; sonuçlar Pass, Fail, Not
   Applicable. Gerekçe: kontrol mesajları ve sayım kuralı metinleri kural dosyalarında İngilizce, ve rapor
   yükleniciye de gönderiliyor. Türkçe ya da iki dilli rapor bir sonraki sürüm için not edildi.

## Doğrulama oturumu (ARD-6)

8 Aralık 2026, 14:00–15:30 için anlaşıldı. Firmanın planlama ekibiyle tek bir anonimleştirilmiş programla
yapılacak: proje adı ve firma bilgisi çıkarılmış olacak. Program yalnızca oturumda kullanılır. Bu repoya
konmaz ve oturumdan sonra silinir. Sonuçlar `docs/validation/` altına yazılacak. Aysu'nun kullanıcı kılavuzu
(AYS-5) oturumda kullanılacak.

## Açık sorular

Yok.

## Sonraki adımlar

- `07_KARARLAR.md`: K-005 ve K-006 "Verildi" (bu notla aynı PR).
- Aysu: `reader/TEMPLATE.md`'deki "geçici" notlarını ve `SQC-DECISION(K-005)` işaretlerini kaldırır (AYS-3),
  kılavuzun başlık bölümünü tamamlar (AYS-5).
- Arda Özcan: oturumdan önce örnek raporu ve oturum akışını hazırlar (ARD-6).
