#!/usr/bin/env python3
"""
IndicatorLabel Example

This example demonstrates various features of the IndicatorLabel widget.
Run with: poetry run python contrib/example.py
"""

import sys

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QSlider,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from indicatorlabel import IndicatorLabel


class ExampleWindow(QWidget):
    """Interactive example window for IndicatorLabel."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("IndicatorLabel - Interactive Example")
        self.resize(600, 500)

        self._setup_ui()

    def _setup_ui(self) -> None:
        """Set up the user interface."""
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(15)

        # === Preview Section ===
        preview_group = QWidget()
        preview_layout = QVBoxLayout(preview_group)
        preview_layout.addWidget(QLabel("<strong>Preview:</strong>"))

        # The indicator label being controlled
        self.indicator = IndicatorLabel()
        self.indicator.text = "Sample Status"
        self.indicator.checked = True
        preview_layout.addWidget(self.indicator, alignment=Qt.AlignmentFlag.AlignCenter)
        preview_layout.addStretch()

        main_layout.addWidget(preview_group)

        # === Controls Section ===
        controls_layout = QVBoxLayout()

        # Text control
        text_layout = QHBoxLayout()
        text_layout.addWidget(QLabel("Text:"))
        self.text_input = QLineEdit(self.indicator.text)
        self.text_input.textChanged.connect(self._on_text_changed)
        text_layout.addWidget(self.text_input)
        controls_layout.addLayout(text_layout)

        # State control
        state_layout = QHBoxLayout()
        state_layout.addWidget(QLabel("State:"))
        self.state_checkbox = QCheckBox("Checked (ON)")
        self.state_checkbox.setChecked(self.indicator.checked)
        self.state_checkbox.stateChanged.connect(self._on_state_changed)
        state_layout.addWidget(self.state_checkbox)
        controls_layout.addLayout(state_layout)

        # Position control
        position_layout = QHBoxLayout()
        position_layout.addWidget(QLabel("Indicator Position:"))
        self.position_combo = QComboBox()
        self.position_combo.addItem("Left", Qt.LayoutDirection.LeftToRight)
        self.position_combo.addItem("Right", Qt.LayoutDirection.RightToLeft)
        self.position_combo.currentIndexChanged.connect(self._on_position_changed)
        position_layout.addWidget(self.position_combo)
        controls_layout.addLayout(position_layout)

        # Indicator size control
        size_layout = QHBoxLayout()
        size_layout.addWidget(QLabel("Indicator Size (px):"))
        self.size_spin = QSpinBox()
        self.size_spin.setRange(4, 50)
        self.size_spin.setValue(self.indicator.indicator_size)
        self.size_spin.valueChanged.connect(self._on_size_changed)
        size_layout.addWidget(self.size_spin)
        controls_layout.addLayout(size_layout)

        # Spacing control
        spacing_layout = QHBoxLayout()
        spacing_layout.addWidget(QLabel("Spacing (px):"))
        self.spacing_spin = QSpinBox()
        self.spacing_spin.setRange(0, 50)
        self.spacing_spin.setValue(self.indicator.spacing)
        self.spacing_spin.valueChanged.connect(self._on_spacing_changed)
        spacing_layout.addWidget(self.spacing_spin)
        controls_layout.addLayout(spacing_layout)

        # Color controls
        colors_layout = QHBoxLayout()

        # ON color
        on_color_layout = QVBoxLayout()
        on_color_layout.addWidget(QLabel("ON Color:"))
        self.on_color_input = QLineEdit("#FF0000")
        self.on_color_input.textChanged.connect(self._on_on_color_changed)
        on_color_layout.addWidget(self.on_color_input)
        colors_layout.addLayout(on_color_layout)

        # OFF color
        off_color_layout = QVBoxLayout()
        off_color_layout.addWidget(QLabel("OFF Color:"))
        self.off_color_input = QLineEdit("#320000")
        self.off_color_input.textChanged.connect(self._on_off_color_changed)
        off_color_layout.addWidget(self.off_color_input)
        colors_layout.addLayout(off_color_layout)

        controls_layout.addLayout(colors_layout)

        # Font size control
        font_layout = QHBoxLayout()
        font_layout.addWidget(QLabel("Font Size:"))
        self.font_slider = QSlider(Qt.Orientation.Horizontal)
        self.font_slider.setRange(8, 32)
        self.font_slider.setValue(12)
        self.font_slider.valueChanged.connect(self._on_font_changed)
        font_layout.addWidget(self.font_slider)
        self.font_size_label = QLabel("12pt")
        font_layout.addWidget(self.font_size_label)
        controls_layout.addLayout(font_layout)

        # Enabled control
        enabled_layout = QHBoxLayout()
        self.enabled_checkbox = QCheckBox("Enabled")
        self.enabled_checkbox.setChecked(True)
        self.enabled_checkbox.stateChanged.connect(self._on_enabled_changed)
        enabled_layout.addWidget(self.enabled_checkbox)
        controls_layout.addLayout(enabled_layout)

        # Animated toggle button
        self.anim_button = QPushButton("Start Auto-Toggle")
        self.anim_button.setCheckable(True)
        self.anim_button.toggled.connect(self._on_anim_toggled)
        controls_layout.addWidget(self.anim_button)

        main_layout.addLayout(controls_layout)

        # === Code Example Section ===
        main_layout.addSpacing(20)
        code_label = QLabel("<strong>Code Example:</strong>")
        main_layout.addWidget(code_label)

        code_text = QLabel(
            "from PySide6.QtCore import Qt\n"
            "from indicatorlabel import IndicatorLabel\n\n"
            "label = IndicatorLabel()\n"
            'label.text = "Status: Active"\n'
            "label.checked = True\n"
            "label.setLayoutDirection(Qt.LayoutDirection.LeftToRight)\n"
            'label.on_color = "#FF0000"  # or QColor(255, 0, 0)\n'
            'label.off_color = "#320000"  # or QColor(50, 0, 0)\n'
            "label.indicator_size = 12\n"
            "label.spacing = 6"
        )
        code_text.setStyleSheet("""
            QLabel {
                color: #333;
                background-color: #f5f5f5;
                border: 1px solid #ddd;
                border-radius: 4px;
                padding: 10px;
                font-family: Consolas, Monaco, monospace;
                font-size: 11px;
            }
        """)
        main_layout.addWidget(code_text)

        main_layout.addStretch()

        # Animation timer
        self._anim_timer = QTimer(self)
        self._anim_timer.timeout.connect(self._toggle_animation)

    def _on_text_changed(self, text: str) -> None:
        """Update indicator text."""
        self.indicator.text = text

    def _on_state_changed(self, state: int) -> None:
        """Update indicator state."""
        self.indicator.checked = bool(state)

    def _on_position_changed(self, index: int) -> None:
        """Update indicator position."""
        position = self.position_combo.currentData()
        self.indicator.setLayoutDirection(position)

    def _on_size_changed(self, value: int) -> None:
        """Update indicator size."""
        self.indicator.indicator_size = value

    def _on_spacing_changed(self, value: int) -> None:
        """Update spacing."""
        self.indicator.spacing = value

    def _on_on_color_changed(self, text: str) -> None:
        """Update ON color."""
        self.indicator.on_color = text
        self.indicator.update()

    def _on_off_color_changed(self, text: str) -> None:
        """Update OFF color."""
        self.indicator.off_color = text
        self.indicator.update()

    def _on_font_changed(self, value: int) -> None:
        """Update font size."""
        font = self.indicator.font()
        font.setPointSize(value)
        self.indicator.setFont(font)
        self.font_size_label.setText(f"{value}pt")

    def _on_enabled_changed(self, state: int) -> None:
        """Update enabled state."""
        self.indicator.setEnabled(bool(state))

    def _on_anim_toggled(self, checked: bool) -> None:
        """Toggle animation on/off."""
        if checked:
            self._anim_timer.start(1000)  # Toggle every second
            self.anim_button.setText("Stop Auto-Toggle")
        else:
            self._anim_timer.stop()
            self.anim_button.setText("Start Auto-Toggle")

    def _toggle_animation(self) -> None:
        """Toggle the indicator state for animation."""
        self.indicator.checked = not self.indicator.checked
        self.state_checkbox.setChecked(self.indicator.checked)


def main() -> int:
    """Run the example application."""
    app = QApplication(sys.argv)

    # Set application-wide font
    font = QFont("Segoe UI", 10)
    app.setFont(font)

    window = ExampleWindow()
    window.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
