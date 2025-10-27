from typing import List, Optional, Tuple
from config import Colors

_words: Optional[List[str]] = None

def get_words() -> List[str]:
    global _words
    if _words is not None:
        return _words

    _words = []
    with open('words.txt', 'r') as f:
        for line in f:
            _words.append(line.strip())
        f.close()
    return _words

def is_guess_valid(guess: str) -> bool:
    """
    Validate that the guess word received meets the following criteria:
    1. Non empty 5-character string
    2. Alphabets only

    character code range
        upper case: 65 - 90
        lower case: 97 - 122
    """
    l_bound, u_bound = 65, 90
    is_valid = True
    word_len = len(guess)

    if word_len != 5:
        return False
    else:
        for i in range(0, len(guess) - 1):
            c_ord = ord(guess[i])
            if c_ord < l_bound or c_ord > u_bound:
                is_valid = False
                break
    return is_valid

def paint_char(char: str, weight: float) -> Tuple[str, str]:
    if weight == 0:
        return (Colors.GREY + char + Colors.RESET, '⬜')
    elif weight == 0.5:
        return (Colors.YELLOW + char + Colors.RESET, '🟨')
    else:
        return (Colors.GREEN + char + Colors.RESET, '🟩')

def gen_result_row(guess: str, weight: List[float]) -> Tuple[List[str], List[str]]:
    row = []
    row_stats = []
    for i in range(0, len(guess)):
        char = guess[i]
        w = weight[i]
        (c, icon) = paint_char(char, w)

        row.append(c)
        row_stats.append(icon)
    return (row, row_stats)