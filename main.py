from pathlib import Path
from doc_process import extract_text
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.docstore.document import Document


CHUNK_SIZE=1000
CHUNK_OVERLAP=200


# Text Extraction
file_path = Path('data/homl.pdf')
document_text = extract_text(file_path)

# Chunking
print('Chunking Text ...')
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    length_function=len,
    is_separator_regex=['\n\n', '\n', '. ', ' ', '']
)

text_chunks = text_splitter.split_text(document_text['cleaned_text'])

# create langchain documents of chunks
print('Creating langchain documents ....')
documents = []

for i, chunk in enumerate(text_chunks):
    document = Document(
        page_content=chunk,
        metadata = {
           "chunk_id": i,
           "chunk_lenght": len(chunk),
           "source": 'pdf_document' 
        }
    )
    documents.append(document)

# Create Embeddings
# embedding model
embedding_model = GoogleGenerativeAIEmbeddings(
    model='google-embedding-2',
    vertexai=True,
    project='project_id',
    location='global',
    task_type='RETRIEVAL_DOCUMENT' 
)
print('Embedding Model Ready')

















