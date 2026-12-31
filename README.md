# AI Chat Application Backend

A backend for an AI-powered chat application built with **FastAPI, PostgreSQL, Groq API, and Docker**.

The application allows users to create conversations, send messages to an AI assistant, and store chat history in a PostgreSQL database. Previous messages are retrieved and sent to the AI model, allowing it to maintain conversational context.

## Features

- **AI Chat:** Generate AI responses using the Groq API.
- **Conversation Management:** Create and retrieve conversations.
- **Chat History:** Store user and assistant messages in PostgreSQL.
- **Context Awareness:** Send previous messages to the AI to maintain conversation context.
- **REST API:** Built with FastAPI.
- **Database Integration:** PostgreSQL with Psycopg.
- **Dockerized Backend:** Run the API and database in separate containers.
- **Environment Variables:** Keep API keys and database credentials outside the source code.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| PostgreSQL | Database |
| Psycopg | PostgreSQL connection |
| Groq API | AI response generation |
| Docker | Containerization |
| Pydantic | Data validation |

## Project Structure

```text
docker-fastapi-demo/
│
├── database/
│   ├── connection.py
│   └── chat.py
│
├── schemas/
│   ├── student.py
│   └── chat.py
│
├── services/
│   └── groq_client.py
│
├── main.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── update-api.ps1
└── README.md
```

## API Endpoints

### AI Conversations

| Method | Endpoint | Description |
|---|---|---|
| POST | `/conversations` | Create a new conversation |
| POST | `/conversations/message` | Send a message and receive an AI response |
| GET | `/conversations` | Retrieve all conversations |

### Other Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/db-check` | Check database connection |
| GET | `/students` | Retrieve students |
| GET | `/students/{student_id}` | Retrieve a student |
| POST | `/students` | Create a student |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SadakatSarin/ai-chat-application.git
cd ai-chat-application
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://appuser:your_password@db:5432/appdb
GROQ_API_KEY=your_groq_api_key
```

Replace the example credentials with your own values.

### 3. Build the Docker image

```bash
docker build -t my-fastapi-app .
```

### 4. Run the application

Make sure PostgreSQL is running in a Docker container on the same Docker network as the API.

Example:

```bash
docker run -d \
  --name api \
  --network mynetwork \
  --env-file .env \
  -p 8000:8000 \
  my-fastapi-app
```

### 5. Access the API

Once the application is running:

- API: http://localhost:8000
- Interactive API documentation: http://localhost:8000/docs

## How Chat Memory Works

1. A user creates a conversation.
2. The application stores the conversation in PostgreSQL.
3. The user sends a message.
4. The backend saves the message.
5. Previous messages from that conversation are retrieved.
6. The conversation history is sent to the Groq AI model.
7. The AI generates a response.
8. The assistant's response is saved in PostgreSQL.

This allows the AI to use previous messages as context when answering new questions.

## Database Design

The application uses two main tables:

**Conversations**

Stores conversation information.

- `id`
- `title`
- `created_at`

**Messages**

Stores individual messages belonging to conversations.

- `id`
- `conversation_id`
- `role`
- `content`
- `created_at`

Each conversation can contain multiple messages.

## Future Improvements

- User authentication and authorization
- Multiple users and private conversations
- Delete and rename conversations
- Streaming AI responses
- Frontend chat interface
- Conversation search
- Production deployment

## Author

**Sadakat Sarin**

GitHub: [@SadakatSarin](https://github.com/SadakatSarin)

---

*Built as a hands-on project to learn backend development, REST APIs, PostgreSQL, AI integration, and Docker.*
