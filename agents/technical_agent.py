from model.llm import llm
from langchain_core.messages import AIMessage
from rag.retriever import retrieve_context

def technical_agent(state):
    question = state["messages"][-1].content

    context = retrieve_context(question)

    prompt = f"""
        You are a Technical Support Agent for ABC Technologies.

        Use ONLY the retrieved information below.

        Retrieved Information:
        {context}

        Customer Question:
        {question}

        Answer clearly and accurately.
        Give step-by-step help for application errors, crashes, login problems,
        installation issues, upload issues, and configuration issues.
        """

    result = llm.invoke(prompt)

    return {
        "department": "Technical Support",
        "retrieved_context": context,
        "draft_response": result.content,
        "messages": [
            AIMessage(content=result.content)
        ]
    }