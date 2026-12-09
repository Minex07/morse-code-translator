import sys
import os
from PySide6.QtWidgets import QApplication, QMessageBox
from Window_design import MainWindow


def main():
    try:
        # Check if QApplication already exists
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)

        # Apply the improved purple styling
        app.setStyleSheet("""
            QWidget {
                background-color: #8756A9;
                font-family: 'Segoe UI', Tahoma, Arial, sans-serif;
                font-size: 14px;
            }

            #titleLabel {
                font-size: 24px;
                font-weight: 700;
                padding: 16px 20px;
                background-color: #9F78BA;
                color: white;
                border-radius: 12px;
                margin: 10px 20px 15px 20px;
                border: 2px solid #B08CC8;
            }

            QPushButton {
                background-color: #9F78BA;
                color: white;
                padding: 12px 18px;
                border-radius: 20px;
                border: none;
                font-weight: 600;
                font-size: 14px;
                min-height: 16px;
            }

            QPushButton:hover {
                background-color: #B08CC8;
                transform: translateY(-1px);
            }

            QPushButton:pressed {
                background-color: #513465;
                transform: translateY(1px);
            }

            QPushButton:checked {
                background-color: #513465;
                border: 2px solid #CBB6DA;
            }

            #modeToggleButton {
                background-color: #9F78BA;
                color: white;
                font-size: 16px;
                font-weight: 600;
                border-radius: 25px;
                border: 2px solid #B08CC8;
                padding: 15px 40px;
                min-width: auto;
            }

            #modeToggleButton:hover {
                background-color: #B08CC8;
                border-color: #CBB6DA;
                transform: translateY(-1px);
            }

            #modeToggleButton:pressed {
                background-color: #513465;
                border-color: #9F78BA;
                transform: translateY(1px);
            }

            QLineEdit {
                padding: 12px 15px;
                border-radius: 10px;
                border: 2px solid #B08CC8;
                background-color: #CBB6DA;
                color: #2C1B3D;
                font-size: 14px;
                font-weight: 500;
            }

            QLineEdit:focus {
                border: 2px solid #9F78BA;
                background-color: #D4C4E0;
            }

            QLineEdit::placeholder {
                color: #7A6B85;
                font-style: italic;
            }

            #outputBox {
                background-color: #CBB6DA;
                padding: 16px;
                border-radius: 12px;
                font-family: 'Consolas', 'Courier New', monospace;
                color: #2C1B3D;
                border: 2px solid #B08CC8;
                selection-background-color: #9F78BA;
                selection-color: white;
            }

            QTextEdit:focus {
                border: 2px solid #9F78BA;
            }

            #swapButton {
                background-color: transparent;
                border: 2px solid #CBB6DA;
                font-size: 16px;
                color: #CBB6DA;
                font-weight: 700;
                border-radius: 20px;
            }

            #swapButton:hover {
                background-color: #CBB6DA;
                color: #8756A9;
                border-color: #CBB6DA;
            }

            #swapButton:pressed {
                background-color: #B08CC8;
                color: white;
                border-color: #B08CC8;
            }

            QCheckBox {
                color: white;
                font-size: 13px;
                font-weight: 500;
                spacing: 8px;
            }

            QCheckBox::indicator {
                width: 20px;
                height: 20px;
                border-radius: 6px;
                border: 2px solid #CBB6DA;
                background-color: #8756A9;
            }

            QCheckBox::indicator:checked {
                background-color: #CBB6DA;
                border-color: #9F78BA;
                image: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTIiIGhlaWdodD0iMTIiIHZpZXdCb3g9IjAgMCAxMiAxMiIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTEwIDNMNC41IDguNUwyIDYiIHN0cm9rZT0iIzg3NTZBOSIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiLz4KPC9zdmc+);
            }

            QCheckBox::indicator:hover {
                border-color: #9F78BA;
                background-color: #9F78BA;
            }

            QTextEdit {
                background-color: #CBB6DA;
                border: 2px solid #B08CC8;
                border-radius: 10px;
                padding: 12px;
                color: #2C1B3D;
                font-weight: 500;
            }

            QScrollBar:vertical {
                background-color: #B08CC8;
                width: 12px;
                border-radius: 6px;
            }

            QScrollBar::handle:vertical {
                background-color: #9F78BA;
                border-radius: 6px;
                min-height: 20px;
            }

            QScrollBar::handle:vertical:hover {
                background-color: #8756A9;
            }

            QLabel {
                color: white;
            }
        """)

        # Create and show the main window
        window = MainWindow()
        window.show()

        return app.exec()

    except ImportError as e:
        if "PySide6" in str(e):
            print("Error: PySide6 is not installed.")
            print("Please install it using: pip install PySide6")
        else:
            print(f"Import error: {e}")
        return 1

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())