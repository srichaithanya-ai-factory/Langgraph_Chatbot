from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
import sqlite3

load_dotenv()

llm = ChatGroq(model='openai/gpt-oss-20b')

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    messages = state['messages']
    response = llm.invoke(messages)
    return {"messages": [response]}

conn=sqlite3.connect(database='chatbot.db', check_same_thread=False)

# Checkpointer
checkpointer = SqliteSaver(conn=conn)

graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpointer)

#test 

# CONFIG={'configurable':{'thread_id':'thread-2'}}

# response=chatbot.invoke(
#     {'messages':[HumanMessage(content="Hi what is my name")]},
#     config=CONFIG
# )

# print(response)

#extract threads

# print(checkpointer.list(None))  create a generator object
def retrieve_thread():
    all_thread=set()
    for item in checkpointer.list(None):
        all_thread.add(item.config['configurable']['thread_id'])

    return list(all_thread)