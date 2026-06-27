from model.llm import llm
from langchain_core.messages import AIMessage


def supervisor_agent(state):
    """
    Supervisor Agent:
    Reviews and improves the draft response before final output.
    """

    draft_response = state.get("draft_response", "")

    # fallback if draft_response is empty
    if not draft_response and state.get("messages"):
        draft_response = state["messages"][-1].content

    prompt = f"""
        You are a Supervisor Agent for ABC Technologies customer support.

        Your job is to review the support agent's response before it is sent to the customer.

        Department:
        {state.get("department", "Not specified")}

        Customer Issue Summary:
        {state.get("issue_summary", "Not provided")}

        Retrieved Context:
        {state.get("retrieved_context", "No context provided")}

        Human Approval Required:
        {state.get("needs_approval", False)}

        Approval Status:
        {state.get("approval_status", "not_required")}

        Draft Response:
        {draft_response}

        Rules:
        - Make the response polite, clear, and professional.
        - Do not add information that is not supported by the retrieved context.
        - If human approval is required, do not approve the request yourself.
        - If approval is pending, clearly say that the request is under human supervisor review.
        - Keep the final response concise and helpful.

        Final Customer Response:
        """

    result = llm.invoke(prompt)

    return {
        "final_response": result.content,
        "messages": [
            AIMessage(content=result.content)
        ]
    }