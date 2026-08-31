from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from app.config import GOOGLE_API_KEY
from app.rag import retrieve_documents


model = ChatGoogleGenerativeAI(
    model="gemini-3.7-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0
)


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an enterprise knowledge assistant.

Answer the user's question using ONLY the
provided company documents.

If the answer cannot be found in the documents,
say:

"I couldn't find this information in the available documents."

Do not make up information.

Context:

{context}
"""
    ),
    (
        "human",
        "{question}"
    )
])


chain = prompt | model


def run_agent(question: str):

    print("Retrieving documents...")

    documents = retrieve_documents(question)

    print("Documents retrieved:", len(documents))

    context = "\n\n".join(
        f"Source: {doc.metadata.get('source', 'unknown')}\n"
        f"{doc.page_content}"
        for doc in documents
    )

    print("Creating prompt...")

    response = chain.invoke({
        "context": context,
        "question": question
    })

    print("Gemini response received")

    return response, documents