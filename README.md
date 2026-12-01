# LangGraph Chatbot

A conversational AI chatbot built with **LangGraph**, **Streamlit**, and **Groq**. It streams responses token by token and keeps separate conversations per thread, with conversation history persisted in a local SQLite database.

## Features

- LangGraph `StateGraph` with a `chat_node` powered by Groq (`openai/gpt-oss-20b`)
- Streaming assistant responses in the Streamlit chat UI
- Threaded conversations identified by UUID `thread_id`
- Sidebar with "New Chat" and a list of previous conversations
- Persistence with LangGraph's `SqliteSaver` checkpointer (`chatbot.db`)
- In-memory variant (`InMemorySaver`) for a lightweight, non-persistent setup

## Project Structure

```
.
├── langgraph_backend.py              # Graph + chat node with in-memory checkpointer
├── langgraph_backend_database.py    # Graph + chat node with SQLite checkpointer
│                                     #   also exposes retrieve_thread()
├── streamlit_frontend_threading.py  # Streamlit UI using the in-memory backend
├── streamlit_frontend_database.py   # Streamlit UI using the SQLite backend
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10+
- A Groq API key from https://console.groq.com

## Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/srichaithanyareddy/Langgraph_Chatbot.git
   cd Langgraph_Chatbot
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv env
   # Windows
   env\Scripts\activate
   # macOS / Linux
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Create a `.env` file in the project root:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Running

Persistence version (recommended):

```bash
streamlit run streamlit_frontend_database.py
```

Non-persistent, in-memory version:

```bash
streamlit run streamlit_frontend_threading.py
```

The app opens in your browser at `http://localhost:8501`.

## How It Works

1. Each chat is assigned a unique `thread_id` stored in `st.session_state`.
2. User messages are passed as `HumanMessage` objects into the compiled LangGraph.
3. `chat_node` calls the Groq-backed LLM and appends the response using `add_messages`.
4. With `SqliteSaver`, state is saved under the `thread_id`, so past conversations reappear in the sidebar and can be resumed.
5. `retrieve_thread()` collects all stored `thread_id`s so the sidebar can list existing chats.

## Notes

- `chatbot.db` (conversation history) and `.env` (secrets) are excluded via `.gitignore`.
- The model in use is `openai/gpt-oss-20b` via `langchain_groq`; change it in the backend files if desired.
