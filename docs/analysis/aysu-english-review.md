# İngilizce son okuma: rapor ve kural dosyalarındaki kullanıcı metinleri

Sahip: Aysu Akdüzen (`aysu`) · Rol: Documentation lead (`uyeler/aysu.md` bölüm 7) · Tarih: 2026-12-06
Okunan: `report/writer.py` (main, #66 ve #68 sonrası), `shapes/dcma_1_5.ttl`, `shapes/float_date_resource_shapes.ttl`

Bu metinler rapora olduğu gibi yazılır ve yükleniciye gönderilir. Aşağıdakiler öneridir; dosyaların sahipleri
karar verir (shape'ler 1–5: Burak, 6–11 ve 14: Arda Çiftçi; rapor: Arda Özcan). Mesajları test eden testler
varsa değişiklikle birlikte güncellenmelidir.

## 1. Tutarlılık

| # | Nerede | Şu an | Öneri | Neden |
| --- | --- | --- | --- | --- |
| 1 | `sched:checkName` | "Logic", "Leads", "Relationship types", "Hard constraints" ama "High Float", "Negative Float", "High Duration", "Invalid Dates", "Missed Activities" | Hepsi aynı biçimde: "Relationship Types", "Hard Constraints" (DCMA kaynaklarındaki adlar) | Summary sayfasında alt alta durur; iki farklı yazım dikkat çeker |
| 2 | `sh:message`, iki nokta sonrası | 1–5: "incomplete task has…" (küçük harf); 6–11: "Incomplete task has…" (büyük harf) | Hepsi küçük harf ya da hepsi büyük harf | Findings sayfasında alt alta durur |
| 3 | "data date" | "before data date", "after data date", "on or before data date" | "the data date" | İngilizcede belirli bir tarih için artikel gerekir |

## 2. Anlam

| # | Nerede | Şu an | Öneri |
| --- | --- | --- | --- |
| 4 | Check 9 mesajı | "…forecast date before data date or actual date in the future." | "…forecast date before the data date or an actual date after the data date." (sayım kuralıyla aynı ifade; "future" bugüne göre okunabilir, oysa ölçüt data date'tir) |
| 5 | Check 6 ve 8 mesajı | "…greater than the allowed working days threshold." | "…more than the threshold of working days." ya da eşiği yazarak "…more than 44 working days." (eşik shape'te parametreyse ilki) |
| 6 | Check 7 sayım kuralı ve mesajı | "negative total float (< 0 working days)" | "negative total float" (parantez aynı şeyi tekrarlıyor) |
| 7 | Check 11 mesajı | "…missed its baseline finish date." | "…finished after its baseline finish date or is still incomplete." (sayım kuralı iki durumu da sayıyor; mesaj yalnızca birini söylüyor) |

## 3. Uygun bulunanlar

- Summary, Findings ve Method başlıkları (`SUMMARY_HEADERS`, `FINDINGS_HEADERS`, `METHOD_HEADERS`) `02` bölüm 6.2 ile birebir aynı.
- Method sayfasındaki not ("Values are taken as exported from the planning software. The programme was not
  recalculated…") proposal'ın risk planındaki ifadeyle uyumlu.
- 1–5'in sayım kuralları açık ve hariç tutulanları (kilometre taşı, LOE, özet, tamamlanmış) söylüyor.
