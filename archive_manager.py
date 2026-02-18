import customtkinter as ctk
from tkinter import messagebox, ttk
from database import Database
from export_utils import ExportManager
from datetime import datetime, timedelta
import tkinter as tk

# Premium Color Palette
COLORS = {
    "primary": "#1e3a8a",
    "primary_light": "#3b82f6",
    "primary_dark": "#1e40af",
    "secondary": "#0f766e",
    "accent": "#f59e0b",
    "text_primary": "#1f2937",
    "text_secondary": "#6b7280",
    "bg_light": "#f9fafb",
    "bg_white": "#ffffff",
    "success": "#10b981",
    "danger": "#ef4444",
    "warning": "#f59e0b",
    "border": "#e5e7eb",
    "dark_bg": "#111827",
    "card_bg": "#1f2937",
}

# Font configurations
FONT_TITLE = ("Segoe UI", 28, "bold")
FONT_HEADER = ("Segoe UI", 20, "bold")
FONT_SUBHEADER = ("Segoe UI", 14, "bold")
FONT_BODY = ("Segoe UI", 11)
FONT_SMALL = ("Segoe UI", 10)
FONT_BUTTON = ("Segoe UI", 11, "bold")

class PremiumButton(ctk.CTkButton):
    """Premium styled button with smooth transitions"""
    def __init__(self, *args, **kwargs):
        style = kwargs.pop("style", "primary")
        
        if style == "primary":
            kwargs["fg_color"] = COLORS["primary"]
            kwargs["hover_color"] = COLORS["primary_dark"]
        elif style == "secondary":
            kwargs["fg_color"] = COLORS["secondary"]
            kwargs["hover_color"] = "#0d5a54"
        elif style == "accent":
            kwargs["fg_color"] = COLORS["accent"]
            kwargs["hover_color"] = "#d97706"
            kwargs["text_color"] = "black"
        elif style == "danger":
            kwargs["fg_color"] = COLORS["danger"]
            kwargs["hover_color"] = "#dc2626"
        elif style == "ghost":
            kwargs["fg_color"] = "transparent"
            kwargs["border_width"] = 2
            kwargs["border_color"] = COLORS["primary_light"]
            kwargs["text_color"] = COLORS["primary_light"]
            kwargs["hover_color"] = COLORS["primary"]
        
        kwargs.setdefault("font", FONT_BUTTON)
        kwargs.setdefault("corner_radius", 8)
        kwargs.setdefault("height", 40)
        kwargs.setdefault("text_color", "white")
        
        super().__init__(*args, **kwargs)

class PremiumCard(ctk.CTkFrame):
    """Premium card with subtle styling"""
    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            fg_color=COLORS["bg_white"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"]
        )
        
class StatCard(PremiumCard):
    """Statistics card for KPIs"""
    def __init__(self, master, title, value, subtitle="", color=COLORS["primary_light"], **kwargs):
        super().__init__(master, **kwargs)
        
        # Title
        title_label = ctk.CTkLabel(
            self,
            text=title,
            font=FONT_SMALL,
            text_color=COLORS["text_secondary"]
        )
        title_label.pack(anchor="w", padx=20, pady=(15, 5))
        
        # Value with color
        value_label = ctk.CTkLabel(
            self,
            text=str(value),
            font=("Segoe UI", 32, "bold"),
            text_color=color
        )
        value_label.pack(anchor="w", padx=20, pady=5)
        
        # Subtitle
        if subtitle:
            subtitle_label = ctk.CTkLabel(
                self,
                text=subtitle,
                font=FONT_SMALL,
                text_color=COLORS["text_secondary"]
            )
            subtitle_label.pack(anchor="w", padx=20, pady=(5, 15))

