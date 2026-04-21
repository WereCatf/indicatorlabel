from __future__ import annotations

from PySide6.QtDesigner import QDesignerCustomWidgetInterface
from PySide6.QtGui import QIcon, QPainter, QColor, QPixmap
from PySide6.QtCore import Qt

try:
    from .widget import IndicatorLabel
except ImportError:
    from widget import IndicatorLabel  # type: ignore


class IndicatorLabelPlugin(QDesignerCustomWidgetInterface):
    """Plugin interface for IndicatorLabel in PySide6 Designer.

        This class provides the metadata and factory methods required by
        PySide6 Designer to integrate the IndicatorLabel widget into its
    toolbox and property editor.
    """

    def __init__(self, parent=None):
        super().__init__()
        self._initialized = False

    def initialize(self, formEditor):
        if self._initialized:
            return
        self._initialized = True

    def isInitialized(self):
        return self._initialized

    def createWidget(self, parent):
        return IndicatorLabel(parent)

    def name(self):
        return "IndicatorLabel"

    def group(self):
        return ""

    def icon(self):
        pixmap = QPixmap(22, 22)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.setBrush(QColor(255, 0, 0))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(2, 7, 8, 8)

        painter.setPen(QColor(100, 100, 100))
        painter.drawLine(13, 9, 20, 9)
        painter.drawLine(13, 13, 20, 13)

        painter.end()

        return QIcon(pixmap)

    def toolTip(self):
        return "A label with a colored indicator next to it."

    def whatsThis(self):
        return (
            "IndicatorLabel is a display-only widget showing a text label "
            "with a configurable filled indicator. The indicator can be "
            "positioned on the left or right side and changes color based on "
            "the `checked` state."
        )

    def isContainer(self):
        return False

    def includeFile(self):
        return "indicatorlabel"

    def domXml(self):
        return """
        <ui language="c++">
            <widget class="IndicatorLabel" name="indicatorLabel">
                <property name="geometry">
                    <rect>
                        <x>0</x>
                        <y>0</y>
                        <width>150</width>
                        <height>30</height>
                    </rect>
                </property>
                <property name="text">
                    <string>Indicator Label</string>
                </property>
                <property name="checked">
                    <bool>true</bool>
                </property>
                <property name="indicator_size">
                    <number>12</number>
                </property>
                <property name="spacing">
                    <number>6</number>
                </property>
                <property name="on_color">
                    <color>
                    <red>255</red>
                    <green>0</green>
                    <blue>0</blue>
                    </color>
                </property>
                <property name="off_color">
                    <color>
                    <red>50</red>
                    <green>0</green>
                    <blue>0</blue>
                    </color>
                </property>
                <property name="alignment">
                    <enum>Qt::AlignmentFlag::AlignLeft</enum>
                </property>
            </widget>
        </ui>
        """
