import sqlite3
from datetime import datetime
from typing import List, Optional
from models.user import User, UserRole
import hashlib
import os


class UserRepository:
    """
    Capa de acceso a datos (Repository Pattern).
    Encapsula todas las operaciones con SQLite.
    """

    def __init__(self, db_path: str = "academic_system.db"):
        self.db_path = db_path
        self._initialize_database()

    def _get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _initialize_database(self):
        """Crea la tabla de usuarios si no existe."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    full_name TEXT NOT NULL,
                    email TEXT,
                    role TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    is_active INTEGER NOT NULL DEFAULT 1
                )
            """)
            conn.commit()

    def add(self, user: User) -> int:
        """Inserta un nuevo usuario y devuelve su ID."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO users (username, password_hash, full_name, email, role, created_at, is_active)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                user.username,
                user.password_hash,
                user.full_name,
                user.email,
                user.role.value,
                user.created_at.isoformat(),
                1 if user.is_active else 0
            ))
            conn.commit()
            return cursor.lastrowid

    def get_by_username(self, username: str) -> Optional[User]:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE username = ? COLLATE NOCASE", (username,))
            row = cursor.fetchone()
            if row:
                return self._row_to_user(row)
            return None

    def exists(self, username: str) -> bool:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT 1 FROM users WHERE username = ? COLLATE NOCASE", (username,))
            return cursor.fetchone() is not None

    def get_all(self) -> List[User]:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users ORDER BY created_at DESC")
            rows = cursor.fetchall()
            return [self._row_to_user(row) for row in rows]

    def get_by_role(self, role: UserRole) -> List[User]:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE role = ? ORDER BY full_name", (role.value,))
            rows = cursor.fetchall()
            return [self._row_to_user(row) for row in rows]

    def _row_to_user(self, row: sqlite3.Row) -> User:
        return User(
            id=row["id"],
            username=row["username"],
            password_hash=row["password_hash"],
            full_name=row["full_name"],
            email=row["email"] or "",
            role=UserRole(row["role"]),
            created_at=datetime.fromisoformat(row["created_at"]),
            is_active=bool(row["is_active"])
        )
    
    def authenticate(self, username: str, password: str):
        """Valida usuario y contraseña. Retorna el User si es correcto, None si no."""
        user = self.get_by_username(username)
        if not user or not user.is_active:
            return None

        import hashlib
        password_hash = hashlib.sha256(password.encode("utf-8")).hexdigest()
        if user.password_hash == password_hash:
            return user
        return None