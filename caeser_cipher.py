import string
import collections

class CaeserCipher:
    """
    A toy implementation of Caeser/shift cipher invented by Julies Caeser around 58 BCE 
    during his military campaigns to protect his confidential battlefield orders.
    """
    def __init__(self, shift):
        self.shift = shift
        self.lowercase = string.ascii_lowercase

    def _transform_text(self, message, direction):
        transformed_letters = []
        for letter in message:
            idx = self.lowercase.find(letter.lower())
            # Handle special characters by retaining them as is
            if idx == -1:
                transformed_letters.append(letter)
                continue
            
            # Use direction to determine if we add or subtract the shift
            new_idx = (idx + self.shift * direction) % len(self.lowercase)
            new_letter = self.lowercase[new_idx]
            transformed_letters.append(new_letter.upper() if letter.isupper() else new_letter)
        return ''.join(transformed_letters)

    def encrypt(self, message):
        "Encrypts a plain english message by shifting the letters"
        return self._transform_text(message, direction=1)
    
    def decrypt(self, message):
        "Decrypts an encrypted cipher text by unshifting the letters"
        return self._transform_text(message, direction=-1)


class CaesarBreaker:
    """
    A class to break Caesar ciphers using frequency analysis.
    It assumes the most frequent letter in the ciphertext corresponds to one of
    the most frequent letters in the English language.
    """
    _ENG_FREQ_ORDER = ['e','t','a','o','i','n','s','r','h','d','l','u','c','m','f','y','w','g','p','b','v','k','x','q','j','z']
    _COMMON_ENGLISH_WORDS = ["the", "is", "was", "be", "to", "of", "and", "or", "a", "in", "that", "this", "have", "it", "yes", "no"]

    @staticmethod
    def _find_most_rep_lowercase(text):
        """Finds the most repeated lowercase letter in a given text."""
        counts = collections.Counter(c for c in text.lower() if c in string.ascii_lowercase)
        if not counts:
            return None
        return counts.most_common(1)[0][0]

    @staticmethod
    def _score_text(text):
        """Scores text by counting how many common words appear in it."""
        score = 0
        text_lower = f" {text.lower()} "
        for word in CaesarBreaker._COMMON_ENGLISH_WORDS:
            score += text_lower.count(f" {word} ")
        return score

    def solve(self, ciphertext, num_guesses=5):
        """Attempts to solve the cipher by trying a number of frequency-based guesses."""
        most_rep_letter = self._find_most_rep_lowercase(ciphertext)
        if most_rep_letter is None:
            return "No letters found to analyze."

        best_guess, best_score = "", -1
        for i in range(min(num_guesses, len(self._ENG_FREQ_ORDER))):
            shift = ord(most_rep_letter) - ord(self._ENG_FREQ_ORDER[i])
            guess_text = CaeserCipher(shift=shift).decrypt(ciphertext)
            score = self._score_text(guess_text)
            if score > best_score:
                best_score, best_guess = score, guess_text
        return best_guess
