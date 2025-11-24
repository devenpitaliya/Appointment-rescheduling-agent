# Appointment Rescheduling Agent

An intelligent chatbot that proactively helps users reschedule appointments to earlier available slots using LangChain, Groq LLM, and Streamlit.

## Features

- 🤖 **AI-Powered Conversations** - Natural language interactions using Groq's LLM
- 📅 **Proactive Rescheduling** - Agent initiates conversation with earlier slot suggestions
- 🔧 **Tool-Based Architecture** - LangChain agents with custom tools for appointment management
- 💬 **Short-Term Memory** - Maintains conversation context within sessions
- 🎯 **Focused Assistance** - Handles only appointment-related queries, politely declines off-topic requests

## Architecture

```
┌─────────────────┐
│  Streamlit UI   │ (Frontend)
└────────┬────────┘
         │ HTTP
         ▼
┌─────────────────┐
│  FastAPI Server │ (Backend)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  LangChain      │
│  Agent Manager  │
└────────┬────────┘
         │
    ┌────┴────┬──────────┐
    ▼         ▼          ▼
  Tools    Groq LLM   SQLite DB
```

## Tech Stack

- **Frontend**: Streamlit
- **Backend**: FastAPI + Uvicorn
- **AI Framework**: LangChain
- **LLM**: Groq (openai/gpt-oss-20b)
- **Database**: SQLite
- **Memory**: In-memory chat history (ChatMessageHistory)

## Installation

### Prerequisites
- Python 3.11+
- Groq API Key ([Get one here](https://console.groq.com/))

### Setup

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd "Appointment resciduling agent"
```

2. **Create virtual environment**
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variable**
```bash
# Windows PowerShell
$env:GROQ_API_KEY="your_groq_api_key_here"

# Linux/Mac
export GROQ_API_KEY="your_groq_api_key_here"
```

## Usage

### Running the Application

You need to run **both** the backend and frontend in separate terminals.

**Terminal 1 - Backend Server:**
```bash
.\venv\Scripts\activate
python main.py
```
Server will start at `http://0.0.0.0:8000`

**Terminal 2 - Frontend UI:**
```bash
.\venv\Scripts\activate
streamlit run streamlit_app.py
```
App will open in your browser at `http://localhost:8501`

## Project Structure

```
├── ai_agent.py          # LangChain agent manager with conversation logic
├── database.py          # SQLite database operations
├── main.py              # FastAPI backend server
├── streamlit_app.py     # Streamlit frontend UI
├── tools.py             # LangChain tools for appointment management
├── requirements.txt     # Python dependencies
└── appointments.db      # SQLite database (auto-created)
```

## How It Works

### 1. **Conversation Flow**
- Agent greets user with current appointment and earlier slot suggestion
- User can ask for available slots, reschedule, or decline
- Agent uses tools to fetch/update appointment data
- Conversation ends when user declines or reschedules

### 2. **Agent Tools**
- `get_appointment_tool` - Fetches current appointment
- `get_available_slots_tool` - Finds earlier available slots
- `reschedule_appointment_tool` - Updates appointment time

### 3. **Memory Management**
- Each browser session gets a unique UUID
- Chat history stored in-memory per session
- Context maintained throughout conversation
- Memory cleared on server restart

## Configuration

### Change LLM Model
Edit `ai_agent.py` line 25:
```python
model_name="openai/gpt-oss-20b"  # Change to any Groq-supported model
```

### Modify Agent Behavior
Edit the `system_prompt` in `ai_agent.py` (lines 36-48) to change conversation rules.

## Limitations

- **No persistence** - Chat history lost on server restart
- **Single user** - Database assumes one user (user_id=1)
- **No authentication** - Open access to all endpoints
- **Memory leak** - Old sessions never cleaned from memory

## Future Enhancements

- [ ] Persistent chat history (Redis/PostgreSQL)
- [ ] Multi-user support with authentication
- [ ] Conversation end detection (auto-disable input)
- [ ] Email/SMS notifications for rescheduled appointments
- [ ] Calendar integration (Google Calendar, Outlook)

## Troubleshooting

### ImportError: cannot import name 'create_tool_calling_agent'
- Ensure LangChain version is 0.3.x (not 1.0.x)
- Reinstall dependencies: `pip install -r requirements.txt`

### 500 Internal Server Error
- Check if `GROQ_API_KEY` is set: `echo $env:GROQ_API_KEY`
- Verify API key is valid

### Database errors
- Delete `appointments.db` and restart backend to recreate

## License

MIT License - feel free to use and modify.

## Contributing

Pull requests welcome! Please ensure:
- Code follows existing style
- Test changes locally before submitting
- Update README if adding features
