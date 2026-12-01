# SQC-FILE
# module:   tests.synthetic
# owner:    mehmet          second: ardac
# story:    S1, S7
# contract: 02#5.7
# depends:  -
# status:   wip
"""Sentetik program üreteci: hatasız program ve tohumlanmış hatalar (tests/synthetic/DESIGN.md)."""

from tests.synthetic.generator import SeededDefect, generate_programme

__all__ = ["SeededDefect", "generate_programme"]
