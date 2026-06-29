 
from langgraph.graph import StateGraph,START,END
from langchain_ollama import ChatOllama
from typing import TypedDict,Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import  BaseMessage,HumanMessage
from langgraph.checkpoint.memory import InMemorySaver

model=ChatOllama(model="llama3.2")

class ChatState(TypedDict):
    messages:Annotated[list[BaseMessage],add_messages]

def chat(state:ChatState):
     messages=state["messages"]
     response=model.invoke(messages)
     return {"messages":[response]}


memory=InMemorySaver()
graph=StateGraph(ChatState)

graph.add_node("chat",chat)

graph.add_edge(START,"chat")
graph.add_edge("chat",END)


chatbot=graph.compile(checkpointer=memory)

def get_response(message:str,thread_id):
    
    response=chatbot.invoke(
        {"messages":[
            HumanMessage(content=message)
            ]
        } ,
        config={"configurable":{
                             "thread_id":thread_id
                              }
                }
            )
            
    
    return response["messages"][-1].content
