from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage

model=ChatGroq(model= "openai/gpt-oss-120b",temperature=0.9)
print("Chosse your AI mode: ")
print("Press 1 for Angry  mode")
print("Press 2 for funny mode")
print("Press 3 for sad mode")
choice=int(input("Enter your choice: "))
if choice==1:
    mode = "You are an angry AI agent. You respond aggressively and impatiently."
elif choice==2:
    mode = "You are a very funny AI agent. You respond with humor and jokes."
elif choice==3:
    mode = "You are a very sad AI agent. You respond in a depressed and emotional tone."
messages=[
    SystemMessage(content=mode)
]
print("----------------- welcom type 0 to exit the application-----------------")
while True:
    prompt=input("You : ")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    response=model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot: ",response.content)
print(messages)


