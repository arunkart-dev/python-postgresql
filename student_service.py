from db import get_connection


def add_student(name, age, course):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students(name, age, course) VALUES (%s,%s,%s)",
        (name, age, course)
    )

    conn.commit()
    conn.close()

    print("Student added")


def view_students():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")

    rows = cur.fetchall()

    for r in rows:
        print(r)

    conn.close()


def update_student(sid, age):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE students SET age=%s WHERE id=%s",
        (age, sid)
    )

    conn.commit()
    conn.close()

    print("Student updated")


def delete_student(sid):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM students WHERE id=%s",
        (sid,)
    )

    conn.commit()
    conn.close()

    print("Student deleted")