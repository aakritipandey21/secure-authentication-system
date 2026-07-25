import sqlite3
import bcrypt

# --------- LOGIN USER --------
def login_user(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT password FROM users WHERE username=?", (username,))
    user = cursor.fetchone()

    conn.close()

    if user:
        stored_password = user[0]

        if bcrypt.checkpw(password.encode(), stored_password):
            return True

    return False

#-------- REGISTER USER --------

def register_user(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    try:
        cursor.execute(
            "INSERT INTO users(username, password) VALUES (?, ?)",
            (username, hashed_password)
        )
        conn.commit()
        conn.close()
        return True

    except sqlite3.IntegrityError:
        conn.close()
        return False

#-------- UPDATE USERNAME ---------    

def update_username(old_username, new_username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "UPDATE users SET username=? WHERE username=?",
            (new_username, old_username)
        )
        conn.commit()
        conn.close()
        return True

    except sqlite3.IntegrityError:
        conn.close()
        return False

#---------- UPDATE PASSWORD ----------    

def update_password(username, new_password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        new_password.encode(),
        bcrypt.gensalt()
    )

    cursor.execute(
        "UPDATE users SET password=? WHERE username=?",
        (hashed_password, username)
    )

    conn.commit()
    conn.close()

    return True    