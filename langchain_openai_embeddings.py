from langchain_openai import OpenAIEmbeddings  # Note: AI is capitalized

embed  = OpenAIEmbeddings(model="text-embedding-3-small")
embed_2000  = OpenAIEmbeddings(model="text-embedding-3-small" , dimension=2000) # specify dimension , More dimensions = More detailed text representation
# dimensions are Like describing a color with more values (RGB vs just grayscale) , the more dimensions the better the representation of text
# larger dimensions may capture more nuances but also require more computational resources , and takes time and cost more
input_text = "The meaning of life is TO EAT BIRYANI at 3 AM , my phone numbrt id 1234567890 , this is crazy!"

data = embed.embed_query(input_text)
print(data)
print("Length of embedding vector:")
print(len(data))

