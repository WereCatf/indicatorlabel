"""Demo script for IndicatorLabel widget.

Run with: poetry run python -m indicatorlabel
"""

import sys

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget
from PySide6.QtCore import Qt

from . import IndicatorLabel


def create_demo_widget() -> QWidget:
    """Create a demo widget showcasing IndicatorLabel features."""
    container = QWidget()
    container.setWindowTitle("IndicatorLabel Demo")
    container.resize(500, 300)

    layout = QVBoxLayout(container)
    layout.setSpacing(20)

    # Demo 1: Basic usage with the indicator on left (default)
    label1 = IndicatorLabel()
    label1.text = "System Status: Online"
    label1.checked = True
    layout.addWidget(label1)

    # Demo 2: indicator on right
    label2 = IndicatorLabel()
    label2.text = "Connection: Active"
    label2.checked = True
    label2.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    layout.addWidget(label2)

    # Demo 3: OFF state (dark red)
    label3 = IndicatorLabel()
    label3.text = "Backup Status: Inactive"
    label3.checked = False
    layout.addWidget(label3)

    # Demo 4: Custom colors (blue theme)
    label4 = IndicatorLabel()
    label4.text = "Custom Colors: Blue Theme"
    label4.checked = True
    label4.on_color = "#0066FF"  # Bright blue
    label4.off_color = "#003366"  # Dark blue
    layout.addWidget(label4)

    # Demo 5: Different indicator size
    label5 = IndicatorLabel()
    label5.text = "Large Indicator"
    label5.checked = True
    label5.indicator_size = 20
    label5.spacing = 12
    layout.addWidget(label5)

    # Demo 6: Disabled state (grayed out)
    label6 = IndicatorLabel()
    label6.text = "Disabled State"
    label6.checked = True
    label6.setEnabled(False)
    layout.addWidget(label6)

    # Demo 7: Animated toggle
    label7 = IndicatorLabel()
    label7.text = "Auto-toggling (2s interval)"
    label7.checked = True

    timer = QTimer(label7)
    timer.timeout.connect(lambda: setattr(label7, "checked", not label7.checked))
    timer.start(2000)  # Toggle every 2 seconds

    layout.addWidget(label7)

    # Add some spacing at the bottom
    layout.addStretch()

    return container


def main() -> int:
    """Run the demo application."""
    app = QApplication(sys.argv)

    demo = create_demo_widget()
    demo.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
