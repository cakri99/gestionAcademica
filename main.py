import sys
import os

# Asegurar que el directorio del proyecto esté en el path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data.user_repository import UserRepository
from services.user_service import UserService
from ui.create_user_form import CreateUserForm


def main():
    # Inyección de dependencias (manual, simple y clara)
    repository = UserRepository(db_path="academic_system.db")
    user_service = UserService(repository)

    # Lanzar la interfaz
    app = CreateUserForm(user_service)
    app.mainloop()


if __name__ == "__main__":
    main()