class ArchiveManagerApp(ctk.CTk):
    """Premium Archive Manager Application"""
    
    def __init__(self):
        super().__init__()
        
        self.db = Database()
        self.export_manager = ExportManager
        
        # Window configuration
        self.title("Archive Manager Pro - Gestion d'Archives Professionnelle")
        self.geometry("1600x900")
        self.minsize(1200, 700)
        
        # Set appearance
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        
        # Configure main grid
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(1, weight=1)
        
        # Build UI
        self.create_header()
        self.create_layout()
        
        # Handle closing
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def create_header(self):
        """Create premium header section"""
        header = ctk.CTkFrame(self, fg_color=COLORS["primary"], height=80)
        header.grid(row=0, column=0, columnspan=2, sticky="ew", padx=0, pady=0)
        header.grid_propagate(False)
        
        # Left section - Logo and title
        left_frame = ctk.CTkFrame(header, fg_color="transparent")
        left_frame.pack(side="left", fill="both", expand=True, padx=40, pady=20)
        
        title = ctk.CTkLabel(
            left_frame,
            text="Archive Manager Pro",
            font=FONT_HEADER,
            text_color="white"
        )
        title.pack(anchor="w")
        
        subtitle = ctk.CTkLabel(
            left_frame,
            text="Gestion Professionnelle des Archives d'Entreprise",
            font=FONT_SMALL,
            text_color="#dbeafe"
        )
        subtitle.pack(anchor="w", pady=(3, 0))
        
        # Right section - System status
        right_frame = ctk.CTkFrame(header, fg_color="transparent")
        right_frame.pack(side="right", fill="both", padx=40, pady=20)
        
        status_label = ctk.CTkLabel(
            right_frame,
            text="● Système en ligne",
            font=FONT_SMALL,
            text_color="#86efac"
        )
        status_label.pack(anchor="e")
        
    def create_layout(self):
        """Create main layout with sidebar and content"""
        # Sidebar
        sidebar = ctk.CTkFrame(self, fg_color=COLORS["bg_white"], width=280)
        sidebar.grid(row=1, column=0, sticky="nsew", padx=15, pady=15)
        sidebar.grid_propagate(False)
        
        self.create_sidebar(sidebar)
        
        # Main content area
        content_container = ctk.CTkFrame(self, fg_color=COLORS["bg_light"])
        content_container.grid(row=1, column=1, sticky="nsew", padx=15, pady=15)
        content_container.grid_rowconfigure(0, weight=1)
        content_container.grid_columnconfigure(0, weight=1)
        
        self.content_frame = content_container
        
        # Show dashboard by default
        self.show_dashboard()
        
    def create_sidebar(self, sidebar):
        """Create navigation sidebar"""
        # Header
        header_label = ctk.CTkLabel(
            sidebar,
            text="Navigation",
            font=FONT_SUBHEADER,
            text_color=COLORS["primary"]
        )
        header_label.pack(padx=20, pady=(20, 15))
        
        # Separator
        sep1 = ctk.CTkFrame(sidebar, height=2, fg_color=COLORS["border"])
        sep1.pack(fill="x", padx=20, pady=(0, 15))
        
        # Navigation items
        nav_items = [
            ("Dashboard", self.show_dashboard),
            ("Voir Archives", self.show_archives),
            ("Ajouter Archive", self.show_add_form),
            ("Rechercher", self.show_search),
            ("Rapports", self.show_analytics),
        ]
        
        for label, command in nav_items:
            btn = ctk.CTkButton(
                sidebar,
                text=label,
                command=command,
                font=FONT_BODY,
                height=45,
                corner_radius=8,
                fg_color="transparent",
                border_width=2,
                border_color=COLORS["primary_light"],
                text_color=COLORS["primary"],
                hover_color=COLORS["primary_light"],
            )
            btn.pack(fill="x", padx=15, pady=6)
        
        # Separator
        sep2 = ctk.CTkFrame(sidebar, height=2, fg_color=COLORS["border"])
        sep2.pack(fill="x", padx=20, pady=15)
        
        # Export section
        export_label = ctk.CTkLabel(
            sidebar,
            text="Exporter",
            font=FONT_SUBHEADER,
            text_color=COLORS["primary"]
        )
        export_label.pack(padx=20, pady=(0, 12))
        
        PremiumButton(sidebar, text="Exporter Excel", command=self.export_to_excel, style="success").pack(fill="x", padx=15, pady=5)
        PremiumButton(sidebar, text="Exporter PDF", command=self.export_to_pdf, style="secondary").pack(fill="x", padx=15, pady=5)
    
    def show_dashboard(self):
        """Display dashboard view"""
        self.clear_content()
        
        # Scrollable content
        scroll = ctk.CTkScrollableFrame(
            self.content_frame,
            fg_color="transparent"
        )
        scroll.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Title
        title = ctk.CTkLabel(
            scroll,
            text="Tableau de Bord",
            font=FONT_HEADER,
            text_color=COLORS["primary"]
        )
        title.pack(anchor="w", padx=20, pady=(20, 5))
        
        subtitle = ctk.CTkLabel(
            scroll,
            text="Vue d'ensemble de vos archives et statistiques clés",
            font=FONT_SMALL,
            text_color=COLORS["text_secondary"]
        )
        subtitle.pack(anchor="w", padx=20, pady=(0, 20))
        
        # KPI Section
        kpi_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        kpi_frame.pack(fill="x", padx=20, pady=(0, 30))
        
        archives = self.db.get_all_archives()
        total = len(archives)
        active = len([a for a in archives if a.get('statut') == 'Actif'])
        expiring = len([a for a in archives if self.is_expiring_soon(a.get('date_peremption'))])
        expired = len([a for a in archives if self.is_expired(a.get('date_peremption'))])
        
        kpi_data = [
            ("Archives Totales", total, COLORS["primary_light"], "Nombre total d'archives"),
            ("Actives", active, COLORS["success"], "Archives actives"),
            ("Expirant Bientôt", expiring, COLORS["warning"], "Dans les 30 jours"),
            ("Expirées", expired, COLORS["danger"], "Qui ont expiré"),
        ]
        
        for col, (title_text, value, color, desc) in enumerate(kpi_data):
            card = StatCard(
                kpi_frame,
                title=title_text,
                value=value,
                subtitle=desc,
                color=color
            )
            card.grid(row=0, column=col, sticky="ew", padx=10, pady=0)
        
        kpi_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        
        # Recent archives section
        section_label = ctk.CTkLabel(
            scroll,
            text="Archives Récentes",
            font=FONT_SUBHEADER,
            text_color=COLORS["primary"]
        )
        section_label.pack(anchor="w", padx=20, pady=(20, 15))
        
        # Table frame
        table_frame = PremiumCard(scroll)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Create treeview with better styling
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Treeview', 
                       font=FONT_SMALL,
                       rowheight=35,
                       background=COLORS["bg_white"],
                       fieldbackground=COLORS["bg_white"],
                       foreground=COLORS["text_primary"])
        style.configure('Treeview.Heading',
                       font=FONT_BODY,
                       background=COLORS["primary_light"],
                       foreground="white")
        style.map('Treeview', background=[('selected', COLORS["primary_light"])])
        
        columns = ("ID", "Description", "Département", "Statut", "Date Arch", "Date Expir")
        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            height=10,
            show="headings",
            style='Treeview'
        )
        
        # Configure columns
        tree.column("ID", width=50, anchor="center")
        tree.column("Description", width=280)
        tree.column("Département", width=150)
        tree.column("Statut", width=120)
        tree.column("Date Arch", width=120)
        tree.column("Date Expir", width=120)
        
        # Configure headings
        for col in columns:
            tree.heading(col, text=col)
        
        # Add recent data
        recent_archives = sorted(archives, key=lambda x: x.get('date_modification', ''), reverse=True)[:10]
        for archive in recent_archives:
            tree.insert("", "end", values=(
                archive.get('id'),
                (archive.get('description') or '')[:40],
                archive.get('departement'),
                archive.get('statut'),
                archive.get('date_archivage'),
                archive.get('date_peremption')
            ))
        
        tree.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Action buttons
        btn_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=20)
        
        PremiumButton(btn_frame, text="Ajouter Nouvelle Archive", command=self.show_add_form, style="accent").pack(side="left", padx=5)
        PremiumButton(btn_frame, text="Voir Toutes les Archives", command=self.show_archives, style="primary").pack(side="left", padx=5)
    
    def show_archives(self):
        """Display all archives in table view"""
        self.clear_content()
        
        scroll = ctk.CTkScrollableFrame(
            self.content_frame,
            fg_color="transparent"
        )
        scroll.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Title
        title = ctk.CTkLabel(
            scroll,
            text="Toutes les Archives",
            font=FONT_HEADER,
            text_color=COLORS["primary"]
        )
        title.pack(anchor="w", padx=20, pady=(20, 5))
        
        # Filter section
        filter_frame = PremiumCard(scroll)
        filter_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        filter_content = ctk.CTkFrame(filter_frame, fg_color="transparent")
        filter_content.pack(fill="x", padx=20, pady=15)
        
        # Department filter
        dept_label = ctk.CTkLabel(filter_content, text="Département:", font=FONT_BODY, text_color=COLORS["text_primary"])
        dept_label.pack(side="left", padx=(0, 10))
        
        depts = list(set([a.get('departement') for a in self.db.get_all_archives() if a.get('departement')]))
        self.dept_var = ctk.StringVar(value="Tous")
        
        dept_combo = ctk.CTkComboBox(
            filter_content,
            values=["Tous"] + sorted(depts),
            variable=self.dept_var,
            command=self.refresh_archive_table,
            font=FONT_BODY,
            width=200
        )
        dept_combo.pack(side="left", padx=(0, 30))
        
        # Status filter
        status_label = ctk.CTkLabel(filter_content, text="Statut:", font=FONT_BODY, text_color=COLORS["text_primary"])
        status_label.pack(side="left", padx=(0, 10))
        
        self.status_var = ctk.StringVar(value="Tous")
        status_combo = ctk.CTkComboBox(
            filter_content,
            values=["Tous", "Actif", "Archivé", "Détruit"],
            variable=self.status_var,
            command=self.refresh_archive_table,
            font=FONT_BODY,
            width=150
        )
        status_combo.pack(side="left")
        
        # Table
        table_frame = PremiumCard(scroll)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        columns = ("ID", "Date Arch", "Date Exp", "Description", "Département", "Service", "Emplacement", "Responsable", "Type", "Statut")
        
        style = ttk.Style()
        style.configure('Treeview', font=FONT_SMALL, rowheight=32)
        style.configure('Treeview.Heading', font=FONT_BODY)
        
        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            height=15,
            show="headings",
            style='Treeview'
        )
        
        # Configure columns
        widths = [40, 110, 110, 200, 100, 100, 120, 120, 100, 80]
        for col, width in zip(columns, widths):
            self.tree.column(col, width=width, anchor="center")
            self.tree.heading(col, text=col)
        
        self.tree.pack(fill="both", expand=True, padx=15, pady=15)
        self.refresh_archive_table()
        
        # Action buttons
        btn_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=20)
        
        PremiumButton(btn_frame, text="Ajouter Archive", command=self.show_add_form, style="accent").pack(side="left", padx=5)
        PremiumButton(btn_frame, text="Rafraîchir", command=self.refresh_archive_table, style="ghost").pack(side="left", padx=5)
    
    def refresh_archive_table(self):
        """Refresh archive table with filters"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        dept_filter = self.dept_var.get()
        status_filter = self.status_var.get()
        
        archives = self.db.get_all_archives()
        
        if dept_filter != "Tous":
            archives = [a for a in archives if a.get('departement') == dept_filter]
        if status_filter != "Tous":
            archives = [a for a in archives if a.get('statut') == status_filter]
        
        for archive in archives:
            self.tree.insert("", "end", values=(
                archive.get('id'),
                archive.get('date_archivage'),
                archive.get('date_peremption'),
                (archive.get('description') or '')[:50],
                archive.get('departement'),
                archive.get('service'),
                archive.get('emplacement'),
                archive.get('responsable'),
                archive.get('type_document'),
                archive.get('statut')
            ))
    
    def show_add_form(self):
        """Display form to add new archive"""
        self.clear_content()
        
        scroll = ctk.CTkScrollableFrame(
            self.content_frame,
            fg_color="transparent"
        )
        scroll.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Title
        title = ctk.CTkLabel(
            scroll,
            text="Ajouter Nouvelle Archive",
            font=FONT_HEADER,
            text_color=COLORS["primary"]
        )
        title.pack(anchor="w", padx=20, pady=(20, 5))
        
        subtitle = ctk.CTkLabel(
            scroll,
            text="Complétez le formulaire ci-dessous pour enregistrer une nouvelle archive",
            font=FONT_SMALL,
            text_color=COLORS["text_secondary"]
        )
        subtitle.pack(anchor="w", padx=20, pady=(0, 20))
        
        form_card = PremiumCard(scroll)
        form_card.pack(fill="both", padx=20, pady=0)
        
        form_frame = ctk.CTkFrame(form_card, fg_color="transparent")
        form_frame.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Two column layout
        left_col = ctk.CTkFrame(form_frame, fg_color="transparent")
        left_col.pack(side="left", fill="both", expand=True, padx=(0, 30))
        
        right_col = ctk.CTkFrame(form_frame, fg_color="transparent")
        right_col.pack(side="left", fill="both", expand=True, padx=(30, 0))
        
        # Form fields
        self.form_fields = {}
        
        fields_left = [
            ("archive_id", "ID Archive", "text"),
            ("date_arch", "Date Archivage (YYYY-MM-DD)", "text"),
            ("date_perem", "Date Péremption (YYYY-MM-DD)", "text"),
            ("description", "Description", "text"),
            ("departement", "Département", "combo"),
        ]
        
        fields_right = [
            ("service", "Service", "text"),
            ("emplacement", "Emplacement", "text"),
            ("responsable", "Responsable", "text"),
            ("type_doc", "Type de Document", "combo"),
            ("statut", "Statut", "combo"),
        ]
        
        for field_id, label, field_type in fields_left:
            self.create_form_field(left_col, field_id, label, field_type)
        
        for field_id, label, field_type in fields_right:
            self.create_form_field(right_col, field_id, label, field_type)
        
        # Buttons
        btn_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        btn_frame.pack(fill="x", pady=(30, 0))
        
        PremiumButton(btn_frame, text="Enregistrer Archive", command=self.save_archive, style="accent").pack(side="left", padx=5)
        PremiumButton(btn_frame, text="Annuler", command=self.show_dashboard, style="ghost").pack(side="left", padx=5)
    
    def create_form_field(self, parent, field_id, label, field_type):
        """Create a form field"""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", pady=15)
        
        label_widget = ctk.CTkLabel(
            frame,
            text=label,
            font=FONT_BODY,
            text_color=COLORS["text_primary"]
        )
        label_widget.pack(anchor="w", pady=(0, 8))
        
        if field_type == "text":
            field = ctk.CTkEntry(
                frame,
                height=40,
                font=FONT_BODY,
                fg_color=COLORS["bg_light"],
                border_color=COLORS["border"],
                border_width=2,
                text_color=COLORS["text_primary"]
            )
        elif field_type == "combo":
            if field_id == "departement":
                values = list(set([a.get('departement') for a in self.db.get_all_archives() if a.get('departement')] or ["RH", "Finance", "IT"]))
            elif field_id == "type_doc":
                values = ["Document", "Dossier", "Rapport", "Courrier", "Autre"]
            elif field_id == "statut":
                values = ["Actif", "Archivé", "Détruit"]
            
            field = ctk.CTkComboBox(
                frame,
                values=values,
                height=40,
                font=FONT_BODY,
                fg_color=COLORS["bg_light"],
                border_color=COLORS["border"],
                border_width=2,
                text_color=COLORS["text_primary"]
            )
        
        field.pack(fill="x")
        self.form_fields[field_id] = field
    
    def save_archive(self):
        """Save new archive"""
        try:
            data = {k: v.get() if hasattr(v, 'get') else "" for k, v in self.form_fields.items()}
            
            if not data.get("description"):
                messagebox.showerror("Erreur", "Veuillez remplir tous les champs obligatoires")
                return
            
            archive_data = {
                'date_archivage': data.get("date_arch"),
                'date_peremption': data.get("date_perem"),
                'description': data.get("description"),
                'departement': data.get("departement"),
                'service': data.get("service"),
                'emplacement': data.get("emplacement"),
                'responsable': data.get("responsable"),
                'type_document': data.get("type_doc"),
                'statut': data.get("statut", "Actif")
            }
            
            self.db.add_archive(archive_data)
            
            messagebox.showinfo("Succès", "Archive enregistrée avec succès!")
            self.show_archives()
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'enregistrement: {str(e)}")
    
    def show_search(self):
        """Display search interface"""
        self.clear_content()
        
        scroll = ctk.CTkScrollableFrame(
            self.content_frame,
            fg_color="transparent"
        )
        scroll.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Title
        title = ctk.CTkLabel(
            scroll,
            text="Rechercher des Archives",
            font=FONT_HEADER,
            text_color=COLORS["primary"]
        )
        title.pack(anchor="w", padx=20, pady=(20, 5))
        
        # Search card
        search_card = PremiumCard(scroll)
        search_card.pack(fill="x", padx=20, pady=(0, 30))
        
        search_frame = ctk.CTkFrame(search_card, fg_color="transparent")
        search_frame.pack(fill="x", padx=30, pady=25)
        
        search_label = ctk.CTkLabel(search_frame, text="Entrez un terme de recherche:", font=FONT_BODY, text_color=COLORS["text_primary"])
        search_label.pack(anchor="w", pady=(0, 12))
        
        self.search_entry = ctk.CTkEntry(
            search_frame,
            height=45,
            font=FONT_BODY,
            fg_color=COLORS["bg_light"],
            border_color=COLORS["primary_light"],
            border_width=2,
            text_color=COLORS["text_primary"]
        )
        self.search_entry.pack(fill="x")
        self.search_entry.bind("<Return>", lambda e: self.perform_search())
        
        btn_frame = ctk.CTkFrame(search_frame, fg_color="transparent")
        btn_frame.pack(fill="x", pady=(20, 0))
        
        PremiumButton(btn_frame, text="Rechercher", command=self.perform_search, style="primary").pack(side="left")
        
        # Results
        self.search_results_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        self.search_results_frame.pack(fill="both", expand=True, padx=20, pady=(20, 0))
    
    def perform_search(self):
        """Perform search operation"""
        for widget in self.search_results_frame.winfo_children():
            widget.destroy()
        
        query = self.search_entry.get()
        if not query:
            messagebox.showwarning("Attention", "Veuillez entrer un terme de recherche")
            return
        
        results = self.db.search_archives(query)
        
        if not results:
            no_results = ctk.CTkLabel(
                self.search_results_frame,
                text="Aucun résultat trouvé",
                font=FONT_BODY,
                text_color=COLORS["text_secondary"]
            )
            no_results.pack(pady=20)
            return
        
        results_label = ctk.CTkLabel(
            self.search_results_frame,
            text=f"{len(results)} résultats trouvés",
            font=FONT_SUBHEADER,
            text_color=COLORS["primary"]
        )
        results_label.pack(anchor="w", pady=(0, 15))
        
        for result in results:
            result_card = PremiumCard(self.search_results_frame)
            result_card.pack(fill="x", pady=8)
            
            content = ctk.CTkFrame(result_card, fg_color="transparent")
            content.pack(fill="x", padx=20, pady=15)
            
            title = ctk.CTkLabel(content, text=result[2], font=FONT_BODY, text_color=COLORS["primary"])
            title.pack(anchor="w")
            
            info = f"ID: {result[0]} | Département: {result[4]} | Statut: {result[9]}"
            info_label = ctk.CTkLabel(content, text=info, font=FONT_SMALL, text_color=COLORS["text_secondary"])
            info_label.pack(anchor="w", pady=(5, 0))
    
    def show_analytics(self):
        """Display analytics dashboard"""
        self.clear_content()
        
        scroll = ctk.CTkScrollableFrame(
            self.content_frame,
            fg_color="transparent"
        )
        scroll.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Title
        title = ctk.CTkLabel(
            scroll,
            text="Rapports & Analyses",
            font=FONT_HEADER,
            text_color=COLORS["primary"]
        )
        title.pack(anchor="w", padx=20, pady=(20, 5))
        
        subtitle = ctk.CTkLabel(
            scroll,
            text="Analyse détaillée de vos archives par département et statut",
            font=FONT_SMALL,
            text_color=COLORS["text_secondary"]
        )
        subtitle.pack(anchor="w", padx=20, pady=(0, 20))
        
        archives = self.db.get_all_archives()
        
        # Department breakdown
        dept_label = ctk.CTkLabel(scroll, text="Archives par Département", font=FONT_SUBHEADER, text_color=COLORS["primary"])
        dept_label.pack(anchor="w", padx=20, pady=(0, 15))
        
        depts = {}
        for a in archives:
            dept = a.get('departement', 'Inconnu')
            depts[dept] = depts.get(dept, 0) + 1
        
        dept_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        dept_frame.pack(fill="x", padx=20, pady=(0, 30))
        
        for dept, count in sorted(depts.items(), key=lambda x: x[1], reverse=True):
            card = PremiumCard(dept_frame)
            card.pack(fill="x", pady=6)
            
            content = ctk.CTkFrame(card, fg_color="transparent")
            content.pack(fill="x", padx=20, pady=12)
            
            dept_name = ctk.CTkLabel(content, text=dept, font=FONT_BODY, text_color=COLORS["text_primary"])
            dept_name.pack(side="left")
            
            count_label = ctk.CTkLabel(content, text=f"{count} archives", font=FONT_BODY, text_color=COLORS["primary_light"])
            count_label.pack(side="right")
        
        # Status breakdown
        status_label = ctk.CTkLabel(scroll, text="Archives par Statut", font=FONT_SUBHEADER, text_color=COLORS["primary"])
        status_label.pack(anchor="w", padx=20, pady=(0, 15))
        
        statuses = {}
        for a in archives:
            status = a.get('statut', 'Inconnu')
            statuses[status] = statuses.get(status, 0) + 1
        
        status_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        status_frame.pack(fill="x", padx=20, pady=(0, 30))
        
        for status, count in statuses.items():
            card = PremiumCard(status_frame)
            card.pack(fill="x", pady=6)
            
            content = ctk.CTkFrame(card, fg_color="transparent")
            content.pack(fill="x", padx=20, pady=12)
            
            status_name = ctk.CTkLabel(content, text=status, font=FONT_BODY, text_color=COLORS["text_primary"])
            status_name.pack(side="left")
            
            count_label = ctk.CTkLabel(content, text=f"{count} archives", font=FONT_BODY, text_color=COLORS["success"])
            count_label.pack(side="right")
    
    def export_to_excel(self):
        """Export data to Excel"""
        try:
            archives = self.db.get_all_archives()
            self.export_manager.export_to_excel(archives, "archives_export.xlsx")
            messagebox.showinfo("Succès", "Données exportées vers archives_export.xlsx")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {str(e)}")
    
    def export_to_pdf(self):
        """Export data to PDF"""
        try:
            archives = self.db.get_all_archives()
            self.export_manager.export_to_pdf(archives, "archives_report.pdf")
            messagebox.showinfo("Succès", "Rapport généré: archives_report.pdf")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {str(e)}")
    
    def is_expiring_soon(self, expiry_date):
        """Check if archive is expiring within 30 days"""
        try:
            exp_date = datetime.strptime(expiry_date, "%Y-%m-%d")
            return 0 < (exp_date - datetime.now()).days <= 30
        except:
            return False
    
    def is_expired(self, expiry_date):
        """Check if archive is expired"""
        try:
            exp_date = datetime.strptime(expiry_date, "%Y-%m-%d")
            return exp_date < datetime.now()
        except:
            return False
    
    def clear_content(self):
        """Clear content frame"""
        try:
            for widget in self.content_frame.winfo_children():
                widget.destroy()
        except:
            pass
    
    def on_closing(self):
        """Handle app closing properly"""
        try:
            self.destroy()
        except:
            import sys
            sys.exit(0)

if __name__ == "__main__":
    app = ArchiveManagerApp()
    app.mainloop()
