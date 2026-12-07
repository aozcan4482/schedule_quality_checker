# SQC-FILE
# module:   reader
# owner:    aysu            second: esra
# story:    S2
# contract: 02#5.4 errors.py
# depends:  -
# status:   wip
"""Reader'ın hata türleri.

Şablonda bir sorun varsa `read_programme` bir `TemplateError` atar ve hiçbir `Project` dönmez (K-010):
yanlış bir rapor, hiç rapor olmamasından kötüdür (S2). Hata, kullanıcının bütün sorunları tek seferde
görmesi için eksik sayfaları, eksik başlıkları ve okunamayan hücrelerin hepsini taşır. CLI (Esra) bu
hatayı yakalar, mesajı gösterir ve rapor yazmadan çıkar. Mesajlar İngilizcedir (K-006).
"""

from __future__ import annotations

from dataclasses import dataclass

# Dosyanın kendisi okunamıyorsa (boş, bozuk ya da .xlsx olmayan dosya) hata bu "sayfa" adıyla ve 0. satırla verilir.
FILE_ERROR_SHEET = "(workbook)"


# SQC-CONTRACT(02#5.4): alan adları ve sırası sabittir.
@dataclass(frozen=True)
class CellError:
    """Okunamayan tek bir hücre ya da başlık: nerede olduğu ve neden okunamadığı."""

    sheet: str
    row: int                # Excel satır numarası (başlık 1. satır)
    column: str             # şablondaki başlık
    value: str
    message: str            # İngilizce, kullanıcıya gösterilebilir (K-006)

    def __str__(self) -> str:
        if self.row == 0:
            return self.message
        return f"{self.sheet}!{self.column} row {self.row}: {self.message}"


# SQC-CONTRACT(02#5.4): öznitelik adları sabittir.
class TemplateError(Exception):
    """Şablon okunamadı: eksik sayfalar, eksik başlıklar ya da okunamayan hücreler.

    Listelerden en az biri doludur. `str(error)` bütün sorunları satır satır verir.
    """

    def __init__(
        self,
        missing_sheets: list[str] | None = None,
        missing_columns: list[tuple[str, str]] | None = None,
        cell_errors: list[CellError] | None = None,
    ) -> None:
        self.missing_sheets: list[str] = list(missing_sheets or [])
        self.missing_columns: list[tuple[str, str]] = list(missing_columns or [])
        self.cell_errors: list[CellError] = list(cell_errors or [])
        super().__init__(self._describe())

    def _describe(self) -> str:
        lines = ["The programme template cannot be read; no report was written."]
        for sheet in self.missing_sheets:
            lines.append(f"Missing sheet: {sheet}")
        for sheet, header in self.missing_columns:
            lines.append(f"Missing column: {header} (sheet {sheet})")
        for error in self.cell_errors:
            label = "Unreadable file" if error.row == 0 else "Unreadable cell"
            lines.append(f"{label}: {error}")
        return "\n".join(lines)
