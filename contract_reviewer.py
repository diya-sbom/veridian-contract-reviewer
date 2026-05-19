import sys

sys.path.append("/Users/diyaarun/mira")

from langchain_memory import VeridianMemory
from langchain_adapter import LangChainAdapter
from real_diya import RealDiya


class MIRAStub:
    def verify_state(self, payload):
        return payload.get("valid", False)

    def verify_intent(self, payload):
        return True

    def verify_post_state(self, payload):
        return True


class AFSStub:
    def commit(self, execution_result, receipt):
        print("AFS commit")


adapter = LangChainAdapter(
    mira=MIRAStub(),
    diya=RealDiya(),
    executor=None,
    afs=AFSStub(),
)

memory = VeridianMemory(adapter)

contract_text = """
The vendor must notify the customer of any security incident
within 24 hours and maintain cyber insurance coverage.
"""

try:
    memory.save_context(
        {"input": contract_text},
        {"output": "Security clause extracted"}
    )
    print("CONTRACT REVIEWER: ALLOWED")
except Exception as e:
    print("CONTRACT REVIEWER: BLOCKED")
    print(e)
