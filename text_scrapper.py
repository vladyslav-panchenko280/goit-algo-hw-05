import os
from typing import Optional
import requests


URL_1 = "https://drive.google.com/file/d/18_R5vEQ3eDuy2VdV3K5Lu-R-B-adxXZh/view"
URL_2 = "https://drive.google.com/file/d/18BfXyQcmuinEI_8KDSnQm4bLx6yIFS_w/view"


class TextScrapper:
    def __init__(self, url1: str = URL_1, url2: str = URL_2,
                 file1: str = "text1.txt", file2: str = "text2.txt") -> None:
        self.url1 = url1
        self.url2 = url2
        self.file1 = file1
        self.file2 = file2

    def _extract_pre_text(self, html_text: str) -> Optional[str]:
        lower = html_text.lower()
        start_pre = lower.find("<pre")
        if start_pre == -1:
            return None
        start_gt = lower.find(">", start_pre)
        if start_gt == -1:
            return None
        end_pre = lower.find("</pre>", start_gt)
        if end_pre == -1:
            return None
        inner = html_text[start_gt + 1 : end_pre]
        return inner.strip()

    def _to_uc_url(self, url: str) -> str:
        marker = "/file/d/"
        idx = url.find(marker)
        if idx != -1:
            start = idx + len(marker)
            end = url.find("/", start)
            file_id = url[start:end] if end != -1 else url[start:]
            return f"https://drive.google.com/uc?export=download&id={file_id}"
        return url

    def fetch_text_from_url(self, url: str) -> Optional[str]:
        try:
            uc_url = self._to_uc_url(url)
            response = requests.get(uc_url, timeout=30)
            response.raise_for_status()
            html_text = response.text
            pre_text = self._extract_pre_text(html_text)
            return pre_text if pre_text is not None else html_text
        except requests.RequestException:
            return None

    def ensure_text_file(self, path: str, url: str) -> bool:
        if os.path.exists(path):
            return True
        content = self.fetch_text_from_url(url)
        if content is None:
            return False
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return True

    def ensure_text_files(self) -> bool:
        ok1 = self.ensure_text_file(self.file1, self.url1)
        ok2 = self.ensure_text_file(self.file2, self.url2)
        return ok1 and ok2


__all__ = [
    "TextScrapper",
]


