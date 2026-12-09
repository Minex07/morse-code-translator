"""
Window Logic Module
Handles Morse code input via keyboard (space bar for dots/dashes)
"""

from PySide6.QtCore import QObject, QEvent, QTimer, Signal, Qt
from PySide6.QtWidgets import QMessageBox
import time


class MorseInputHandler(QObject):
    """
    Handles real-time Morse code input using space bar
    Short press = dot (.), Long press = dash (-)
    """

    # Signals
    morse_updated = Signal(str)  # Emits current Morse code being built
    char_completed = Signal()    # Emits when a character is completed

    def __init__(self):
        super().__init__()
        self.enabled = False
        self.press_time = None
        self.current_morse = ""

        # Timer for character completion detection
        self.timer = QTimer()
        self.timer.setInterval(2000)  # 2 seconds of inactivity completes a character
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.finish_character)

        # Timing thresholds (in seconds)
        self.dot_threshold = 0.25  # Presses shorter than this are dots

    def set_enabled(self, enabled: bool):
        """
        Enable or disable Morse input handling

        Args:
            enabled (bool): Whether to enable Morse input
        """
        self.enabled = enabled
        if not enabled:
            self.reset_current_morse()

    def reset_current_morse(self):
        """Reset the current Morse code buffer"""
        self.current_morse = ""
        self.timer.stop()
        self.morse_updated.emit("")

    def eventFilter(self, obj, event):
        """
        Filter keyboard events for Morse input

        Args:
            obj: The object that received the event
            event: The event to filter

        Returns:
            bool: True if event was handled, False otherwise
        """
        if not self.enabled:
            return False

        # Handle space bar press (start timing)
        if event.type() == QEvent.KeyPress and event.key() == Qt.Key_Space:
            if self.press_time is None:  # Prevent key repeat
                self.press_time = time.time()
            return True

        # Handle space bar release (determine dot or dash)
        elif event.type() == QEvent.KeyRelease and event.key() == Qt.Key_Space:
            if self.press_time is not None:
                duration = time.time() - self.press_time
                self.press_time = None

                # Add dot or dash based on duration
                if duration < self.dot_threshold:
                    self.current_morse += "."
                else:
                    self.current_morse += "-"

                # Emit updated Morse code and restart timer
                self.morse_updated.emit(self.current_morse)
                self.timer.start()
            return True

        # Handle Enter key (force character completion)
        elif event.type() == QEvent.KeyPress and event.key() == Qt.Key_Return:
            if self.enabled:
                self.finish_character()
                return True

        # Handle Escape key (clear current Morse)
        elif event.type() == QEvent.KeyPress and event.key() == Qt.Key_Escape:
            if self.enabled:
                self.reset_current_morse()
                return True

        return False

    def finish_character(self):
        """
        Complete the current character and emit signal
        """
        if self.current_morse:
            self.char_completed.emit()
            self.current_morse = ""
            self.timer.stop()
            self.morse_updated.emit("")


class AudioPlayer:
    """
    Handles audio playback of Morse code
    """

    def __init__(self):
        self.dot_duration = 100   # milliseconds
        self.dash_duration = 300  # milliseconds
        self.frequency = 750      # Hz
        self.symbol_pause = 0.1   # seconds between symbols
        self.char_pause = 0.3     # seconds between characters
        self.word_pause = 0.7     # seconds between words

    def play_morse_sound(self, morse_code: str):
        """
        Play audio representation of Morse code

        Args:
            morse_code (str): Morse code to play
        """
        try:
            # Try to import winsound for Windows
            import winsound
            import time

            for i, symbol in enumerate(morse_code):
                if symbol == '.':
                    winsound.Beep(self.frequency, self.dot_duration)
                elif symbol == '-':
                    winsound.Beep(self.frequency, self.dash_duration)
                elif symbol == ' ':
                    time.sleep(self.char_pause)
                    continue  # Skip the symbol pause for spaces
                elif symbol == '/':
                    time.sleep(self.word_pause)
                    continue  # Skip the symbol pause for word separators

                # Pause between symbols (except for spaces and word separators)
                if symbol in '.-' and i < len(morse_code) - 1:
                    time.sleep(self.symbol_pause)

        except ImportError:
            # winsound not available, try alternative methods
            try:
                # Try using pygame for cross-platform audio
                import pygame
                import numpy as np

                pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

                sample_rate = 22050

                for i, symbol in enumerate(morse_code):
                    if symbol == '.':
                        duration = self.dot_duration / 1000.0
                    elif symbol == '-':
                        duration = self.dash_duration / 1000.0
                    elif symbol == ' ':
                        time.sleep(self.char_pause)
                        continue
                    elif symbol == '/':
                        time.sleep(self.word_pause)
                        continue
                    else:
                        continue

                    # Generate sine wave
                    frames = int(duration * sample_rate)
                    arr = np.zeros((frames, 2))

                    for j in range(frames):
                        wave = 4096 * np.sin(2 * np.pi * self.frequency * j / sample_rate)
                        arr[j] = [wave, wave]

                    sound = pygame.sndarray.make_sound(arr.astype(np.int16))
                    sound.play()
                    time.sleep(duration)

                    # Pause between symbols
                    if symbol in '.-' and i < len(morse_code) - 1:
                        time.sleep(self.symbol_pause)

                pygame.mixer.quit()

            except ImportError:
                # Neither winsound nor pygame available
                QMessageBox.information(None, "Audio Unavailable",
                                      "Audio playback not available on this system.\n"
                                      "Install pygame for cross-platform audio support:\n"
                                      "pip install pygame")

        except Exception as e:
            QMessageBox.warning(None, "Audio Error", f"Error playing Morse audio: {e}")
            print(f"Audio playback error: {e}")