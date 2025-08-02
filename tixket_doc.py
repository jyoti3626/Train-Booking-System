from docx import Document

doc = Document()

doc.add_heading('Document Title', 0)

doc.add_paragraph('This is a paragraph in the document.')
doc.save(r'D:\python\project\train\new_document.docx')
