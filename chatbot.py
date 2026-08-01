from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage


llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key="your_api_key"
)

print("Gemini Chatbot (Type 'exit' to quit)")

while True:
    user = input("me: ")

    if user.lower() == "exit":
        print("THANK YOU!")
        break

    response = llm.invoke([HumanMessage(content=user)])

    print("Gemini:", response.content)