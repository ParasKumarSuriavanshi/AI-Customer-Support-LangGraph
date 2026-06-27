from model.llm import llm
from graph.state import SupportState
import json
import re


def extractor_profile(state: SupportState) -> SupportState:
    """
    Detects customer details from the latest message.
    Extracts:
    - customer_name
    - customer_id
    - subscription_plan
    - issue_summary
    """

    last_msg = state["messages"][-1].content.lower()


    # Rule-based extraction

    # Extract customer name
    if "my name is" in last_msg:
        try:
            name_part = last_msg.split("my name is")[1].strip()
            name = name_part.split(".")[0].split(",")[0]
            state["customer_name"] = name.title()
        except:
            pass

    # Extract customer ID
    # customer_id_patterns = [
    #     r"customer id is ([a-zA-Z0-9_-]+)",
    #     r"customer id: ([a-zA-Z0-9_-]+)",
    #     r"my id is ([a-zA-Z0-9_-]+)",
    #     r"id: ([a-zA-Z0-9_-]+)"
    # ]

    # for pattern in customer_id_patterns:
    #     match = re.search(pattern, last_msg)
    #     if match:
    #         state["customer_id"] = match.group(1).upper()
    #         break

    # Extract subscription plan
    if "basic" in last_msg:
        state["subscription_plan"] = "Basic"
    elif "pro" in last_msg:
        state["subscription_plan"] = "Pro"
    elif "enterprise" in last_msg:
        state["subscription_plan"] = "Enterprise"
    elif "annual" in last_msg:
        state["subscription_plan"] = "Annual"
    elif "monthly" in last_msg:
        state["subscription_plan"] = "Monthly"

    # LLM-based extraction 

    prompt = f"""
    Extract customer support information from the message.

    Message:
    {last_msg}

    Rules:
    - If information is missing, return null.
    - Never return "unknown".
    - Return only valid JSON.
    - issue_summary should be a short summary of the customer's problem.

    Format:
    {{
        "customer_name": null,
        "customer_id": null,
        "subscription_plan": null,
        "issue_summary": null
    }}
    """

    result = llm.invoke(prompt)

    try:
        raw = result.content.strip()

        start = raw.find("{")
        end = raw.rfind("}") + 1

        data = json.loads(raw[start:end])

        if data.get("customer_name") and data["customer_name"] != "unknown":
            state["customer_name"] = data["customer_name"]

        if data.get("customer_id") and data["customer_id"] != "unknown":
            state["customer_id"] = data["customer_id"]

        if data.get("subscription_plan") and data["subscription_plan"] != "unknown":
            state["subscription_plan"] = data["subscription_plan"]

        if data.get("issue_summary") and data["issue_summary"] != "unknown":
            state["issue_summary"] = data["issue_summary"]

    except:
        pass

    return state