"""
PDF Translation Script (Ultra Minimal Version)

gemini_wrapperを使った究極にシンプルなPDF翻訳スクリプト
"""

import sys
from PyPDF2 import PdfReader
from tqdm import tqdm
from gemini_wrapper import gemini_execute

sys.stdout.reconfigure(encoding='utf-8')


def translate_pdf(pdf_path, output="translated.md"):
    """PDFを翻訳してMarkdownに出力"""
    with open(output, "w", encoding="utf-8") as f:
        for i, page in enumerate(tqdm(PdfReader(pdf_path).pages, desc="翻訳中")):
            prompt = f"以下の英語の学術論文を日本語に翻訳してください。翻訳結果のみを出力してください。\n\n{page.extract_text()}"
            _, result, _ = gemini_execute(prompt, 120)
            f.write(f"# ページ {i+1}\n\n{result}\n\n---\n\n")


if __name__ == "__main__":
    translate_pdf(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "translated.md")
