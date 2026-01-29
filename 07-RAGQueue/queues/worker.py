from openai import OpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore


#Vector embeddings
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

#Vector db
vector_db = QdrantVectorStore.from_existing_collection(
    url="http://localhost:6333",
    collection_name="learning rag",
    embedding=embedding_model)


client = OpenAI()


# This is going to run inside the queue worker
def process_query(query:str):
    print("Searching chunks", query)
    search_result = vector_db.similarity_search(query=query)
    context = "\n\n\n".join([f"Page Content: {result.page_content}\n" for result in search_result])
    
    SYSTEM_PROMPT= f"""
    You are a helpfull AI Assistant who answeres user query based on the available context retrieved from a PDF file along with page_contents and page number.
    
    You should only ans the user based on the following context and navigate the user to open the right page number to know more.
    
    Context:
    {context}
    """
    
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role":"system","content": SYSTEM_PROMPT},
            {"role":"user", "content": user_query}
        ]
    )
    print(response.choices[0].message.content)
    return response.choices[0].message.content
    
    

