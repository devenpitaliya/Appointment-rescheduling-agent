import streamlit as st
import requests
import uuid

# --- Configuration ---
st.set_page_config(page_title="Appointment Assistant", page_icon="📅")

API_URL = "http://localhost:8000/chat"

# --- Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "conversation_active" not in st.session_state:
    st.session_state.conversation_active = True

if "greeting_sent" not in st.session_state:
    st.session_state.greeting_sent = False

# --- Helper Functions ---
def send_message(message):
    try:
        payload = {"session_id": st.session_state.session_id, "message": message}
        response = requests.post(API_URL, json=payload)
        response.raise_for_status()
        return response.json()["response"]
    except requests.exceptions.RequestException as e:
        return f"Error connecting to server: {e}"

# --- UI Layout ---
st.title("Appointment Assistant")

# Initial Greeting
if not st.session_state.greeting_sent:
    with st.spinner("Connecting to assistant..."):
        # Trigger the greeting
        greeting = send_message("START_CONVERSATION_TRIGGER")
        st.session_state.messages.append({"role": "assistant", "content": greeting})
        st.session_state.greeting_sent = True

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if st.session_state.conversation_active:
    if prompt := st.chat_input("Type your reply here..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get Assistant Response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response_text = send_message(prompt)
                st.markdown(response_text)
                st.session_state.messages.append({"role": "assistant", "content": response_text})
                
                # Check for conversation end (simple heuristic for now, or we could add a flag in API response)
                # If the agent says "Goodbye" or similar, we could disable input, but let's keep it open for now
                # as the user might want to ask something else (even if agent refuses).
else:
    st.info("Conversation ended. Refresh to restart.")
