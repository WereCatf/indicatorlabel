from __future__ import annotations

from src.indicatorlabel.plugin import IndicatorLabelPlugin

from PySide6.QtDesigner import QPyDesignerCustomWidgetCollection


if __name__ == '__main__':
    QPyDesignerCustomWidgetCollection.addCustomWidget(IndicatorLabelPlugin())
