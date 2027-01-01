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
- **Docker Compose:** Manage multiple services using a single configuration file.
- **Container Health Checks:** Monitor PostgreSQL readiness using Docker health checks.
- **Service Dependencies:** Ensure the API starts only after PostgreSQL becomes healthy.
- **Restart Policies:** Automatically restart containers after unexpected failures.
- **Container Logging:** Monitor application and database logs using Docker Compose.
- **Environment Variables:** Keep API keys and database credentials outside the source code.
- **Persistent Storage:** Use Docker named volumes to preserve database data.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| PostgreSQL | Database |
| Psycopg | PostgreSQL connection |
| Groq API | AI response generation |
| Docker | Containerization |
| Docker Compose | Multi-container management |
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
├── compose.yaml
├── .dockerignore
├── .gitignore
├── .env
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

### Prerequisites

- Python
- Docker Desktop
- Git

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

**Important:** Never commit your `.env` file or expose your API keys on GitHub.

### 3. Start the application using Docker Compose

Build the API image and start both services:

```bash
docker compose up -d --build
```

Docker Compose automatically:

- Builds the FastAPI Docker image.
- Creates the application network.
- Starts the PostgreSQL container.
- Checks PostgreSQL health.
- Starts the API after PostgreSQL becomes healthy.
- Connects both services through the Compose network.

### 4. Check running containers

```bash
docker compose ps
```

### 5. Access the API

- API: http://localhost:8000
- Interactive API documentation: http://localhost:8000/docs

## Docker Compose Configuration

The project uses `compose.yaml` to manage the API and PostgreSQL services.

### Health Checks

PostgreSQL uses a health check:

```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U appuser -d appdb"]
  interval: 5s
  timeout: 5s
  retries: 5
  start_period: 10s
```

This periodically checks whether PostgreSQL is ready to accept connections.

### Service Dependencies

The API depends on PostgreSQL being healthy:

```yaml
depends_on:
  db:
    condition: service_healthy
```

This prevents the API from starting before the database is ready.

### Restart Policies

Both services use:

```yaml
restart: unless-stopped
```

This allows Docker to automatically restart containers after unexpected exits, unless they have been manually stopped.

### Persistent Database Storage

PostgreSQL uses a Docker named volume:

```yaml
volumes:
  - postgres_data:/var/lib/postgresql/data
```

This keeps database data persistent even when the PostgreSQL container is removed and recreated.

The volume is configured as external so Compose reuses the existing database volume.

## Useful Docker Commands

### Container Management

```bash
docker compose up -d
docker compose up -d --build
docker compose down
docker compose ps
docker compose restart
```

### Logs and Debugging

```bash
docker compose logs api
docker compose logs db
docker compose logs -f api
docker compose logs --tail 20 api
```

### Container Access

```bash
docker compose exec api sh
docker compose exec db pg_isready
```

### Environment Variables

```bash
docker compose exec api printenv DATABASE_URL
```

### Container Restart Policy

```bash
docker inspect api --format "{{.HostConfig.RestartPolicy.Name}}"
```

### Apply Configuration Changes

```bash
docker compose up -d --build --force-recreate
```

This recreates containers using the latest configuration.

## Docker Networking

Docker Compose creates a network for the application services.

The API connects to PostgreSQL using the service name:

```text
db:5432
```

Instead of:

```text
localhost:5432
```

Docker Compose provides internal DNS resolution, allowing containers to communicate using service names.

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
- Multi-stage Docker builds
- Kubernetes orchestration

## Author

**Sadakat Sarin**

GitHub: [@SadakatSarin](https://github.com/SadakatSarin)

---

*Built as a hands-on project to learn backend development, REST APIs, PostgreSQL, AI integration, Docker, and container orchestration fundamentals.*
