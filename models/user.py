from enum import Enum
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


class UserRole(Enum):
    ADMINISTRADOR = "Administrador"
    PROFESOR = "Profesor"
    ESTUDIANTE = "Estudiante"


@dataclass
class User:
    id: Optional[int]
    username: str
    password_hash: str
    full_name: str
    email: str
    role: UserRole
    created_at: datetime
    is_active: bool = True

    def __str__(self):
        return f"{self.full_name} ({self.username}) - {self.role.value}"