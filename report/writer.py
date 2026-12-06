# SQC-FILE
# module:   report
# owner:    arda            second: aysu
# story:    S6, S1
# contract: 02#5.5 write_report, 02#6.2
# depends:  graph.audit.SHAPES_FILES, graph.audit.INDEX_CHECKS, graph.models.AuditReport, graph.metrics (PASS/FAIL/NOT_APPLICABLE)
# status:   wip
"""Excel audit raporu: Summary, Findings ve Method sayfalarını yazar.

Kim kullanır?
    Esra'nın CLI'ı (cli/): her dosyanın denetiminden sonra son adım olarak
    `write_report(report, out_path, shapes_files)` çağırır ve dönen yolu ekrana basar.

Proposal'daki yeri:
    Aktivite modelinin 7. adımı ("the report writer produces the Excel report").
    Story S6: proje yöneticisi Summary sayfasında her kontrolün değerini, eşiğini ve
    Pass / Fail / Not Applicable sonucunu görür. Story S1: okunan aktivite ve ilişki
    sayıları Summary'nin üstünde görünür.

Ne yapmaz?
    Hiçbir oranı, eşiği ya da sonucu hesaplamaz (03 bölüm 5). `graph.audit`'in döndürdüğü
    AuditReport'u olduğu gibi sayfalara döker; `CheckResult.status` metni değişmeden yazılır.
    Girdi dosyasına dokunmaz; raporda girdi dosyasının yolu ya da bilgisayar kullanıcı adı
    bulunmaz, kural dosyalarının yalnızca adları yazılır.

Bu sürümde yalnızca Summary sayfası yazılır (ARD-2). Findings ve Method sayfaları ARD-4'te
eklenir; sayfa adları ve sırası şimdiden sözleşmedeki gibidir (SHEET_NAMES).
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Iterable

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.worksheet import Worksheet

from graph.audit import INDEX_CHECKS, SHAPES_FILES
from graph.metrics import FAIL, NOT_APPLICABLE, PASS
from graph.models import AuditReport, CheckResult

# SQC-CONTRACT(02#5.5): sayfa adları ve sırası sabittir (02 bölüm 6.2).
SHEET_NAMES: tuple[str, str, str] = ("Summary", "Findings", "Method")

SUMMARY_HEADERS: tuple[str, ...] = ("Check", "Name", "Value", "Threshold", "Result", "Offending", "Applicable")

# Sonuç hücresinin rengi yalnızca okumayı kolaylaştırır; metin her zaman yazılır (arda.md tasarım notları).
# Sonuç metinleri graph/metrics.py'deki sabitlerden gelir, burada elle yazılmaz (02 bölüm 3).
_RESULT_FILLS: dict[str, PatternFill] = {
    PASS: PatternFill("solid", fgColor="C6EFCE"),
    FAIL: PatternFill("solid", fgColor="FFC7CE"),
    NOT_APPLICABLE: PatternFill("solid", fgColor="D9D9D9"),
}

_BOLD = Font(bold=True)
_TITLE = Font(bold=True, size=14)


# SQC-CONTRACT(02#5.5)
def write_report(
    report: AuditReport,
    out_path: Path,
    shapes_files: Iterable[str | Path] = SHAPES_FILES,
) -> Path:
    """AuditReport'u bir Excel çalışma kitabına yazar ve dosyanın yolunu döndürür.

    Klasör yoksa oluşturulur, dosya varsa üzerine yazılır (02 bölüm 5.5). `shapes_files`,
    denetimde kullanılan kural dosyalarıdır; CLI `--shapes` ile kopya verirse aynı liste gelir.
    """
    out_path = Path(out_path)
    rules_files = [Path(p) for p in shapes_files]

    workbook = Workbook()
    summary = workbook.active
    summary.title = SHEET_NAMES[0]
    _write_summary(summary, report, rules_files)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(out_path)
    return out_path


def _write_summary(sheet: Worksheet, report: AuditReport, rules_files: list[Path]) -> None:
    """Summary sayfası (02 bölüm 6.2): üstte programın kimliği, altında kontrol başına bir satır."""
    project = report.project
    _put(sheet, 1, 1, "Schedule Quality Checker - Audit summary").font = _TITLE

    # S1: okunan aktivite ve ilişki sayıları raporda görünür.
    details: list[tuple[str, object]] = [
        ("Project", project.name),
        ("Data date", project.data_date),
        ("Activities", len(project.activities)),
        ("Relationships", len(project.relationships)),
        # Yalnızca dosya adları: tam yol bilgisayarın klasör yapısını ve kullanıcı adını gösterebilir.
        ("Rules files", ", ".join(path.name for path in rules_files)),
        ("Generated", datetime.now().replace(microsecond=0)),
    ]
    row = 3
    for label, value in details:
        _put(sheet, row, 1, label).font = _BOLD
        cell = _put(sheet, row, 2, value)
        if label == "Data date":
            cell.number_format = "yyyy-mm-dd"
        elif label == "Generated":
            cell.number_format = "yyyy-mm-dd hh:mm"
        row += 1

    header_row = row + 1
    for column, header in enumerate(SUMMARY_HEADERS, start=1):
        _put(sheet, header_row, column, header).font = _BOLD

    # graph.audit on iki kontrolü numara sırasıyla döndürür (02 bölüm 5.2); sıra yine de burada sabitlenir.
    for offset, number in enumerate(sorted(report.check_results), start=1):
        _write_summary_row(sheet, header_row + offset, report.check_results[number])

    sheet.freeze_panes = sheet.cell(row=header_row + 1, column=1)
    _set_widths(sheet, (10, 34, 12, 14, 16, 11, 12))


def _write_summary_row(sheet: Worksheet, row: int, result: CheckResult) -> None:
    """Bir kontrolün satırı. Değer ve eşik sayı olarak kalır; görünümü hücre biçimi belirler."""
    value_format, threshold_format = _number_formats(result.check_number, result.comparison)

    _put(sheet, row, 1, result.check_number)
    _put(sheet, row, 2, result.check_name)
    # None: değer hesaplanamadı (ör. baseline yok, kontrol 11 ve 14). Hücre boş kalır; 0 yazılmaz.
    value = _put(sheet, row, 3, result.measured_value)
    value.number_format = value_format
    threshold = _put(sheet, row, 4, result.threshold)
    threshold.number_format = threshold_format
    status = _put(sheet, row, 5, result.status)
    fill = _RESULT_FILLS.get(result.status)
    if fill is not None:
        status.fill = fill
    _put(sheet, row, 6, result.offending_count)
    _put(sheet, row, 7, result.total_applicable)


def _number_formats(check_number: int, comparison: str) -> tuple[str, str]:
    """Kontrol 1–11 yüzde (5.0 = %5), indeks kontrolleri (BEI) düz sayıdır.

    Hangi kontrolün indeks olduğu graph.audit.INDEX_CHECKS'ten gelir; koda 14 yazılmaz.
    Değer 100'e bölünmez: hücredeki sayı CheckResult'taki sayının aynısıdır, yalnızca biçimi "%" gösterir.
    """
    prefix = f'"{comparison} "' if comparison else ""
    if check_number in INDEX_CHECKS:
        return "0.00", f"{prefix}0.00"
    return '0.0"%"', f'{prefix}0.0"%"'


def _put(sheet: Worksheet, row: int, column: int, value: object):
    """Hücreye değeri yazar. "=" ile başlayan metin formül olarak değil, düz metin olarak kalır.

    Aktivite adı gibi yükleniciden gelen bir metin "=" ile başlayabilir; openpyxl onu formül sanar.
    Rapor formül ve dış bağlantı içermez (02 bölüm 6.2).
    """
    cell = sheet.cell(row=row, column=column, value=value)
    if isinstance(value, str) and value.startswith("="):
        cell.data_type = "s"
    return cell


def _set_widths(sheet: Worksheet, widths: tuple[int, ...]) -> None:
    for index, width in enumerate(widths, start=1):
        sheet.column_dimensions[sheet.cell(row=1, column=index).column_letter].width = width
