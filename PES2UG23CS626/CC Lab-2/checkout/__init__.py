from database import get_db

def get_my_events(user_id):
    db = get_db()
    db.row_factory = None

    my_events = db.execute(
        "SELECT * FROM events WHERE user_id = ?",
        (user_id,)
    ).fetchall()

    return my_events
