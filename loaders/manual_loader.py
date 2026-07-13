import os
from pypdf import PdfReader


def load_documents(folder_path: str) -> list[Document]:
    doc = []
    if(os.path.exists(folder_path)):

        for file in os.listdir(folder_path):
            file_path = os.path.join(folder_path,file)

            #skip subfolders
            if not os.path.isfile(file_path):
                continue
            
            if file_path.lower().endswith(".pdf"):
                reader = PdfReader(file_path)
                content = ""

                for page in reader.pages:
                    content += (pages.extract_text() + "") + "\n"
            elif file_path.lower().endswith(".txt")
                with open(file_path,'r',encoding='utf-8') as f:
                    content = f.read()
            else:
                print(f"Folder does not exist: {folder_path}")
                continue
            
            if content.strip():
                doc.append(
                    Document(
                        text=content,
                        metadata={
                            "file_name": file_name,
                            "file_path": file_path
                        },
                    )
                )
    return doc
            
                


