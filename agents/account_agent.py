from model.llm import llm
from langchain_core.messages import AIMessage
from rag.retriever import retrieve_context


def account_agent(state):
    question = state["messages"][-1].content
    query = question.lower()

    context = retrieve_context(question)

    approval_keywords = [
        "close my account",
        "account closure",
        "delete my account",
        "deactivate permanently"
    ]

    needs_approval = any(word in query for word in approval_keywords)

    if needs_approval:
        approval_status = "pending_human_approval"
    else:
        approval_status = "not_required"

    prompt = f"""
        You are an Account Support Agent for ABC Technologies.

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
        - Help with password reset, profile update, account activation, and account deactivation.
        - Do NOT approve account closure automatically.
        - If human approval is required, clearly say the request is sent to a human supervisor.

        Answer clearly and professionally.
        """

    result = llm.invoke(prompt)

    return {
        "department": "Account",
        "retrieved_context": context,
        "needs_approval": needs_approval,
        "approval_status": approval_status,
        "draft_response": result.content,
        "messages": [
            AIMessage(content=result.content)
        ]
    }