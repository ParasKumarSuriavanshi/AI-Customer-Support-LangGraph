from model.llm import llm
from langchain_core.messages import AIMessage
from rag.retriever import retrieve_context

def billing_agent(state):
    question = state["messages"][-1].content
    query = question.lower()

    context = retrieve_context(question)

    approval_keywords = [
        "refund",
        "cancel subscription",
        "subscription cancellation",
        "cancel my plan",
        "compensation",
        "escalate to management",
        "management"
    ]

    needs_approval = any(word in query for word in approval_keywords)

    if needs_approval:
        approval_status = "pending_human_approval"
    else:
        approval_status = "not_required"

    prompt = f"""
        You are a Billing Support Agent for ABC Technologies.

        Use ONLY the retrieved information below.

        Retrieved Information:
        {context}

        Customer Question:
        {question}

        Human Approval Required:
        {needs_approval}

        Approval Status:
        {approval_status}

        Rules:
        - Help with invoices, payments, charges, and billing queries.
        - Do NOT approve refund requests automatically.
        - Do NOT approve subscription cancellation automatically.
        - Do NOT approve compensation requests automatically.
        - If human approval is required, clearly say the request is sent to a human supervisor.

        Answer clearly and professionally.
        """

    result = llm.invoke(prompt)

    return {
        "department": "Billing",
        "retrieved_context": context,
        "needs_approval": needs_approval,
        "approval_status": approval_status,
        "draft_response": result.content,
        "messages": [
            AIMessage(content=result.content)
        ]
    }