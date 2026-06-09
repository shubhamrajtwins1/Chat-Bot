from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

text = "What is EV retrofitting?"
embedding = model.encode(text)

print(len(embedding))