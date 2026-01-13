import PyPDF2
import os
import re

def load_and_chunk_pdf(file_path, chunk_size=500):
    """
    Load a PDF file and chunk it.

    Args:
        file_path: Path to the PDF file.
        chunk_size: Character per chunk.

    Returns:
        List of text chunks.
    """
    chunks = []

    with open(file_path, 'rb') as f:
        pdf_reader = PyPDF2.PdfReader(f)
        full_text = ""
        for page in pdf_reader.pages:
            text = page.extract_text()
            if text:
                text = text.replace('\n', ' ')
                full_text += text + " "

        sentences = re.split(r'(?<=[.!?])\s+', full_text)

        current_chunk = ""

        for sentence in sentences:
            # Check if adding the next sentence exceeds the chunk_size
            if len(current_chunk) + len(sentence) <= chunk_size:
                current_chunk += sentence + " "
            else:
                # If chunk is full, add to list and start a new one
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + " "
        
        # Don't forget the last chunk remaining in the buffer
        if current_chunk:
            chunks.append(current_chunk.strip())
            
    return chunks

chunked = load_and_chunk_pdf("Python For Dummies.pdf", chunk_size=500)

print(f"Total chunks created: {len(chunked)}")

for i, chunk in enumerate(chunked[:5]):
    print(f"Chunk {i+1}")
    print("TEXT:", chunk[0][:200], "...\n")  # Print first 200 characters of each chunk