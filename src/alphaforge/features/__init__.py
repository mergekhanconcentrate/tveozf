# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Feature construction: wide market panels and point-in-time fundamentals."""

from alphaforge.features.fundamentals import DERIVED_FIELDS, FundamentalView
from alphaforge.features.panel import MarketPanel, build_panel, industry_dummies

__all__ = [
    "MarketPanel",
    "build_panel",
    "industry_dummies",
    "FundamentalView",
    "DERIVED_FIELDS",
]
