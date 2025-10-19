

from langchain_community.document_loaders import WebBaseLoader
from langchain_core.documents import Document


# For extracting content from any website 
# loader = WebBaseLoader("https://hlbhamt.com/category/hamt-talks/")
# loader = WebBaseLoader(["https://hlbhamt.com/category/hamt-talks/","https://en.wikipedia.org/wiki/Cricket"])
# docs = loader.load()
# print(docs[0])


# extract content from plain text
text = "..... put the text you copy pasted here......"
doc = Document(page_content=text)
print(doc)
