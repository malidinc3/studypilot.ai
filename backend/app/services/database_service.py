import sqlite3


def get_connection(database_path: str = "data/database/studypilot.db"):
    connection = sqlite3.connect(database_path)
    return connection


def create_tables(database_path: str = "data/database/studypilot.db") -> None:
    connection = get_connection(database_path)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            page_number INTEGER NOT NULL,
            text TEXT NOT NULL,
            FOREIGN KEY (document_id) REFERENCES documents(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            page_number INTEGER NOT NULL,
            chunk_id INTEGER NOT NULL,
            start_char INTEGER NOT NULL,
            end_char INTEGER NOT NULL,
            text TEXT NOT NULL,
            FOREIGN KEY (document_id) REFERENCES documents(id)
        )
    """)
    
    connection.commit()
    connection.close()

def insert_document(filename: str, database_path: str = "data/database/studypilot.db") -> int:
    connection = get_connection(database_path)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO documents (filename)
        VALUES (?)
    """, (filename,))

    document_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return document_id

def insert_pages(document_id: int, pages: list[dict], database_path: str = "data/database/studypilot.db") -> None:
    connection = get_connection(database_path)
    cursor = connection.cursor()

    for page in pages:
        cursor.execute("""
            INSERT INTO pages (document_id, page_number, text)
            VALUES (?, ?, ?)
        """, (
            document_id,
            page["page_number"],
            page["text"]
        ))

    connection.commit()
    connection.close()

def insert_chunks(document_id: int, chunks: list[dict], database_path: str = "data/database/studypilot.db") -> None:
    connection = get_connection(database_path)
    cursor = connection.cursor()

    for chunk in chunks:
        cursor.execute("""
            INSERT INTO chunks (document_id, page_number, chunk_id, start_char, end_char, text)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            document_id,
            chunk["page_number"],
            chunk["chunk_id"],
            chunk["start_char"],
            chunk["end_char"],
            chunk["text"]
        ))

    connection.commit()
    connection.close()

def clear_database(database_path: str = "data/database/studypilot.db") -> None:
    connection = get_connection(database_path)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM chunks")
    cursor.execute("DELETE FROM pages")
    cursor.execute("DELETE FROM documents")

    connection.commit()
    connection.close()

def get_documents(database_path: str = "data/database/studypilot.db") -> list[dict]:
    connection = get_connection(database_path)
    cursor = connection.cursor()

    cursor.execute("""SELECT id, filename FROM documents""")
    rows = cursor.fetchall()
    connection.close()
    documents = []
    for row in rows:
        documents.append({
            "id": row[0],
            "filename": row[1],
        })

    
    return documents

def get_pages_by_document_id(document_id: int, database_path: str = "data/database/studypilot.db") -> list[dict]:
    connection = get_connection(database_path)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT page_number, text FROM pages
        WHERE document_id = ?
        ORDER BY page_number ASC
    """, (document_id,))
    rows = cursor.fetchall()
    connection.close()
    pages = []
    for row in rows:
        pages.append({
            "page_number": row[0],
            "text": row[1],
        })

    
    return pages

def get_chunks_by_document_id(document_id: int, database_path: str = "data/database/studypilot.db") -> list[dict]:
    connection = get_connection(database_path)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT page_number, chunk_id, start_char, end_char, text FROM chunks
        WHERE document_id = ?
        ORDER BY page_number ASC, chunk_id ASC
    """, (document_id,))
    rows = cursor.fetchall()
    connection.close()
    chunks = []
    for row in rows:
        chunks.append({
            "page_number": row[0],
            "chunk_id": row[1],
            "start_char": row[2],
            "end_char": row[3],
            "text": row[4],
        })

    
    return chunks