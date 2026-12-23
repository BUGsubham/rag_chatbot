from pathlib import Path
from pypdf import PdfReader
from tqdm import tqdm
import os
import json
import re


def extract_text(path: str | os.PathLike[str]) -> dict:
    """
    Takes path of pdf Document as string or pathlib.Path 
    Returns:
        Python Object containing all the raw text 
        with some meta data
    """
    result = {}
    file_path = ''
    if type(path) == "str":
        file_path = Path(path).resolve()
    else:
        file_path = path

    if not file_path.exists():
        raise FileNotFoundError(f"{file_path} No such file or directory")

    CACHE_DIR = Path('.cache').resolve()
    CACHE_FILE_PATH = CACHE_DIR / 'raw_text.json'
    if CACHE_FILE_PATH.exists():
        print("Using cache from", str(CACHE_FILE_PATH))
        with open(CACHE_FILE_PATH, "r") as f:
            result = json.load(f)
            return result

    pdf_reader = PdfReader(file_path)
    print('Extracting Text ....')
    for page in tqdm(pdf_reader.pages):
        page_text = page.extract_text()
        result['raw_text'] = result.get('raw_text', '') + page_text

    print('Cleaning Text ....')
    result['cleaned_text'] = clean_text(result['raw_text'])

    result['num_pages'] = len(pdf_reader.pages)
    json_str = json.dumps(result)

    CACHE_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(CACHE_FILE_PATH, 'w') as f:
        _ = f.write(json_str)
    print('Extracted text saved to', str(CACHE_FILE_PATH))
    return result   


def clean_text(text: str) -> str:
    cleaned = re.sub(r'\s+', ' ', text)
    cleaned = re.sub(r'[\x00-\x1F\x7F]', '', cleaned)

    return cleaned.strip()




