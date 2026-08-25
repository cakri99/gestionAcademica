import tkinter as tk
from tkinter import ttk, messagebox
from services.user_service import UserService


class LoginForm(tk.Tk):
    """
    Pantalla de autenticación (usuario y contraseña).
    Cumple: Validación de usuario + control de permisos por roles.
    """

    def __init__(self, user_service: UserService):
        super().__init__()
        self.user_service = user_service

        self.title("Sistema de Gestión Académica - Iniciar Sesión")
        self.geometry("420x380")
        self.resizable(False, False)
        self.configure(bg="#1e3a5f")

        # Centrar
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - 210
        y = (self.winfo_screenheight() // 2) - 190
        self.geometry(f"+{x}+{y}")

        self._build_ui()

    def _build_ui(self):
        # Card central
        card = tk.Frame(self, bg="white", padx=40, pady=30)
        card.place(relx=0.5, rely=0.5, anchor="center")

        # Logo / Título
        tk.Label(
            card,
            text="🎓",
            font=("Segoe UI", 32),
            bg="white"
        ).pack()

        tk.Label(
            card,
            text="Gestión Académica",
            font=("Segoe UI", 16, "bold"),
            bg="white",
            fg="#1e3a5f"
        ).pack(pady=(5, 20))

        # Usuario
        tk.Label(card, text="Usuario", font=("Segoe UI", 9), bg="white", fg="#555").pack(anchor="w")
        self.txt_username = ttk.Entry(card, font=("Segoe UI", 11), width=28)
        self.txt_username.pack(pady=(2, 12), ipady=4)

        # Contraseña
        tk.Label(card, text="Contraseña", font=("Segoe UI", 9), bg="white", fg="#555").pack(anchor="w")
        self.txt_password = ttk.Entry(card, font=("Segoe UI", 11), width=28, show="•")
        self.txt_password.pack(pady=(2, 20), ipady=4)

        # Botón
        btn = tk.Button(
            card,
            text="Iniciar Sesión",
            font=("Segoe UI", 11, "bold"),
            bg="#1e3a5f",
            fg="white",
            activebackground="#2c5282",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self._on_login,
            width=22,
            height=1
        )
        btn.pack(pady=(5, 10))

        # Enter para login
        self.bind("<Return>", lambda e: self._on_login())
        self.txt_username.focus()

        tk.Label(
            card,
            text="Roles: Administrador | Profesor | Estudiante",
            font=("Segoe UI", 8),
            bg="white",
            fg="#888"
        ).pack()

    def _on_login(self):
        username = self.txt_username.get().strip()
        password = self.txt_password.get()

        success, message, user = self.user_service.login(username, password)

        if success:
            messagebox.showinfo("Acceso concedido", message)
            self.destroy()  # Cerrar login
            from ui.dashboard import Dashboard
            Dashboard(self.user_service, user).mainloop()
        else:
            messagebox.showerror("Error de autenticación", message)
            self.txt_password.delete(0, tk.END)