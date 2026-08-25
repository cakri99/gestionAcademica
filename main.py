import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data.user_repository import UserRepository
from services.user_service import UserService
from ui.login_form import LoginForm


def main():
    repository = UserRepository(db_path="academic_system.db")
    user_service = UserService(repository)

    # Crear un usuario administrador por defecto si no existe ninguno
    if not repository.get_all():
        from models.user import UserRole
        user_service.create_user(
            username="admin",
            password="admin123",
            full_name="Administrador del Sistema",
            email="admin@uapa.edu.do",
            role=UserRole.ADMINISTRADOR
        )
        print("Usuario administrador creado: admin / admin123")

    app = LoginForm(user_service)
    app.mainloop()


if __name__ == "__main__":
    main()