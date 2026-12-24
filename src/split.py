import re

text = "I am happy. I love coding!\nPython is fun? Yes, it is." 

def split_sentences(text):
    """Split after . ! ? or the Hindi danda, and at new lines."""
    parts = re.split(r"(?<=[.!?।])\s+|\n+", text)
    return [p.strip() for p in parts if p.strip()]


r"""
1. (?<=...) checks what comes immediately before.
2. [.!?।] means any one of these punctuation marks.
3. \s+ matches one or more whitespace characters.
"""


