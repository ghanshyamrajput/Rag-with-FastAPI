from dotenv import load_dotenv   
from fastapi import FastAPI     
from pydantic import BaseModel,Field 

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough,RunnableParallel

load_dotenv()

app = FastAPI(
    title="Simple Rag with FastAPI",
    description="Basic PDF Rag Pipeline Exposed Through RestAPI"
)


# pydantic classes for validations
class QueryRequest(BaseModel):
    question:str=Field(..., min_length=2,description="User Query")
    
class AnswerResponse(BaseModel):
    status:str
    result:str
    
PDF_path="data/sample.pdf" 


loader = PyPDFLoader(PDF_path)
docs = loader.load()


splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
chunks = splitter.split_documents(docs)
embeddings = HuggingFaceEmbeddings( model_name="sentence-transformers/all-MiniLM-L6-v2" )


vectorstore = InMemoryVectorStore.from_documents(documents=chunks,embedding=embeddings)


retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k":2})

# creating retriver using the vector_store
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# create the model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

#creating parser
parser = StrOutputParser()

# creating the prompt
prompt = ChatPromptTemplate.from_messages([
   ("system","generate response  based on the given context only"),
   ("human","context:{context}\n,question:{question}")
])


# Creating chain
chain = {"question": RunnablePassthrough(), "context": retriever | format_docs} | prompt | model |parser
#sgit

# trial run
#query = input("input your query")
#response = chain.invoke(query)

#print(response)

@app.post("/ask",response_model=AnswerResponse)
def ask_question(req:QueryRequest):
    answer = chain.invoke(req.question)
    return AnswerResponse(status="success 200",result = answer)

