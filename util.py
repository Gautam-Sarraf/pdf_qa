import fitz  # this is pymupdf
from openai import OpenAI

# FUNCTION 1: extract_text(filepath)
# opens the PDF at filepath
# loops through every page and extracts text
# returns one big string with all the text joined together
# hint: fitz.open(filepath) gives you a doc
#       looping over doc gives you pages
#       page.get_text() gives you the text of that page


def extract_text(file_path):
    doc = fitz.open(file_path)
    pages = [page.get_text() for page in doc]
    return "\n\n".join(pages)

# FUNCTION 2: build_system_prompt(pdf_text)
# takes the extracted text string
# returns a system prompt string like this:
# "You are a helpful assistant. Answer questions based only on the
#  following document content:\n\n{pdf_text}"


def build_system_prompt(pdf_text):
    return f"You are a helpful assistant. Answer questions based only on the following document content:\n\n{pdf_text}"