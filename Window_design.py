import sys
from PySide6.QtWidgets import (QMainWindow, QVBoxLayout, QHBoxLayout, QWidget,
                               QLabel, QLineEdit, QPushButton, QTextEdit,
                               QCheckBox, QMessageBox, QButtonGroup, QDialog, QGridLayout, QSizePolicy)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon
from translator import MorseTranslator
from Window_logic import MorseInputHandler, AudioPlayer

class VirtualKeyboardDialog(QDialog):
    """Virtual keyboard dialog for text input"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.setWindowTitle("Virtual Keyboard")
        self.setFixedSize(600, 300)  # Adjusted size for better layout
        self.setWindowFlags(Qt.Dialog)

        layout = QVBoxLayout(self)
        layout.setSpacing(0)  # Remove spacing between rows
        layout.setContentsMargins(0, 0, 0, 0)  # Remove margins around the main layout

        # Title
        title = QLabel("Virtual Keyboard")
        title.setStyleSheet("""
            color: white;
            font-weight: bold;
            font-size: 16px;
            padding: 10px;
            background-color: #9F78BA;
            border-radius: 8px;
            margin-bottom: 10px;
        """)
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Keyboard layout using QHBoxLayouts for each row
        keyboard_widget = QWidget()
        keyboard_layout = QVBoxLayout(keyboard_widget)  # Main layout is vertical
        keyboard_layout.setSpacing(0)  # Remove spacing between rows in the keyboard
        keyboard_layout.setContentsMargins(0, 0, 0, 0)

        # Define keyboard layout
        keys = [
            ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'],
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L'],
            ['Z', 'X', 'C', 'V', 'B', 'N', 'M']
        ]

        # Create keyboard rows and buttons
        for key_row in keys:
            row_layout = QHBoxLayout()  # Horizontal layout for each row
            row_layout.setSpacing(0)  # Remove spacing between buttons in the row
            row_layout.setContentsMargins(0, 0, 0, 0)

            for char in key_row:
                btn = QPushButton(char)
                btn.setMinimumSize(40, 30)  # Adjusted button size
                btn.setMaximumSize(40, 30)  # Adjusted button size
                btn.setFont(QFont("Arial", 12))
                btn.setStyleSheet("""
                    QPushButton {
                        background-color: #9F78BA;
                        color: white;
                        border-radius: 0px;  /* Remove button border radius */
                        border: 1px solid #B08CC8;
                        font-weight: 600;
                        font-size: 14px;
                        margin: 0px; /* Remove button margins */
                        padding: 0px; /* Remove button padding */
                    }
                    QPushButton:hover {
                        background-color: #B08CC8;
                    }
                    QPushButton:pressed {
                        background-color: #513465;
                    }
                """)
                btn.clicked.connect(lambda checked, c=char: self.insert_character(c))
                row_layout.addWidget(btn)

            keyboard_layout.addLayout(row_layout)  # Add the row to the main layout

        # Space button (span multiple columns)
        space_layout = QHBoxLayout()
        space_layout.setSpacing(0)
        space_layout.setContentsMargins(0, 0, 0, 0)
        space_btn = QPushButton("SPACE")
        space_btn.setMinimumSize(120, 30)  # Adjusted button size
        space_btn.setMaximumSize(120, 30)  # Adjusted button size
        space_btn.setFont(QFont("Arial", 12))
        space_btn.setStyleSheet("""
            QPushButton {
                background-color: #9F78BA;
                color: white;
                border-radius: 0px;  /* Remove button border radius */
                border: 1px solid #B08CC8;
                font-weight: 600;
                font-size: 14px;
                margin: 0px; /* Remove button margins */
                padding: 0px; /* Remove button padding */
            }
            QPushButton:hover {
                background-color: #B08CC8;
            }
            QPushButton:pressed {
                background-color: #513465;
            }
        """)
        space_btn.clicked.connect(lambda: self.insert_character(' '))
        space_layout.addWidget(space_btn)

        # Backspace button
        backspace_layout = QHBoxLayout()
        backspace_layout.setSpacing(0)
        backspace_layout.setContentsMargins(0, 0, 0, 0)
        backspace_btn = QPushButton("⌫")
        backspace_btn.setMinimumSize(50, 30)  # Adjusted button size
        backspace_btn.setMaximumSize(50, 30)  # Adjusted button size
        backspace_btn.setFont(QFont("Arial", 12))
        backspace_btn.setStyleSheet("""
            QPushButton {
                background-color: #B08CC8;
                color: white;
                border-radius: 0px;  /* Remove button border radius */
                border: 1px solid #CBB6DA;
                font-weight: 600;
                font-size: 16px;
                margin: 0px; /* Remove button margins */
                padding: 0px; /* Remove button padding */
            }
            QPushButton:hover {
                background-color: #CBB6DA;
                color: #8756A9;
            }
            QPushButton:pressed {
                background-color: #513465;
                color: white;
            }
        """)
        backspace_btn.clicked.connect(self.backspace)
        backspace_layout.addWidget(backspace_btn)

        # Create a layout for the space and backspace buttons
        bottom_buttons_layout = QHBoxLayout()
        bottom_buttons_layout.addStretch()  # Add stretch to push buttons to the center
        bottom_buttons_layout.addLayout(space_layout)
        bottom_buttons_layout.addLayout(backspace_layout)
        bottom_buttons_layout.addStretch()  # Add stretch to push buttons to the center
        keyboard_layout.addLayout(bottom_buttons_layout)

        # Add stretch before and after the keyboard widget to center it vertically
        layout.addStretch()  # Stretch before
        layout.addWidget(keyboard_widget)
        layout.addStretch()  # Stretch after

        # Close button
        close_button = QPushButton("Close")
        close_button.setStyleSheet("""
            QPushButton {
                background-color: #9F78BA;
                color: white;
                padding: 10px 20px;
                border-radius: 15px;
                border: none;
                font-weight: 600;
                font-size: 14px;
                min-height: 16px;
            }
            QPushButton:hover {
                background-color: #B08CC8;
            }
            QPushButton:pressed {
                background-color: #513465;
            }
        """)
        close_button.clicked.connect(self.close)

        button_layout = QVBoxLayout()
        button_layout.addWidget(close_button)
        layout.addLayout(button_layout)

        # Apply dialog styling
        self.setStyleSheet("""
            QDialog {
                background-color: #8756A9;
                font-family: 'Segoe UI', Tahoma, Arial, sans-serif;
            }
        """)

    def insert_character(self, char):
        """Insert character into the parent window's input field"""
        if self.parent_window and hasattr(self.parent_window, 'input_field'):
            current_text = self.parent_window.input_field.text()
            cursor_pos = self.parent_window.input_field.cursorPosition()
            new_text = current_text[:cursor_pos] + char + current_text[cursor_pos:]
            self.parent_window.input_field.setText(new_text)
            self.parent_window.input_field.setCursorPosition(cursor_pos + 1)

    def backspace(self):
        """Remove character before cursor in the parent window's input field"""
        if self.parent_window and hasattr(self.parent_window, 'input_field'):
            current_text = self.parent_window.input_field.text()
            cursor_pos = self.parent_window.input_field.cursorPosition()
            if cursor_pos > 0:
                new_text = current_text[:cursor_pos - 1] + current_text[cursor_pos:]
                self.parent_window.input_field.setText(new_text)
                self.parent_window.input_field.setCursorPosition(cursor_pos - 1)

