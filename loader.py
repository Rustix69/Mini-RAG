import pymupdf

def extract_text(path) :
    doc = pymupdf.open(path)
    text = ""

    for page in doc : 
        text += page.get_text()

    doc.close()

    return text

