from database.connection import get_connection


def create_conversation(title):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO conversations (title)
                VALUES (%s)
                RETURNING id;
                """,
                (title,)
            )

            conversation_id = cur.fetchone()[0]

    return conversation_id


def save_message(conversation_id, role, content):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO messages (conversation_id, role, content)
                VALUES (%s, %s, %s);
                """,
                (conversation_id, role, content)
            )


def get_messages(conversation_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT role, content
                FROM messages
                WHERE conversation_id = %s
                ORDER BY created_at ASC, id ASC;
                """,
                (conversation_id,)
            )

            rows = cur.fetchall()

    return [
        {"role": role, "content": content}
        for role, content in rows
    ]            


def get_conversations():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, title, created_at
                FROM conversations
                ORDER BY created_at DESC;
                """
            )

            rows = cur.fetchall()

    return [
        {
            "id": row[0],
            "title": row[1],
            "created_at": row[2]
        }
        for row in rows
    ]