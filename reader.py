from pypdf import PdfReader

class MyPdfReader:
    def __init__(self, file_path, pages=None):
        self.file_path = file_path
        self.pages = pages
    def read_pdf(self, file_path):
        text =""
        reader = PdfReader(file_path)
        number_of_pages = len(reader.pages)

        if(self.pages is not None):
            for page_number in range(self.pages):
                page = reader.pages[page_number]
                text += page.extract_text()
        else:
            for x in range(number_of_pages):
                page = reader.pages[x]
                text += page.extract_text()
            
        return text