from schemas.student import Student
from database.connection import get_connection
from services.groq_client import client
from fastapi import FastAPI, HTTPException
from database.chat import (
    create_conversation,
    save_message,
    get_messages,
    get_conversations,
)
from schemas.chat import (
    ChatRequest,
    MessageRequest
      )

app = FastAPI()


@app.post("/ai/chat")
def ai_chat(data: ChatRequest):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": data.question}],
        )

        answer = response.choices[0].message.content

        return {"question": data.question, "answer": answer}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



@app.get("/conversations")
def list_conversations():
    return get_conversations()



@app.post("/conversations")
def new_conversation(title: str = "New Chat"):

    conversation_id = create_conversation(title)

    return {"conversation_id": conversation_id, "title": title}


@app.get("/")
def home():
    return {"message": "My first Docker backend project!"}


@app.get("/db-check")
def db_check():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version()")
            result = cur.fetchone()

    return {"database": "Connected", "version": result[0]}


@app.get("/students")
def get_students():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM students")
            students = cur.fetchall()

    return [
        {"id": student[0], "name": student[1], "email": student[2]}
        for student in students
    ]


@app.post("/students")
def create_student(student: Student):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO students (name, email)
                VALUES (%s, %s)
                RETURNING id, name, email
                """,
                (student.name, student.email),
            )

            new_student = cur.fetchone()

    return {"id": new_student[0], "name": new_student[1], "email": new_student[2]}


@app.get("/students/{student_id}")
def get_student(student_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM students WHERE id = %s", (student_id,))
            student = cur.fetchone()

    if student is None:
        return {"message": "Student not found"}

    return {"id": student[0], "name": student[1], "email": student[2]}


@app.post("/conversations/message")
def send_message(data: MessageRequest):

    # Save user's message
    save_message(data.conversation_id, "user", data.question)

    # Get previous conversation history
    history = get_messages(data.conversation_id)

    # Send history to Groq
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b", messages=history
    )

    answer = response.choices[0].message.content

    # Save AI response
    save_message(data.conversation_id, "assistant", answer)

    return {
        "conversation_id": data.conversation_id,
        "question": data.question,
        "answer": answer,
    }
