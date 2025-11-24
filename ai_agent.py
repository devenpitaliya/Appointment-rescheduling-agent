import os
from langchain_groq import ChatGroq
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from tools import get_appointment_tool, get_available_slots_tool, reschedule_appointment_tool

# Global store for chat histories (in-memory for simplicity)
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

class AgentManager:
    def __init__(self):
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.llm = ChatGroq(
            temperature=0,
            model_name="openai/gpt-oss-20b",
            api_key=api_key
        )
        
        self.tools = [get_appointment_tool, get_available_slots_tool, reschedule_appointment_tool]
        
        # Define the prompt
        # We need to inject the specific greeting logic into the system prompt or handle it via the agent's first action.
        # To keep it robust, we'll put the instructions in the system prompt.
        
        system_prompt = """You are a helpful and polite appointment booking assistant.
Your goal is to help the user reschedule their existing appointment to an earlier slot if they are interested.

Rules:
1.  You MUST start the conversation by proactively informing the user about their current booking and the available earlier slot (2 hours before).
    - Use the 'get_appointment_tool' to find the current booking.
    - Use the 'get_available_slots_tool' to find the earlier slot.
    - Construct your greeting based on this data.
2.  If the user asks to see available slots, use the 'get_available_slots_tool' to find them and list them clearly.
3.  If the user agrees to reschedule, use the 'reschedule_appointment_tool'.
4.  If the user says "no", "not interested", or "don't want to reschedule", politely acknowledge and END the conversation.
5.  If the user asks about anything unrelated to appointments (e.g., weather, general knowledge), politely refuse and say you can only help with appointment scheduling.
6.  Keep responses concise, natural, and polite.
7.  Once the appointment is rescheduled or the user declines, say a polite goodbye and indicate the conversation is closed.
"""
        
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("placeholder", "{chat_history}"),
                ("human", "{input}"),
                ("placeholder", "{agent_scratchpad}"),
            ]
        )
        
        agent = create_tool_calling_agent(self.llm, self.tools, prompt)
        
        agent_executor = AgentExecutor(agent=agent, tools=self.tools, verbose=True)
        
        self.agent_with_chat_history = RunnableWithMessageHistory(
            agent_executor,
            get_session_history,
            input_messages_key="input",
            history_messages_key="chat_history",
        )

    def process_message(self, session_id: str, user_input: str):
        """
        Processes a message from the user.
        """
        try:
            response = self.agent_with_chat_history.invoke(
                {"input": user_input},
                config={"configurable": {"session_id": session_id}}
            )
            return response["output"]
        except Exception as e:
            return f"Error: {str(e)}"

# Singleton instance
_agent_manager = None

def get_agent_manager():
    global _agent_manager
    if _agent_manager is None:
        _agent_manager = AgentManager()
    return _agent_manager
