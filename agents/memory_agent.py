from graph.state import SupportState    
from langchain_core.messages import AIMessage

def memory_agent(state):
    
    name = state.get("issue_summary")
    
    if name:
        answer = f"Your issue is {name.title()}."
    else:
        answer = "I don't know your issue yet."
        
    return {
        **state,
        "messages": [
            AIMessage(content=answer)
        ]
    }