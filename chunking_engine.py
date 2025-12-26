import fitz
import re
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

def extract_text_with_pages(pdf_path):
    doc = fitz.open(pdf_path)
    full_text = ""
    position_to_page = []
    current_pos = 0
    for page_num in range(doc.page_count):
        page = doc.load_page(page_num)
        text = page.get_text()
        if "Table of Contents" in text or ("Contents" in text and len(text.split('\n')) > 20):
            continue
        full_text += text
        position_to_page.append((current_pos, current_pos + len(text), page_num + 1))
        current_pos += len(text)
    doc.close()
    return full_text, position_to_page

def get_page_for_position(position_to_page, pos):
    for start, end, page in position_to_page:
        if start <= pos < end:
            return page
    return None

def split_by_pattern(text, pattern, start_pos=0):
    """Splits text but returns the matched header to be used as metadata for sub-chunks."""
    matches = list(re.finditer(pattern, text, re.IGNORECASE))
    if not matches:
        return [("General", text, start_pos)]
    
    chunks = []
    # Handle text before the first match
    if matches[0].start() > 0:
        chunks.append(("General", text[:matches[0].start()], start_pos))
    
    for i in range(len(matches)):
        header = matches[i].group().strip()
        start = matches[i].start()
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        chunk_content = text[start:end]
        chunks.append((header, chunk_content, start_pos + start))
    return chunks

def split_text_hierarchically(text, start_pos=0):
    chapter_pattern = r'Chapter\s+[IVXLCDM]+'
    chapter_chunks = split_by_pattern(text, chapter_pattern, start_pos)
    
    all_final_chunks = []
    
    for chap_header, chap_text, chap_start in chapter_chunks:
        section_pattern = r'Section\s+\d+'
        section_chunks = split_by_pattern(chap_text, section_pattern, chap_start)
        
        for sec_header, sec_text, sec_start in section_chunks:
            # Determine the "Active Rule ID" from the hierarchy
            active_rule = f"{chap_header} | {sec_header}" if sec_header != "General" else chap_header
            
            # If section is large, break into paragraphs while preserving the rule context
            if len(sec_text) > 1000:
                para_chunks = split_into_paragraphs(sec_text, sec_start, chunk_size=1000, overlap=150)
                for p_content, p_start in para_chunks:
                    all_final_chunks.append({
                        "content": p_content,
                        "start_pos": p_start,
                        "rule_id": active_rule
                    })
            else:
                all_final_chunks.append({
                    "content": sec_text,
                    "start_pos": sec_start,
                    "rule_id": active_rule
                })
                
    return all_final_chunks

def split_into_paragraphs(text, start_pos, chunk_size, overlap):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = splitter.split_text(text)
    return [(chunk, start_pos) for chunk in chunks]

def get_structured_chunks(pdf_path="policies/Master Direction - Know Your Customer (KYC) Direction, 2016.pdf"):
    full_text, position_to_page = extract_text_with_pages(pdf_path)
    # The new hierarchical function now returns a list of dicts with rule_id already assigned
    raw_chunks = split_text_hierarchically(full_text)
    
    structured_chunks = []
    for chunk_data in raw_chunks:
        page_no = get_page_for_position(position_to_page, chunk_data["start_pos"])
        
        structured_chunk = {
            "content": chunk_data["content"].strip(),
            "metadata": {
                "source": os.path.basename(pdf_path),
                "page_no": page_no,
                "rule_id": chunk_data["rule_id"], # Correctly inherited rule ID
                "document_type": "RBI_Regulation"
            }
        }
        structured_chunks.append(structured_chunk)
    return structured_chunks

def main():
    # Ensure directory exists for safety in local runs
    if not os.path.exists("policies"):
        print("Error: 'policies' folder not found.")
        return

    structured_chunks = get_structured_chunks()
    for i, chunk in enumerate(structured_chunks[:3]):
        print(f"Chunk {i+1}:")
        print(f"Rule ID: {chunk['metadata']['rule_id']}")
        print(f"Page: {chunk['metadata']['page_no']}")
        print(f"Content Snippet: {chunk['content'][:150]}...")
        print("-" * 30)

if __name__ == "__main__":
    main()