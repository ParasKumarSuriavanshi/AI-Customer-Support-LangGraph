from model.llm import llm
from langchain_core.messages import AIMessage
from rag.retriever import retrieve_context


def sales_agent(state):
    question = state["messages"][-1].content

    context = retrieve_context(question)

    prompt = f"""
        You are a Sales Support Agent for ABC Technologies.

        Use ONLY the retrieved information below.

        Retrieved Information:
        {context}

        Customer Question:
        {question}

        Answer clearly and professionally.
        Help with product information, subscription plans, pricing details, and plan recommendations.
        """

    result = llm.invoke(prompt)

    return {
        "department": "Sales",
        "retrieved_context": context,
        "draft_response": result.content,
        "messages": [
            AIMessage(content=result.content)
        ]
    }