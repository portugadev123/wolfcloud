from database import get_connection


def list_bots(user_id=None):
    with get_connection() as connection:
        if user_id is None:
            return connection.execute(
                "SELECT bots.*, users.name AS owner_name FROM bots "
                "JOIN users ON users.id = bots.user_id "
                "ORDER BY bots.created_at DESC"
            ).fetchall()
        return connection.execute(
            "SELECT * FROM bots WHERE user_id = ? ORDER BY created_at DESC",
            (user_id,),
        ).fetchall()


def create_bot(user_id, name):
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO bots (user_id, name, status) VALUES (?, ?, 'stopped')",
            (user_id, name.strip()),
        )
        connection.commit()
        return cursor.lastrowid


def set_bot_status(bot_id, user_id, status):
    if status not in {"running", "stopped"}:
        return False
    with get_connection() as connection:
        cursor = connection.execute(
            "UPDATE bots SET status = ? WHERE id = ? AND user_id = ?",
            (status, bot_id, user_id),
        )
        connection.commit()
        return cursor.rowcount > 0


def delete_bot(bot_id, user_id):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM bots WHERE id = ? AND user_id = ?", (bot_id, user_id)
        )
        connection.commit()
        return cursor.rowcount > 0
