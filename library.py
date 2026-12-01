import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="anisha",   # change this
    database="db_library"
)
cursor = conn.cursor()

# ---------- CREATE ----------
books = [
    ("Harry Potter", "J.K. Rowling", "Fantasy", 450, 5),
    ("1984", "George Orwell", "Dystopian", 299, 3),
    ("The Alchemist", "Paulo Coelho", "Fiction", 350, 6),
    ("Wings of Fire", "A.P.J. Abdul Kalam", "Biography", 250, 5),
    ("Atomic Habits", "James Clear", "Self-help", 550, 7),
]
cursor.executemany(
    "INSERT INTO books (title, author, genre, price, copies) VALUES (%s, %s, %s, %s, %s)",
    books
)

issues = [
    ("Harry Potter", "Anu Thomas", "9876543210", "2026-11-01", "2026-11-15", "2026-11-14"),
    ("1984", "Riya Jose", "9000000001", "2026-11-05", "2026-11-19", None),
    ("The Alchemist", "Arjun Nair", "9000000002", "2026-11-10", "2026-11-24", None),
    ("Wings of Fire", "Meera Krishnan", "9000000003", "2026-11-18", "2026-12-02", None),
    ("Atomic Habits", "Rahul Menon", "9000000005", "2026-11-22", "2026-12-06", None),
]
cursor.executemany(
    "INSERT INTO issue_records (book_id, member_name, phone, issue_date, due_date, return_date) "
    "VALUES ((SELECT book_id FROM books WHERE title = %s), %s, %s, %s, %s, %s)",
    issues
)

fines = [
    ("1984", "Riya Jose", 60, "Unpaid"),
    ("The Alchemist", "Arjun Nair", 65, "Unpaid"),
    ("Wings of Fire", "Meera Krishnan", 45, "Paid"),
]
cursor.executemany(
    "INSERT INTO fines (book_id, member_name, amount, status) "
    "VALUES ((SELECT book_id FROM books WHERE title = %s), %s, %s, %s)",
    fines
)
conn.commit()
print("Data added")

# ---------- READ ----------
cursor.execute("SELECT * FROM books")
for row in cursor.fetchall():
    print(row)

# ---------- UPDATE ----------
cursor.execute("UPDATE books SET price = 475 WHERE title = 'Atomic Habits'")
conn.commit()

# ---------- DELETE ----------
cursor.execute("DELETE FROM fines WHERE member_name = 'Meera Krishnan'")
conn.commit()

conn.close()