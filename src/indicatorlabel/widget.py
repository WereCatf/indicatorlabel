from __future__ import annotations
from typing import TYPE_CHECKING
from collections.abc import Sequence

from PySide6.QtCore import Property, Signal, QEvent
from PySide6.QtGui import QColor, QFont, QPainter, QPaintEvent, QPalette
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QSizePolicy,
    QWidget,
)
from PySide6.QtCore import QSize
from PySide6.QtCore import Qt


class IndicatorLabel(QWidget):
    """A non-interactive widget with a text label alongside a coloured indicator.

    The indicator's position be changed to be on the left or the right side of the label
    and its colour can be set for both the `checked` and `unchecked` states.

    Properties:
        `text`: The label text displayed next to the indicator.
        `checked`: `True` or `False`.
        `on_color`: `QColor` for the indicator when `checked`==`True`.
        `off_color`: `QColor` for the indicator when `checked`==`False`.
        `indicator_size`: Diameter of the indicator in pixels (minimum: 4).
        `spacing`: Pixels between the indicator and text.

    Signals:
        `stateChanged(bool)`: Emitted when the checked state changes.

    Example:
        >>> from PySide6.QtWidgets import QApplication
        >>> from indicatorlabel import IndicatorLabel
        >>> app = QApplication([])
        >>> label = IndicatorLabel()
        >>> label.text = "Status: Active"
        >>> label.checked = True
    """

    stateChanged = Signal(bool)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)

        self._text = ""
        self._checked = True
        self._on_color = QColor(255, 0, 0)
        self._off_color = QColor(50, 0, 0)
        self._indicator_size = 12
        self._spacing = 6
        self._alignment = Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft
        self._margin = 8

        self._label = QLabel(self)
        self._label.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)
        self._label.setSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self._indicator = QWidget(self)
        self._indicator.setSizePolicy(
            QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed
        )
        self._indicator.setMinimumSize(
            self._indicator_size + self._spacing, self._indicator_size
        )

        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(
            self._margin, self._margin, self._margin, self._margin
        )
        self._layout.setSpacing(0)
        self._layout.addStretch(0)
        self._layout.addWidget(self._indicator)
        self._layout.addWidget(self._label)
        self._layout.addStretch(1)
        self._layout.setHorizontalSizeConstraint(
            QHBoxLayout.SizeConstraint.SetNoConstraint
        )
        self._layout.setVerticalSizeConstraint(
            QHBoxLayout.SizeConstraint.SetMinimumSize
        )

        self._update_appearance()

    def changeEvent(self, event):
        if event.type() == QEvent.Type.LayoutDirectionChange:
            super().changeEvent(event)
            alignment = self._alignment
            self._alignment = ~self._alignment
            self.alignment = alignment

    if TYPE_CHECKING:
        alignment: Qt.AlignmentFlag
    else:
        # Property: alignment
        @Property(Qt.AlignmentFlag)
        def alignment(self) -> Qt.AlignmentFlag:
            return self._alignment

        @alignment.setter
        def alignment(self, alignment: Qt.AlignmentFlag) -> None:
            if self._alignment != alignment:
                self._alignment = alignment
                if self.layoutDirection() == Qt.LayoutDirection.RightToLeft and (
                    alignment & Qt.AlignmentFlag.AlignLeft
                    or alignment & Qt.AlignmentFlag.AlignRight
                ):
                    alignment = (
                        alignment
                        ^ Qt.AlignmentFlag.AlignRight
                        ^ Qt.AlignmentFlag.AlignLeft
                    )
                if alignment & Qt.AlignmentFlag.AlignLeft:
                    self._layout.setStretch(0, 0)
                    self._layout.setStretch(3, 1)
                elif alignment & Qt.AlignmentFlag.AlignRight:
                    self._layout.setStretch(0, 1)
                    self._layout.setStretch(3, 0)
                elif alignment & Qt.AlignmentFlag.AlignHCenter:
                    self._layout.setStretch(0, 1)
                    self._layout.setStretch(3, 1)

    if TYPE_CHECKING:
        text: str
    else:
        # Property: text
        @Property(str)
        def text(self) -> str:
            return self._text

        @text.setter
        def text(self, value: str) -> None:
            if self._text != value:
                self._text = value
                self._label.setText(value)

    if TYPE_CHECKING:
        checked: bool
    else:
        # Property: checked
        @Property(bool)
        def checked(self) -> bool:
            return self._checked

        @checked.setter
        def checked(self, value: bool) -> None:
            if self._checked != value:
                self._checked = value
                self.update()
                self.stateChanged.emit(value)

    def isChecked(self) -> bool:
        return self.checked

    def setChecked(self, checked: bool) -> None:
        self.checked = checked

    if TYPE_CHECKING:
        on_color: QColor | str
    else:
        # Property: on_color
        @Property(QColor)
        def on_color(self) -> QColor:
            return self._on_color

        @on_color.setter
        def on_color(self, value: QColor | str) -> None:
            color = QColor().fromString(value) if isinstance(value, str) else value
            if self._on_color != color:
                self._on_color = color
                if self._checked:
                    self.update()

    def setOnColor(self, color: QColor | str) -> None:
        self.on_color = color

    if TYPE_CHECKING:
        off_color: QColor | str
    else:
        # Property: off_color
        @Property(QColor)
        def off_color(self) -> QColor:
            return self._off_color

        @off_color.setter
        def off_color(self, value: QColor | str) -> None:
            color = QColor().fromString(value) if isinstance(value, str) else value
            if self._off_color != color:
                self._off_color = color
                self.update()

    def setOffColor(self, color: QColor | str) -> None:
        self.off_color = color

    if TYPE_CHECKING:
        indicator_size: int
    else:
        # Property: indicator_size
        @Property(int)
        def indicator_size(self) -> int:
            return self._indicator_size

        @indicator_size.setter
        def indicator_size(self, value: int) -> None:
            size = max(4, int(value))
            if self._indicator_size != size:
                self._indicator_size = size
                self.updateGeometry()
                self.update()

        def setIndicatorSize(self, size: int) -> None:
            self.indicator_size = size

    if TYPE_CHECKING:
        spacing: int
    else:
        # Property: spacing
        @Property(int)
        def spacing(self) -> int:
            return self._spacing

        @spacing.setter
        def spacing(self, value: int) -> None:
            if self._spacing != value:
                self._spacing = max(0, int(value))
                self.updateGeometry()
                self._update_layout()
                self.update()

        def setSpacing(self, spacing: int) -> None:
            self.spacing = spacing

    def setFont(self, font: QFont | str | Sequence[str]) -> None:
        self._label.setFont(font)
        self.updateGeometry()
        self.update()

    def font(self) -> QFont:
        return self._label.font()

    def _update_appearance(self) -> None:
        self._label.setText(self._text)

    def sizeHint(self) -> QSize:
        label_min = self._label.sizeHint()
        total_width = (
            self._indicator_size + self._spacing + label_min.width()
        ) + self._margin * 2
        total_height = (
            max(self._indicator_size, label_min.height())
        ) + self._margin * 2
        return QSize(total_width, total_height)

    def minimumSizeHint(self) -> QSize:
        label_min = self._label.minimumSizeHint()
        total_width = (
            self._indicator_size + self._spacing + label_min.width()
        ) + self._margin * 2
        total_height = (
            max(self._indicator_size, label_min.height())
        ) + self._margin * 2
        return QSize(total_width, total_height)

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        if not self.isEnabled():
            color = self.palette().color(
                QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text
            )
        else:
            color = self._on_color if self._checked else self._off_color

        indicator_rect = self._indicator.geometry()
        indicator_y = (self.height() - self._indicator_size) // 2

        if self.layoutDirection() == Qt.LayoutDirection.LeftToRight:
            indicator_x = indicator_rect.left()
        else:
            indicator_x = indicator_rect.right() - self._indicator_size

        painter.setBrush(color)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(
            indicator_x, indicator_y, self._indicator_size, self._indicator_size
        )

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._update_layout()

    def _update_layout(self) -> None:
        self._indicator.setMinimumSize(
            self._indicator_size + self._spacing, self._indicator_size
        )
