"""
Morse Code Translator Module
Handles conversion between text and Morse code
"""

MORSE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.',
    'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..',
    'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-',
    'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....',
    '7': '--...', '8': '---..', '9': '----.',
    '0': '-----', ' ': '/'
}

# Create reverse dictionary for Morse to text conversion
REVERSE_MORSE_DICT = {morse: char for char, morse in MORSE_DICT.items()}


class MorseTranslator:
    """
    A class to handle Morse code translation in both directions
    """

    def __init__(self):
        self.MORSE_DICT = MORSE_DICT
        self.REVERSE_MORSE_DICT = REVERSE_MORSE_DICT

    def text_to_morse(self, text: str) -> str:
        """
        Convert text to Morse code

        Args:
            text (str): Input text to convert

        Returns:
            str: Morse code representation
        """
        if not text:
            return ""

        morse_chars = []
        for char in text.upper():
            morse_char = MORSE_DICT.get(char, '')
            if morse_char:
                morse_chars.append(morse_char)

        return ' '.join(morse_chars)

    def morse_to_text(self, morse: str) -> str:
        """
        Convert Morse code to text

        Args:
            morse (str): Input Morse code to convert

        Returns:
            str: Text representation
        """
        if not morse:
            return ""

        # Split by spaces and convert each Morse character
        morse_chars = morse.split()
        text_chars = []

        for morse_char in morse_chars:
            if morse_char in REVERSE_MORSE_DICT:
                text_chars.append(REVERSE_MORSE_DICT[morse_char])

        # Join without spaces, but handle word separators
        result = ''.join(text_chars)
        # Replace forward slashes (word separators) with spaces
        result = result.replace('/', ' ')

        return result

    def is_valid_morse(self, morse: str) -> bool:
        """
        Check if the input string is valid Morse code

        Args:
            morse (str): String to validate

        Returns:
            bool: True if valid Morse code, False otherwise
        """
        if not morse:
            return True

        # Check if all characters are valid Morse characters
        valid_chars = set('.- /')
        return all(char in valid_chars for char in morse)

    def get_morse_alphabet(self) -> dict:
        """
        Get the complete Morse code alphabet

        Returns:
            dict: Dictionary mapping characters to Morse code
        """
        return MORSE_DICT.copy()

    def get_formatted_reference(self) -> str:
        """
        Get a beautifully formatted Morse code alphabet reference

        Returns:
            str: Formatted reference text for display
        """
        content_lines = []

        # Letters section with better formatting
        letters = [char for char in MORSE_DICT.keys() if char.isalpha()]
        letters.sort()

        content_lines.append("╔═══════════════════════════════════════════════════════════╗")
        content_lines.append("║                        LETTERS                            ║")
        content_lines.append("╠═══════════════════════════════════════════════════════════╣")
        content_lines.append("║                                                           ║")

        # Format letters in rows of 4 with exact spacing
        for i in range(0, len(letters), 4):
            row_chars = letters[i:i+4]
            # Pad to ensure we always have 4 items
            while len(row_chars) < 4:
                row_chars.append('')

            # Format each item with exact width of 14 characters
            formatted_items = []
            for char in row_chars:
                if char:
                    morse = MORSE_DICT[char]
                    item = f"{char}: {morse}"
                    formatted_items.append(f"{item:<14}")
                else:
                    formatted_items.append(" " * 14)

            line = f"║{formatted_items[0]} {formatted_items[1]} {formatted_items[2]} {formatted_items[3]}║"
            content_lines.append(line)

        content_lines.append("║                                                           ║")
        content_lines.append("╚═══════════════════════════════════════════════════════════╝")
        content_lines.append("")

        # Numbers section
        numbers = [char for char in MORSE_DICT.keys() if char.isdigit()]
        numbers.sort()

        content_lines.append("╔═══════════════════════════════════════════════════════════╗")
        content_lines.append("║                        NUMBERS                            ║")
        content_lines.append("╠═══════════════════════════════════════════════════════════╣")
        content_lines.append("║                                                           ║")

        # Format numbers in rows of 5 with exact spacing
        for i in range(0, len(numbers), 5):
            row_chars = numbers[i:i+5]
            # Pad to ensure we always have 5 items
            while len(row_chars) < 5:
                row_chars.append('')

            # Format each item with exact width of 11 characters
            formatted_items = []
            for char in row_chars:
                if char:
                    morse = MORSE_DICT[char]
                    item = f"{char}: {morse}"
                    formatted_items.append(f"{item:<11}")
                else:
                    formatted_items.append(" " * 11)

            line = f"║{formatted_items[0]} {formatted_items[1]} {formatted_items[2]} {formatted_items[3]} {formatted_items[4]}║"
            content_lines.append(line)

        content_lines.append("║                                                           ║")
        content_lines.append("╚═══════════════════════════════════════════════════════════╝")
        content_lines.append("")

        # Special characters section
        content_lines.append("╔═══════════════════════════════════════════════════════════╗")
        content_lines.append("║                       SPECIAL                             ║")
        content_lines.append("╠═══════════════════════════════════════════════════════════╣")
        content_lines.append("║                                                           ║")
        content_lines.append("║  Space character: /  (word separator)                     ║")
        content_lines.append("║                                                           ║")
        content_lines.append("║  Usage Instructions:                                      ║")
        content_lines.append("║  • Use spaces between morse characters                    ║")
        content_lines.append("║  • Use '/' to separate words                              ║")
        content_lines.append("║  • Short press space bar = dot (.)                        ║")
        content_lines.append("║  • Long press space bar = dash (-)                        ║")
        content_lines.append("║                                                           ║")
        content_lines.append("╚═══════════════════════════════════════════════════════════╝")

        return "\n".join(content_lines)