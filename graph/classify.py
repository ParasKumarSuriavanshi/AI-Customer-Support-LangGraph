from model.llm import llm
from graph.state import SupportState


def classify_query(state: SupportState):
    query = state["messages"][-1].content.lower()

    # Human approval required keywords
    approval_keywords = [
        "refund",
        "cancel subscription",
        "subscription cancellation",
        "cancel my plan",
        "account closure",
        "close my account",
        "compensation",
        "escalate to management",
        "management"
    ]

    # Check if human approval is required
    if any(word in query for word in approval_keywords):
        state["needs_approval"] = True
        state["approval_status"] = "pending"
    else:
        state["needs_approval"] = False
        state["approval_status"] = "not_required"

    # Memory recall
    if any(word in query for word in [
        "previous issue",
        "last issue",
        "what was my previous",
        "what was my last",
        "remember",
        "history"
    ]):
        state["query_category"] = "memory"
        print(f"\n[ROUTED TO] MEMORY")
        return state

    # Sales queries
    elif any(word in query for word in [
        "pricing",
        "price",
        "plans",
        "subscription plan",
        "product information",
        "features",
        "demo",
        "trial",
        "sales"
    ]):
        state["query_category"] = "sales"

    # Technical support queries
    elif any(word in query for word in [
        "error",
        "crash",
        "crashes",
        "bug",
        "login problem",
        "installation",
        "install",
        "configuration",
        "not working",
        "upload file",
        "application"
    ]):
        state["query_category"] = "technical"

    # Billing queries
    elif any(word in query for word in [
        "billing",
        "bill",
        "invoice",
        "payment",
        "refund",
        "paid",
        "charge",
        "charged",
        "transaction"
    ]):
        state["query_category"] = "billing"

    # Account queries
    elif any(word in query for word in [
        "password",
        "reset password",
        "profile",
        "account",
        "activate",
        "deactivate",
        "activation",
        "deactivation"
    ]):
        state["query_category"] = "account"

    # Default route
    else:
        state["query_category"] = "technical"

    print(f"\n[ROUTED TO] {state['query_category'].upper()}")

    if state["needs_approval"]:
        print("[HUMAN APPROVAL REQUIRED] YES")
    else:
        print("[HUMAN APPROVAL REQUIRED] NO")

    return state