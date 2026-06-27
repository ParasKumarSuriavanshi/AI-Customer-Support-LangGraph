from typing import TypedDict , Optional , Annotated
from langgraph.graph.message import add_messages



class SupportState(TypedDict):
    messages: Annotated[list, add_messages]

    customer_name:Optional[str]
    customer_id:Optional[str]
    subscription_plan: str
    issue_summary: str

    query_category: str
    department: str

    retrieved_context: str
    needs_approval: bool
    approval_status: str

    draft_response: str
    final_response: str