from langchain_core.messages import HumanMessage
from model.llm import llm
from graph.workflow import build_graph

support_graph = build_graph()

config = {
    "configurable": {
        "thread_id": "customer_001"
    }
}


print("\nAI-Powered Customer Support Automation System")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("Customer: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    result = support_graph.invoke(
        {
            "messages": [HumanMessage(content=user_input)]
        },
        config=config
    )

    print("\n--- SYSTEM OUTPUT ---")
    print("Category:", result.get("query_category"))
    print("Department:", result.get("department"))
    print("Human Approval Required:", result.get("needs_approval"))
    print("Approval Status:", result.get("approval_status"))

    print("\nAI Response:")
    print(result.get("final_response"))
    print("----------------------\n")