import os
from typing import List, Optional, Set


class TextReader:
    def __init__(self, file1: str = "text1.txt", file2: str = "text2.txt") -> None:
        self.file1 = file1
        self.file2 = file2

    def read_texts(self) -> Optional[List[str]]:
        if not os.path.exists(self.file1) or not os.path.exists(self.file2):
            return None
        try:
            with open(self.file1, "r", encoding="utf-8") as f1:
                t1 = f1.read()
            with open(self.file2, "r", encoding="utf-8") as f2:
                t2 = f2.read()
            return [t1, t2]
        except OSError:
            return None

    def _tokenize_words(self, text: str) -> List[str]:
        words: List[str] = []
        current: List[str] = []
        for ch in text:
            if ch.isalnum() or ch == "_":
                current.append(ch)
            else:
                if current:
                    words.append("".join(current))
                    current = []
        if current:
            words.append("".join(current))
        return words

    def find_common_pattern(self, min_len: int = 5) -> Optional[str]:
        texts = self.read_texts()
        if not texts:
            return None
        t1, t2 = texts[0], texts[1]
        w1 = [w for w in self._tokenize_words(t1) if len(w) >= min_len]
        w2set: Set[str] = set([w for w in self._tokenize_words(t2) if len(w) >= min_len])
        best: Optional[str] = None
        for w in w1:
            if w in w2set and (best is None or len(w) > len(best)):
                best = w
        if best:
            return best
        max_len = 50
        upper = min(max_len, len(t1))
        for L in range(upper, min_len - 1, -1):
            seen: Set[str] = set()
            for i in range(0, len(t1) - L + 1):
                sub = t1[i : i + L]
                if sub in seen:
                    continue
                seen.add(sub)
                if sub in t2:
                    return sub
        return None


__all__ = [
    "TextReader",
]


