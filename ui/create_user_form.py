import tkinter as tk
from tkinter import ttk, messagebox
from models.user import UserRole
from services.user_service import UserService


class CreateUserForm(tk.Tk):
    """
    Capa de Presentación (Tkinter).
    Solo se comunica con el Service Layer.
    """

    def __init__(self, user_service: UserService):
        super().__init__()
        self.user_service = user_service

        self.title("Sistema de Gestión Académica - Crear Usuario")
        self.geometry("520x480")
        self.resizable(False, False)
        self.configure(bg="#f0f4f8")

        # Centrar ventana
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (520 // 2)
        y = (self.winfo_screenheight() // 2) - (480 // 2)
        self.geometry(f"+{x}+{y}")

        self._build_ui()

    def _build_ui(self):
        # Frame principal
        main_frame = tk.Frame(self, bg="#f0f4f8", padx=30, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Título
        title = tk.Label(
            main_frame,
            text="Crear Usuario por Rol / Privilegio",
            font=("Segoe UI", 16, "bold"),
            bg="#f0f4f8",
            fg="#1e3a5f"
        )
        title.pack(pady=(0, 25))

        # Campos
        self._create_field(main_frame, "Usuario:", "username")
        self._create_field(main_frame, "Contraseña:", "password", show="*")
        self._create_field(main_frame, "Nombre completo:", "full_name")
        self._create_field(main_frame, "Correo electrónico:", "email")

        # Combo de roles
        role_frame = tk.Frame(main_frame, bg="#f0f4f8")
        role_frame.pack(fill=tk.X, pady=8)

        tk.Label(
            role_frame,
            text="Rol / Privilegio:",
            font=("Segoe UI", 10),
            bg="#f0f4f8",
            width=18,
            anchor="w"
        ).pack(side=tk.LEFT)

        self.role_var = tk.StringVar()
        self.cmb_role = ttk.Combobox(
            role_frame,
            textvariable=self.role_var,
            values=[role.value for role in UserRole],
            state="readonly",
            font=("Segoe UI", 10),
            width=28
        )
        self.cmb_role.current(0)
        self.cmb_role.pack(side=tk.LEFT, padx=(5, 0))

        # Botones
        btn_frame = tk.Frame(main_frame, bg="#f0f4f8")
        btn_frame.pack(pady=30)

        style = ttk.Style()
        style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))

        ttk.Button(
            btn_frame,
            text="Crear Usuario",
            command=self._on_create,
            style="Accent.TButton",
            width=15
        ).pack(side=tk.LEFT, padx=8)

        ttk.Button(
            btn_frame,
            text="Limpiar",
            command=self._on_clear,
            width=12
        ).pack(side=tk.LEFT, padx=8)

        ttk.Button(
            btn_frame,
            text="Ver Usuarios",
            command=self._on_view_users,
            width=12
        ).pack(side=tk.LEFT, padx=8)

        # Separador y lista rápida
        ttk.Separator(main_frame, orient="horizontal").pack(fill=tk.X, pady=10)

        tk.Label(
            main_frame,
            text="Usuarios registrados (últimos):",
            font=("Segoe UI", 9, "bold"),
            bg="#f0f4f8",
            fg="#555"
        ).pack(anchor="w")

        self.listbox = tk.Listbox(
            main_frame,
            height=6,
            font=("Consolas", 9),
            bg="white",
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground="#ccc"
        )
        self.listbox.pack(fill=tk.BOTH, expand=True, pady=(5, 0))

        self._refresh_user_list()

    def _create_field(self, parent, label_text: str, attr_name: str, show: str = None):
        frame = tk.Frame(parent, bg="#f0f4f8")
        frame.pack(fill=tk.X, pady=6)

        tk.Label(
            frame,
            text=label_text,
            font=("Segoe UI", 10),
            bg="#f0f4f8",
            width=18,
            anchor="w"
        ).pack(side=tk.LEFT)

        entry = ttk.Entry(frame, font=("Segoe UI", 10), width=30, show=show)
        entry.pack(side=tk.LEFT, padx=(5, 0))
        setattr(self, f"txt_{attr_name}", entry)

    def _on_create(self):
        username = self.txt_username.get()
        password = self.txt_password.get()
        full_name = self.txt_full_name.get()
        email = self.txt_email.get()
        role_str = self.role_var.get()

        # Convertir string a enum
        role = next(r for r in UserRole if r.value == role_str)

        success, message = self.user_service.create_user(
            username, password, full_name, email, role
        )

        if success:
            messagebox.showinfo("Éxito", message)
            self._on_clear()
            self._refresh_user_list()
        else:
            messagebox.showwarning("Validación", message)

    def _on_clear(self):
        self.txt_username.delete(0, tk.END)
        self.txt_password.delete(0, tk.END)
        self.txt_full_name.delete(0, tk.END)
        self.txt_email.delete(0, tk.END)
        self.cmb_role.current(0)
        self.txt_username.focus()

    def _on_view_users(self):
        users = self.user_service.get_all_users()
        if not users:
            messagebox.showinfo("Usuarios", "No hay usuarios registrados todavía.")
            return

        # Ventana de detalle
        detail = tk.Toplevel(self)
        detail.title("Listado de Usuarios")
        detail.geometry("650x350")
        detail.transient(self)

        columns = ("id", "username", "full_name", "role", "email", "created")
        tree = ttk.Treeview(detail, columns=columns, show="headings", height=12)

        tree.heading("id", text="ID")
        tree.heading("username", text="Usuario")
        tree.heading("full_name", text="Nombre")
        tree.heading("role", text="Rol")
        tree.heading("email", text="Email")
        tree.heading("created", text="Creado")

        tree.column("id", width=40, anchor="center")
        tree.column("username", width=100)
        tree.column("full_name", width=150)
        tree.column("role", width=110)
        tree.column("email", width=150)
        tree.column("created", width=120)

        for u in users:
            tree.insert("", tk.END, values=(
                u.id,
                u.username,
                u.full_name,
                u.role.value,
                u.email,
                u.created_at.strftime("%Y-%m-%d %H:%M")
            ))

        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(detail, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def _refresh_user_list(self):
        self.listbox.delete(0, tk.END)
        users = self.user_service.get_all_users()[:8]  # últimos 8
        for u in users:
            self.listbox.insert(tk.END, f"[{u.id}] {u.username} – {u.role.value} – {u.full_name}")