class MorseAlphabetDialog(QDialog):
    """Dialog window to display Morse alphabet"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Morse Code Alphabet")
        self.setFixedSize(650, 450)  # Increased from 500x350 to 650x450
        self.setWindowFlags(Qt.Dialog)

        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)

        # Title
        title = QLabel("Morse Code Alphabet")
        title.setStyleSheet("""
            color: white; 
            font-weight: bold; 
            font-size: 16px; 
            padding: 10px;
            background-color: #9F78BA;
            border-radius: 8px;
            margin-bottom: 10px;
        """)
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Reference content
        reference_text = QTextEdit()
        reference_text.setStyleSheet("""
            background-color: #CBB6DA;
            border: 2px solid #B08CC8;
            border-radius: 10px;
            padding: 25px;
            color: #2C1B3D;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 13px;
            font-weight: 500;
            line-height: 1.6;
        """)
        reference_text.setReadOnly(True)

        # Get the formatted reference from the translator
        reference_text.setText(MorseTranslator().get_formatted_reference())
        layout.addWidget(reference_text)

        # Close button
        close_button = QPushButton("Close")
        close_button.setStyleSheet("""
            QPushButton {
                background-color: #9F78BA;
                color: white;
                padding: 10px 20px;
                border-radius: 15px;
                border: none;
                font-weight: 600;
                font-size: 14px;
                min-height: 16px;
            }
            QPushButton:hover {
                background-color: #B08CC8;
            }
            QPushButton:pressed {
                background-color: #513465;
            }
        """)
        close_button.clicked.connect(self.close)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(close_button)
        button_layout.addStretch()
        layout.addLayout(button_layout)

        # Apply dialog styling
        self.setStyleSheet("""
            QDialog {
                background-color: #8756A9;
                font-family: 'Segoe UI', Tahoma, Arial, sans-serif;
            }
        """)


class MainWindow(QMainWindow):
    """Main application window for Morse Code Translator"""

    def __init__(self):
        super().__init__()
        self.translator = MorseTranslator()
        self.audio_player = AudioPlayer()
        self.morse_input_handler = MorseInputHandler()
        self.text_to_morse_mode = True  # True = Text to Morse, False = Morse to Text

        # Keep references to dialogs to prevent garbage collection
        self.reference_dialog = None
        self.keyboard_dialog = None

        self.setWindowTitle("Morse Code Translator")
        self.setFixedSize(600, 700)  # Reduced width from 800 to 600
        self.setMinimumSize(600, 700)  # Reduced minimum width from 800 to 600

        self.setup_ui()
        self.setup_connections()
        self.setup_morse_input()

    def setup_ui(self):
        """Set up the user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(25, 25, 25, 25)  # Reduced horizontal margins from 30 to 25

        # Title Section
        title_container = QWidget()
        title_layout = QVBoxLayout(title_container)
        title_layout.setSpacing(10)
        title_layout.setContentsMargins(0, 0, 0, 0)

        title_label = QLabel("Morse Code Translator")
        title_label.setObjectName("titleLabel")
        title_label.setAlignment(Qt.AlignCenter)
        title_layout.addWidget(title_label)

        # Current mode display
        self.current_mode_label = QLabel("Current Mode: Text to Morse Code")
        self.current_mode_label.setStyleSheet("""
            color: #CBB6DA;
            font-size: 13px;
            font-weight: 500;
            margin-bottom: 5px;
        """)
        self.current_mode_label.setAlignment(Qt.AlignCenter)
        title_layout.addWidget(self.current_mode_label)

        # Single mode toggle button
        mode_button_container = QWidget()
        mode_button_layout = QHBoxLayout(mode_button_container)
        mode_button_layout.setContentsMargins(0, 0, 0, 0)

        self.mode_toggle_button = QPushButton("Text → Morse Code")
        self.mode_toggle_button.setObjectName("modeToggleButton")
        self.mode_toggle_button.setMinimumHeight(50)  # Keep the height
        self.mode_toggle_button.adjustSize()  # Auto-size to content

        mode_button_layout.addStretch()  # Center the button
        mode_button_layout.addWidget(self.mode_toggle_button)
        mode_button_layout.addStretch()  # Center the button

        title_layout.addWidget(mode_button_container)
        main_layout.addWidget(title_container)

        # Input Section
        input_container = QWidget()
        input_layout = QVBoxLayout(input_container)
        input_layout.setSpacing(8)
        input_layout.setContentsMargins(0, 0, 0, 0)

        self.input_label = QLabel("Enter text:")
        self.input_label.setStyleSheet("color: white; font-weight: 600; font-size: 14px;")
        input_layout.addWidget(self.input_label)

        # Input field with clear button next to it (was reference button)
        input_field_layout = QHBoxLayout()
        input_field_layout.setSpacing(8)
        input_field_layout.setContentsMargins(0, 0, 0, 0)

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Type your text here...")
        self.input_field.setMinimumHeight(40)  # Slightly smaller height
        input_field_layout.addWidget(self.input_field)

        # Clear button (moved from controls section)
        self.clear_button = QPushButton("⟳")  # Refresh/reset icon to match the pasted code
        self.clear_button.setToolTip("Clear all input and output")
        self.clear_button.setStyleSheet("""
            QPushButton {
                background-color: #9F78BA;
                color: white;
                padding: 6px 8px;
                border-radius: 12px;
                border: 1px solid #B08CC8;
                font-weight: 600;
                font-size: 16px;
                max-width: 35px;
                max-height: 35px;
                min-width: 35px;
                min-height: 35px;
            }
            QPushButton:hover {
                background-color: #B08CC8;
                border-color: #CBB6DA;
            }
            QPushButton:pressed {
                background-color: #513465;
            }
        """)
        input_field_layout.addWidget(self.clear_button)

        # Virtual keyboard button
        self.keyboard_button = QPushButton("⌨")  # Keyboard icon
        self.keyboard_button.setToolTip("Show Virtual Keyboard")
        self.keyboard_button.setStyleSheet("""
            QPushButton {
                background-color: #9F78BA;
                color: white;
                padding: 6px 8px;
                border-radius: 12px;
                border: 1px solid #B08CC8;
                font-weight: 600;
                font-size: 16px;
                max-width: 35px;
                max-height: 35px;
                min-width: 35px;
                min-height: 35px;
            }
            QPushButton:hover {
                background-color: #B08CC8;
                border-color: #CBB6DA;
            }
            QPushButton:pressed {
                background-color: #513465;
            }
        """)
        input_field_layout.addWidget(self.keyboard_button)

        input_layout.addLayout(input_field_layout)

        main_layout.addWidget(input_container)

        # Control buttons section
        controls_container = QWidget()
        controls_layout = QHBoxLayout(controls_container)
        controls_layout.setSpacing(12)  # Increased spacing since we have fewer buttons
        controls_layout.setContentsMargins(0, 0, 0, 0)

        # Reference button (moved from input section)
        self.reference_button = QPushButton("ABC")  # Simple ABC text icon to match UI style
        self.reference_button.setToolTip("Show Morse Alphabet")
        self.reference_button.setMinimumHeight(40)
        self.reference_button.setMinimumWidth(80)  # Reduced width for shorter text

        self.play_button = QPushButton("Play Audio")
        self.play_button.setMinimumHeight(40)
        self.play_button.setMinimumWidth(100)  # Slightly increased width

        # Center the buttons by adding stretch on both sides
        controls_layout.addStretch()
        controls_layout.addWidget(self.reference_button)
        controls_layout.addWidget(self.play_button)
        controls_layout.addStretch()

        main_layout.addWidget(controls_container)

        # Output Section
        output_container = QWidget()
        output_layout = QVBoxLayout(output_container)
        output_layout.setSpacing(8)
        output_layout.setContentsMargins(0, 0, 0, 0)

        self.output_label = QLabel("Morse Code Output:")
        self.output_label.setStyleSheet("color: white; font-weight: 600; font-size: 14px;")
        output_layout.addWidget(self.output_label)

        self.output_box = QTextEdit()
        self.output_box.setObjectName("outputBox")
        self.output_box.setMinimumHeight(150)
        self.output_box.setReadOnly(True)
        output_layout.addWidget(self.output_box)

        main_layout.addWidget(output_container)

        # Morse Input Section
        morse_input_container = QWidget()
        morse_input_layout = QVBoxLayout(morse_input_container)
        morse_input_layout.setSpacing(8)
        morse_input_layout.setContentsMargins(0, 0, 0, 0)

        # Morse input checkbox
        self.morse_input_checkbox = QCheckBox("Enable Morse Input (Space Bar)")
        morse_input_layout.addWidget(self.morse_input_checkbox)

        # Current morse display
        self.current_morse_label = QLabel("Current Morse: ")
        self.current_morse_label.setStyleSheet("color: white; font-weight: 600; font-size: 14px;")
        morse_input_layout.addWidget(self.current_morse_label)

        # Instructions
        self.instructions_label = QLabel("Morse Input Inactive")
        self.instructions_label.setStyleSheet("color: #CBB6DA; font-size: 12px; font-style: italic;")
        self.instructions_label.setWordWrap(True)
        morse_input_layout.addWidget(self.instructions_label)

        main_layout.addWidget(morse_input_container)

    def setup_connections(self):
        """Set up signal connections"""
        # Mode toggle button
        self.mode_toggle_button.clicked.connect(self.toggle_mode)

        # Control buttons
        self.clear_button.clicked.connect(self.clear_all)
        self.play_button.clicked.connect(self.play_morse_audio)

        # Input field
        self.input_field.textChanged.connect(self.on_input_changed)

        # Morse input
        self.morse_input_checkbox.toggled.connect(self.toggle_morse_input)

        # Reference button
        self.reference_button.clicked.connect(self.show_reference_dialog)

        # Virtual keyboard button
        self.keyboard_button.clicked.connect(self.show_virtual_keyboard)

    def setup_morse_input(self):
        """Set up Morse input handling"""
        # Install event filter for the main window
        self.installEventFilter(self.morse_input_handler)

        # Connect morse input signals
        self.morse_input_handler.morse_updated.connect(self.update_current_morse)
        self.morse_input_handler.char_completed.connect(self.on_morse_char_completed)

    def toggle_mode(self):
        """Toggle between text-to-morse and morse-to-text modes"""
        self.text_to_morse_mode = not self.text_to_morse_mode

        if self.text_to_morse_mode:
            self.input_label.setText("Enter text:")
            self.input_field.setPlaceholderText("Type your text here...")
            self.output_label.setText("Morse Code Output:")
            self.mode_toggle_button.setText("Text → Morse Code")
            self.current_mode_label.setText("Current Mode: Text to Morse Code")
        else:
            self.input_label.setText("Enter Morse code:")
            self.input_field.setPlaceholderText("Enter Morse code (dots and dashes)...")
            self.output_label.setText("Text Output:")
            self.mode_toggle_button.setText("Morse Code → Text")
            self.current_mode_label.setText("Current Mode: Morse Code to Text")

        self.clear_all()

    def translate_text(self):
        """Translate input text based on current mode"""
        input_text = self.input_field.text().strip()

        if not input_text:
            self.output_box.clear()
            return

        try:
            if self.text_to_morse_mode:
                result = self.translator.text_to_morse(input_text)
            else:
                if not self.translator.is_valid_morse(input_text):
                    QMessageBox.warning(self, "Invalid Input",
                                        "Please enter valid Morse code (only dots, dashes, and spaces).")
                    return
                result = self.translator.morse_to_text(input_text)

            self.output_box.setText(result)

        except Exception as e:
            QMessageBox.critical(self, "Translation Error", f"An error occurred: {str(e)}")

    def clear_all(self):
        """Clear all input and output fields"""
        self.input_field.clear()
        self.output_box.clear()
        self.morse_input_handler.reset_current_morse()

    def play_morse_audio(self):
        """Play audio of the current Morse code"""
        morse_code = ""

        if self.text_to_morse_mode:
            morse_code = self.output_box.toPlainText()
        else:
            morse_code = self.input_field.text()

        if not morse_code:
            QMessageBox.information(self, "No Morse Code",
                                    "No Morse code to play. Please translate some text first.")
            return

        if not self.translator.is_valid_morse(morse_code):
            QMessageBox.warning(self, "Invalid Morse Code",
                                "Cannot play invalid Morse code.")
            return

        try:
            self.audio_player.play_morse_sound(morse_code)
        except Exception as e:
            QMessageBox.warning(self, "Audio Error", f"Could not play audio: {str(e)}")

    def on_input_changed(self):
        """Handle input field changes for real-time translation"""
        if self.input_field.text():
            self.translate_text()
        else:
            self.output_box.clear()

    def toggle_morse_input(self, enabled):
        """Toggle Morse input via keyboard"""
        self.morse_input_handler.set_enabled(enabled)
        if enabled:
            self.setFocus()  # Give focus to main window for key events
            self.instructions_label.setText(
                "Morse Input Active - Short press Space = dot (.), Long press Space = dash (-), Enter = complete character, Escape = clear")
            self.instructions_label.setStyleSheet(
                "color: #9FDE9F; font-size: 12px; font-style: italic; font-weight: 600;")  # Green color for active
        else:
            self.instructions_label.setText("Morse Input Inactive")
            self.instructions_label.setStyleSheet("color: #CBB6DA; font-size: 12px; font-style: italic;")

    def update_current_morse(self, morse):
        """Update the current Morse code display"""
        self.current_morse_label.setText(f"Current Morse: {morse}")

    def on_morse_char_completed(self):
        """Handle completed Morse character"""
        # Get the current morse code being built
        current_morse = self.morse_input_handler.current_morse

        if current_morse:
            # Convert morse to character
            from translator import REVERSE_MORSE_DICT
            if current_morse in REVERSE_MORSE_DICT:
                char = REVERSE_MORSE_DICT[current_morse]

                # Add character to input field
                current_text = self.input_field.text()
                if char == '/':  # Word separator becomes space
                    self.input_field.setText(current_text + ' ')
                else:
                    self.input_field.setText(current_text + char)

                # Trigger translation if in text-to-morse mode
                if self.text_to_morse_mode:
                    self.translate_text()

    def show_reference_dialog(self):
        """Show the Morse alphabet reference in a dialog window"""
        if self.reference_dialog is None or not self.reference_dialog.isVisible():
            self.reference_dialog = MorseAlphabetDialog(self)
            self.reference_dialog.show()
        else:
            self.reference_dialog.raise_()
            self.reference_dialog.activateWindow()

    def show_virtual_keyboard(self):
        """Show the virtual keyboard dialog"""
        if self.keyboard_dialog is None or not self.keyboard_dialog.isVisible():
            self.keyboard_dialog = VirtualKeyboardDialog(self)
            self.keyboard_dialog.show()
        else:
            self.keyboard_dialog.raise_()
            self.keyboard_dialog.activateWindow()

    def keyPressEvent(self, event):
        """Handle key press events for Morse input"""
        # Let the morse input handler process the event first
        if self.morse_input_handler.eventFilter(self, event):
            return

        # If not handled by morse input, pass to parent
        super().keyPressEvent(event)

    def keyReleaseEvent(self, event):
        """Handle key release events for Morse input"""
        # Let the morse input handler process the event first
        if self.morse_input_handler.eventFilter(self, event):
            return

        # If not handled by morse input, pass to parent
        super().keyReleaseEvent(event)