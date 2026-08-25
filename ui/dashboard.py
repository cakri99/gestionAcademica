import tkinter as tk
from tkinter import ttk, messagebox
from models.user import User, UserRole
from services.user_service import UserService


class Dashboard(tk.Tk):
    """
    Pantalla de inicio principal.
    Cambia las opciones según el rol del usuario (control de permisos).
    """

    def __init__(self, user_service: UserService, current_user: User):
        super().__init__()
        self.user_service = user_service
        self.current_user = current_user

        self.title(f"Gestión Académica - {current_user.role.value}")
        self.geometry("900x600")
        self.configure(bg="#f0f4f8")

        # Centrar
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - 450
        y = (self.winfo_screenheight() // 2) - 300
        self.geometry(f"+{x}+{y}")

        self._build_ui()

    def _build_ui(self):
        # ===== HEADER =====
        header = tk.Frame(self, bg="#1e3a5f", height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Sistema de Gestión Académica",
            font=("Segoe UI", 16, "bold"),
            bg="#1e3a5f",
            fg="white"
        ).pack(side=tk.LEFT, padx=25, pady=18)

        # Info del usuario logueado
        user_info = tk.Frame(header, bg="#1e3a5f")
        user_info.pack(side=tk.RIGHT, padx=20)

        tk.Label(
            user_info,
            text=f"{self.current_user.full_name}",
            font=("Segoe UI", 10, "bold"),
            bg="#1e3a5f",
            fg="white"
        ).pack(anchor="e")

        tk.Label(
            user_info,
            text=f"Rol: {self.current_user.role.value}",
            font=("Segoe UI", 9),
            bg="#1e3a5f",
            fg="#a0c4e8"
        ).pack(anchor="e")

        # ===== CONTENIDO PRINCIPAL =====
        content = tk.Frame(self, bg="#f0f4f8")
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=25)

        tk.Label(
            content,
            text=f"Bienvenido/a, {self.current_user.full_name}",
            font=("Segoe UI", 18, "bold"),
            bg="#f0f4f8",
            fg="#1e3a5f"
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            content,
            text="Seleccione una opción según su rol:",
            font=("Segoe UI", 10),
            bg="#f0f4f8",
            fg="#666"
        ).pack(anchor="w", pady=(0, 20))

        # ===== TARJETAS DE OPCIONES SEGÚN ROL =====
        cards_frame = tk.Frame(content, bg="#f0f4f8")
        cards_frame.pack(fill=tk.BOTH, expand=True)

        # Opciones según rol
        if self.current_user.role == UserRole.ADMINISTRADOR:
            self._add_card(cards_frame, "👥", "Gestionar Usuarios",
                           "Crear, consultar y administrar usuarios del sistema",
                           self._open_user_management, 0, 0)
            self._add_card(cards_frame, "📊", "Reportes Generales",
                           "Ver estadísticas y reportes del sistema académico",
                           self._coming_soon, 0, 1)
            self._add_card(cards_frame, "⚙️", "Configuración",
                           "Parámetros generales del sistema",
                           self._coming_soon, 1, 0)

        elif self.current_user.role == UserRole.PROFESOR:
            self._add_card(cards_frame, "📝", "Registrar Notas",
                           "Ingresar y modificar calificaciones de estudiantes",
                           self._coming_soon, 0, 0)
            self._add_card(cards_frame, "📚", "Mis Asignaturas",
                           "Consultar las asignaturas asignadas",
                           self._coming_soon, 0, 1)
            self._add_card(cards_frame, "👨‍🎓", "Lista de Estudiantes",
                           "Ver estudiantes por sección",
                           self._coming_soon, 1, 0)

        else:  # ESTUDIANTE
            self._add_card(cards_frame, "📋", "Mis Notas",
                           "Consultar calificaciones del periodo",
                           self._coming_soon, 0, 0)
            self._add_card(cards_frame, "📈", "Progreso Académico",
                           "Ver índice y avance de la carrera",
                           self._coming_soon, 0, 1)
            self._add_card(cards_frame, "💳", "Pagos",
                           "Realizar y consultar pagos del periodo",
                           self._coming_soon, 1, 0)

        # Botón cerrar sesión
        tk.Button(
            content,
            text="Cerrar Sesión",
            font=("Segoe UI", 10),
            bg="#e53e3e",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self._logout
        ).pack(side=tk.BOTTOM, pady=15)

    def _add_card(self, parent, icon, title, description, command, row, col):
        card = tk.Frame(parent, bg="white", relief="flat", bd=0,
                        highlightbackground="#ddd", highlightthickness=1)
        card.grid(row=row, column=col, padx=12, pady=12, sticky="nsew")
        parent.grid_columnconfigure(col, weight=1)

        inner = tk.Frame(card, bg="white", padx=20, pady=18)
        inner.pack(fill=tk.BOTH, expand=True)

        tk.Label(inner, text=icon, font=("Segoe UI", 28), bg="white").pack(anchor="w")
        tk.Label(inner, text=title, font=("Segoe UI", 12, "bold"),
                 bg="white", fg="#1e3a5f").pack(anchor="w", pady=(8, 4))
        tk.Label(inner, text=description, font=("Segoe UI", 9),
                 bg="white", fg="#666", wraplength=200, justify="left").pack(anchor="w")

        btn = tk.Button(
            inner, text="Abrir →", font=("Segoe UI", 9, "bold"),
            bg="#1e3a5f", fg="white", relief="flat", cursor="hand2",
            command=command
        )
        btn.pack(anchor="e", pady=(12, 0))

    def _open_user_management(self):
        from ui.create_user_form import CreateUserForm
        # Abrimos el formulario de creación como ventana secundaria
        win = CreateUserForm(self.user_service)
        win.transient(self)

    def _coming_soon(self):
        messagebox.showinfo("En desarrollo", "Esta funcionalidad estará disponible en la siguiente iteración.")

    def _logout(self):
        if messagebox.askyesno("Cerrar sesión", "¿Desea cerrar la sesión?"):
            self.destroy()
            from ui.login_form import LoginForm
            LoginForm(self.user_service).mainloop()