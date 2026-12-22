from doc_process import extract_text
from pathlib import Path

file_path = Path('data/homl.pdf')
a = extract_text(file_path)
print(a.keys(), a['char_length'])




