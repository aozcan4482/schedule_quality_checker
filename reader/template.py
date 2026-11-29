# SQC-FILE
# module:   reader
# owner:    aysu            second: esra
# story:    S1, S2
# contract: 02#5.4 SHEETS/Column/COLUMNS, 02#6.1
# depends:  -
# status:   wip
"""Girdi şablonunun tanımı: üç sayfa ve 19 gerekli sütun.

Reader (`reader/read.py`) sayfaları ve başlıkları bu listeye göre kontrol eder; Mehmet'in sentetik
üreteci (`tests.synthetic.write_template`) şablonu bu listeye göre yazar; `python -m reader.make_template`
boş şablonu buradan üretir. Böylece başlıkların tek bir kaynağı olur (proposal D1, O2: 19/19 sütun).

Başlıklar ve kabul edilen diğer yazımlar geçicidir; firmanın teyidi (K-005) gelince yalnızca bu dosya
ve `reader/TEMPLATE.md` değişir. `field` adları `graph.models` sınıflarının alanlarıdır ve değişmez.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

# SQC-CONTRACT(02#5.4): sayfa adları ve sırası sabittir.
SHEETS: tuple[str, str, str] = ("Project", "Activities", "Relationships")


# SQC-CONTRACT(02#5.4): alan adları ve sırası sabittir.
@dataclass(frozen=True)
class Column:
    """Şablondaki tek bir sütun: hangi sayfada, hangi dataclass alanına gittiği ve hangi başlıklarla tanındığı."""

    sheet: str
    field: str
    header: str
    aliases: tuple[str, ...]
    required: bool


# SQC-CONTRACT(02#5.4, 02#6.1): 19 gerekli sütun; sıra 02 bölüm 6.1'deki tablonun sırasıdır.
# SQC-DECISION(K-005): başlıklar ve diğer yazımlar geçici; reader/TEMPLATE.md bölüm 3'teki önerilerdir.
# Diğer yazımların sırası: önce P6, sonra MS Project, sonra Türkçe. Üreteç "aliases" biçiminde ilkini kullanabilir.
COLUMNS: tuple[Column, ...] = (
    # --- Project ---
    Column("Project", "name", "Project Name",
           ("Project Title", "Title", "Proje Adı"), True),
    Column("Project", "data_date", "Data Date",
           ("Status Date", "Current Date", "Veri Tarihi", "Durum Tarihi"), True),
    # --- Activities ---
    Column("Activities", "id", "Activity ID",
           ("Unique ID", "Task ID", "ID", "Aktivite No", "Aktivite Kodu"), True),
    Column("Activities", "name", "Activity Name",
           ("Task Name", "Name", "Aktivite Adı", "Görev Adı"), True),
    Column("Activities", "activity_type", "Activity Type",
           ("Type", "Aktivite Türü", "Tür"), True),
    Column("Activities", "status", "Status",
           ("Activity Status", "Durum"), True),
    Column("Activities", "duration", "Duration",
           ("Original Duration", "Remaining Duration", "At Completion Duration", "Süre"), True),
    Column("Activities", "start", "Start",
           ("Başlangıç", "Başlangıç Tarihi"), True),
    Column("Activities", "finish", "Finish",
           ("Bitiş", "Bitiş Tarihi"), True),
    Column("Activities", "actual_start", "Actual Start",
           ("Gerçekleşen Başlangıç", "Fiili Başlangıç"), True),
    Column("Activities", "actual_finish", "Actual Finish",
           ("Gerçekleşen Bitiş", "Fiili Bitiş"), True),
    Column("Activities", "total_float", "Total Float",
           ("Total Slack", "Toplam Bolluk", "Toplam Serbestlik"), True),
    Column("Activities", "constraint_type", "Constraint Type",
           ("Primary Constraint", "Kısıt Türü", "Kısıt"), True),
    Column("Activities", "baseline_finish", "Baseline Finish",
           ("BL Project Finish", "BL1 Finish", "Temel Plan Bitişi", "Baseline Bitiş"), True),
    Column("Activities", "resource", "Resource",
           ("Resources", "Primary Resource", "Resource Names", "Kaynak", "Kaynaklar"), True),
    # --- Relationships ---
    Column("Relationships", "predecessor", "Predecessor",
           ("Öncül",), True),
    Column("Relationships", "successor", "Successor",
           ("Ardıl",), True),
    Column("Relationships", "relationship_type", "Relationship Type",
           ("Type", "İlişki Türü", "Bağlantı Türü"), True),
    Column("Relationships", "lag", "Lag",
           ("Gecikme", "Bekleme"), True),
)


def header_key(text: object) -> str:
    """Başlığı karşılaştırma anahtarına çevirir: büyük/küçük harf ve boşluk farkı yok sayılır.

    Türkçe büyük harfler için `casefold` yetmez ("TAŞI" -> "taşi", "İ" -> "i̇"); bu yüzden noktalı ve
    noktasız i aynı harf sayılır. Reader (AYS-2) ve testler başlıkları bu fonksiyonla eşler.
    """
    key = str(text).casefold().replace("i̇", "i").replace("ı", "i")
    return re.sub(r"\s+", " ", key).strip()
