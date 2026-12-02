# SQC-FILE
# module:   tests.synthetic
# owner:    mehmet          second: ardac
# story:    S1, S7
# contract: 02#5.7
# depends:  graph.models, reader.template
# status:   wip
"""Sentetik program üreteci: hatasız program, tohumlanmış hatalar ve şablon yazımı (tests/synthetic/DESIGN.md)."""

from tests.synthetic.generator import SeededDefect, generate_programme
from tests.synthetic.writer import write_template

__all__ = ["SeededDefect", "generate_programme", "write_template"]
