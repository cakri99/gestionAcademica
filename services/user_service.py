import hashlib
from datetime import datetime
from typing import Tuple
from models.user import User, UserRole
from data.user_repository import UserRepository


class UserService:
    """
    Service Layer: contiene las reglas de negocio y validaciones.
    La interfaz (Tkinter) solo llama a este servicio.
    """

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def create_user(
        self,
        username: str,
        password: str,
        full_name: str,
        email: str,
        role: UserRole
    ) -> Tuple[bool, str]:
        """
        Crea un usuario aplicando validaciones de negocio.
        Retorna (éxito, mensaje).
        """
        # Validaciones
        username = username.strip()
        full_name = full_name.strip()
        email = email.strip() if email else ""

        if not username or len(username) < 4:
            return False, "El nombre de usuario debe tener al menos 4 caracteres."

        if not password or len(password) < 6:
            return False, "La contraseña debe tener al menos 6 caracteres."

        if not full_name:
            return False, "El nombre completo es obligatorio."

        if self.repository.exists(username):
            return False, f"El nombre de usuario '{username}' ya existe."

        # Hash de la contraseña (SHA-256 para demo; en producción usar bcrypt/argon2)
        password_hash = self._hash_password(password)

        user = User(
            id=None,
            username=username,
            password_hash=password_hash,
            full_name=full_name,
            email=email,
            role=role,
            created_at=datetime.now(),
            is_active=True
        )

        try:
            user_id = self.repository.add(user)
            return True, f"Usuario '{username}' creado exitosamente (ID: {user_id}) con rol {role.value}."
        except Exception as e:
            return False, f"Error al guardar el usuario: {str(e)}"

    def login(self, username: str, password: str):
        """
        Autenticación de usuario.
        Retorna (éxito, mensaje, user_o_None)
        """
        if not username or not password:
            return False, "Debe ingresar usuario y contraseña.", None

        user = self.repository.authenticate(username, password)
        if user:
            return True, f"Bienvenido/a {user.full_name}", user
        return False, "Usuario o contraseña incorrectos.", None

    def get_all_users(self):
        return self.repository.get_all()

    def get_users_by_role(self, role: UserRole):
        return self.repository.get_by_role(role)

    def _hash_password(self, password: str) -> str:
        """Hash simple con SHA-256 (demo). En producción usar bcrypt o argon2."""
        return hashlib.sha256(password.encode("utf-8")).hexdigest()