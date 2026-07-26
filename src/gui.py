import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, timedelta
import os
from .calendar_manager import CalendarManager
import calendar as cal_module

class ModernStyle:
    """Modern color and style definitions"""
    # Premium Color Palette
    PRIMARY = "#1e293b"        # Slate-900 - Deep professional blue
    SECONDARY = "#0f766e"     # Teal-900 - Professional teal
    ACCENT = "#dc2626"        # Red-600 - Vibrant red
    SUCCESS = "#16a34a"       # Green-600 - Professional green
    BACKGROUND = "#f8fafc"    # Slate-50 - Subtle background
    CARD_BG = "#ffffff"       # Pure white
    TEXT_PRIMARY = "#1e293b"  # Slate-900
    TEXT_SECONDARY = "#64748b" # Slate-500
    BORDER = "#e2e8f0"        # Slate-200 - Light border
    TODAY = "#ea580c"         # Orange-600 - Warm accent
    HOVER = "#0369a1"         # Sky-700 - Hover state
    SHADOW = "#00000015"      # Soft shadow
    DISABLED = "#cbd5e1"      # Slate-300
    
    @staticmethod
    def get_font(name, size, style=""):
        """Get professional font with better hierarchy"""
        style_map = {
            "bold": ("Segoe UI", int(size), "bold"),
            "italic": ("Segoe UI", int(size), "italic"),
            "title": ("Segoe UI", int(size), "bold"),
            "mono": ("Consolas", int(size), ""),
            "": ("Segoe UI", int(size), "normal")
        }
        return style_map.get(style, ("Segoe UI", int(size)))
    
    @staticmethod
    def create_shadow_frame(parent, bg_color=CARD_BG):
        """Create a frame with shadow effect"""
        # Outer frame for shadow
        shadow = tk.Frame(parent, bg=SHADOW, highlightthickness=0)
        shadow.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Inner frame with actual content
        inner = tk.Frame(shadow, bg=bg_color, highlightthickness=0)
        inner.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)
        
        return inner
    
    @staticmethod
    def create_button(parent, text, bg_color=PRIMARY, fg_color="white", 
                     command=None, width=None, height=None, font_size=11):
        """Create a professional button with consistent styling"""
        button = tk.Button(
            parent,
            text=text,
            bg=bg_color,
            fg=fg_color,
            font=ModernStyle.get_font("", font_size, "bold"),
            padx=20,
            pady=14,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=ModernStyle.adjust_color(bg_color, -20),
            activeforeground=fg_color,
            bd=0,
            highlightthickness=0,
            command=command
        )
        if width:
            button.config(width=width)
        if height:
            button.config(height=height)
        return button
    
    @staticmethod
    def adjust_color(color, adjustment):
        """Adjust color brightness for hover states"""
        # Convert hex to RGB
        color = color.lstrip('#')
        rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
        # Adjust each component
        adjusted = tuple(max(0, min(255, c + adjustment)) for c in rgb)
        # Convert back to hex
        return f"#{adjusted[0]:02x}{adjusted[1]:02x}{adjusted[2]:02x}"



class DateRangeDialog(tk.Toplevel):
    """Dialog for selecting date range for export"""
    def __init__(self, parent, title="Select Date Range"):
        super().__init__(parent)
        self.title(title)
        self.resizable(False, False)
        self.result = None
        
        # Center dialog
        self.transient(parent)
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        dialog_width = 450
        dialog_height = 330
        x = (screen_width - dialog_width) // 2
        y = (screen_height - dialog_height) // 2
        self.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        self.configure(bg=ModernStyle.BACKGROUND)
        
        # Main frame
        main_frame = tk.Frame(self, bg=ModernStyle.CARD_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(main_frame, text="Select Date Range for Export",
                              font=ModernStyle.get_font("", 13, "bold"),
                              bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY)
        title_label.pack(anchor=tk.W, pady=(0, 15))
        
        # Start date
        start_frame = tk.Frame(main_frame, bg=ModernStyle.CARD_BG)
        start_frame.pack(fill=tk.X, pady=8)
        
        tk.Label(start_frame, text="Start Date:",
                font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_PRIMARY).pack(anchor=tk.W)
        
        self.start_date_var = tk.StringVar(value=(datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d"))
        start_entry = tk.Entry(start_frame, textvariable=self.start_date_var,
                              font=ModernStyle.get_font("", 10),
                              bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                              relief=tk.FLAT, bd=0)
        start_entry.pack(fill=tk.X, ipady=8, pady=(4, 0))
        
        # End date
        end_frame = tk.Frame(main_frame, bg=ModernStyle.CARD_BG)
        end_frame.pack(fill=tk.X, pady=8)
        
        tk.Label(end_frame, text="End Date:",
                font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_PRIMARY).pack(anchor=tk.W)
        
        self.end_date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        end_entry = tk.Entry(end_frame, textvariable=self.end_date_var,
                            font=ModernStyle.get_font("", 10),
                            bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                            relief=tk.FLAT, bd=0)
        end_entry.pack(fill=tk.X, ipady=8, pady=(4, 0))
        
        # Info text
        info_label = tk.Label(main_frame, text="Format: YYYY-MM-DD (e.g., 2026-01-15)",
                             font=ModernStyle.get_font("", 8),
                             bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_SECONDARY)
        info_label.pack(anchor=tk.W, pady=(4, 20))
        
        # Buttons
        button_frame = tk.Frame(main_frame, bg=ModernStyle.CARD_BG)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        export_btn = ModernStyle.create_button(button_frame, "📊 Export",
                                               bg_color=ModernStyle.SUCCESS,
                                               command=self.ok_clicked,
                                               font_size=10)
        export_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = ModernStyle.create_button(button_frame, "Cancel",
                                               bg_color=ModernStyle.BORDER,
                                               fg_color=ModernStyle.TEXT_PRIMARY,
                                               command=self.cancel_clicked,
                                               font_size=10)
        cancel_btn.pack(side=tk.LEFT, padx=5)
        
        # Make dialog modal
        self.grab_set()
    
    def ok_clicked(self):
        """Handle OK button"""
        try:
            start_date = datetime.strptime(self.start_date_var.get(), "%Y-%m-%d").date()
            end_date = datetime.strptime(self.end_date_var.get(), "%Y-%m-%d").date()
            
            if start_date > end_date:
                messagebox.showerror("Error", "Start date must be before end date")
                return
            
            self.result = {
                'start_date': start_date,
                'end_date': end_date
            }
            self.destroy()
        except ValueError:
            messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD")
    
    def cancel_clicked(self):
        """Handle Cancel button"""
        self.result = None
        self.destroy()


class AddItemDialog(tk.Toplevel):
    """Professional tabbed dialog for adding meetings and visits"""
    def __init__(self, parent, date_obj, cm=None, parent_gui=None):
        super().__init__(parent)
        self.title("Add Meeting or Visit")
        self.resizable(True, True)
        self.cm = cm
        self.date_obj = date_obj
        self.parent_gui = parent_gui
        self.view_meetings_tab = None
        self.view_visits_tab = None
        
        # Center dialog on screen
        self.transient(parent)
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        dialog_width = 800
        dialog_height = 950
        x = (screen_width - dialog_width) // 2
        y = (screen_height - dialog_height) // 2
        self.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        self.configure(bg=ModernStyle.BACKGROUND)
        
        # Main container
        main_frame = tk.Frame(self, bg=ModernStyle.CARD_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Professional Header
        header = tk.Frame(main_frame, bg=ModernStyle.SECONDARY, height=65)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title_label = tk.Label(header, text="Add New Item", 
                              font=ModernStyle.get_font("", 16, "bold"),
                              bg=ModernStyle.SECONDARY, fg="white")
        title_label.pack(side=tk.LEFT, padx=25, pady=18)
        
        subtitle_label = tk.Label(header, text="Add a meeting or visit on " + date_obj.strftime('%A, %b %d'),
                                 font=ModernStyle.get_font("", 9),
                                 bg=ModernStyle.SECONDARY, fg="#cbd5e1")
        subtitle_label.pack(side=tk.LEFT, padx=25, pady=(0, 3))
        
        # Create notebook (tabbed interface)
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Configure custom notebook style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background=ModernStyle.BACKGROUND, borderwidth=0)
        style.configure('TNotebook.Tab', 
                       font=ModernStyle.get_font("", 10, "bold"),
                       padding=[20, 12],
                       background=ModernStyle.BORDER,
                       foreground=ModernStyle.TEXT_SECONDARY)
        style.map('TNotebook.Tab',
                 background=[('selected', ModernStyle.SECONDARY)],
                 foreground=[('selected', 'white')],
                 padding=[('selected', [20, 12])])
        
        # Tab 1: Add Meeting
        meeting_tab = tk.Frame(notebook, bg=ModernStyle.CARD_BG)
        notebook.add(meeting_tab, text="📌 Add Meeting")
        self.create_meeting_tab(meeting_tab)
        
        # Tab 2: View Meetings
        self.view_meetings_tab = tk.Frame(notebook, bg=ModernStyle.CARD_BG)
        notebook.add(self.view_meetings_tab, text="📋 View Meetings")
        self.create_view_meetings_tab_dialog(self.view_meetings_tab, date_obj)
        
        # Tab 3: Add Visit
        visit_tab = tk.Frame(notebook, bg=ModernStyle.CARD_BG)
        notebook.add(visit_tab, text="👥 Add Visit")
        self.create_visit_tab(visit_tab)
        
        # Tab 4: View Visits
        self.view_visits_tab = tk.Frame(notebook, bg=ModernStyle.CARD_BG)
        notebook.add(self.view_visits_tab, text="📋 View Visits")
        self.create_view_visits_tab_dialog(self.view_visits_tab, date_obj)
    
    def enable_mousewheel(self, canvas):
        """Enable mouse wheel scrolling for canvas"""
        def on_mousewheel(event):
            # event.delta is positive for scroll up, negative for scroll down
            # On Windows, delta is typically +120 or -120
            # On Linux (with event.num): 4 is up, 5 is down
            if event.num == 4 or event.delta > 0:
                canvas.yview_scroll(-3, "units")
            elif event.num == 5 or event.delta < 0:
                canvas.yview_scroll(3, "units")
        
        # Bind to parent window to enable scrolling when hovering over canvas
        canvas.bind("<MouseWheel>", on_mousewheel)
        canvas.bind("<Button-4>", on_mousewheel)
        canvas.bind("<Button-5>", on_mousewheel)
        
        # Bind to focus in/out to handle mousewheel globally when canvas is active
        def on_enter(event):
            canvas.bind_all("<MouseWheel>", on_mousewheel)
            canvas.bind_all("<Button-4>", on_mousewheel)
            canvas.bind_all("<Button-5>", on_mousewheel)
        
        def on_leave(event):
            try:
                canvas.unbind_all("<MouseWheel>")
                canvas.unbind_all("<Button-4>")
                canvas.unbind_all("<Button-5>")
            except:
                pass
        
        canvas.bind("<Enter>", on_enter)
        canvas.bind("<Leave>", on_leave)
    
    def create_meeting_tab(self, parent):
        """Create professional meeting form in tab"""
        # Scrollable container
        canvas = tk.Canvas(parent, bg=ModernStyle.BACKGROUND, highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        form_frame = tk.Frame(canvas, bg=ModernStyle.BACKGROUND)
        
        form_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set, bg=ModernStyle.BACKGROUND)
        
        # Date section
        date_section = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        date_section.pack(fill=tk.X, padx=20, pady=(20, 15))
        
        date_label = tk.Label(date_section, text="Date", font=ModernStyle.get_font("", 9, "bold"),
                             bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_SECONDARY)
        date_label.pack(anchor=tk.W, pady=(0, 5))
        
        date_display = tk.Label(date_section, text=self.date_obj.strftime("%A, %B %d, %Y"),
                               font=ModernStyle.get_font("", 13, "bold"),
                               bg=ModernStyle.CARD_BG, fg=ModernStyle.SECONDARY)
        date_display.pack(anchor=tk.W, pady=(0, 10))
        
        # Divider
        divider = tk.Frame(date_section, bg=ModernStyle.BORDER, height=1)
        divider.pack(fill=tk.X, pady=10)
        
        # Title section
        title_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        title_frame.pack(fill=tk.X, padx=20, pady=(10, 15))
        
        # Title (required field)
        title_label = tk.Label(title_frame, text="TITLE *", font=ModernStyle.get_font("", 8, "bold"),
                              bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        title_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.meeting_title = tk.Entry(title_frame, font=ModernStyle.get_font("", 10),
                                     bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG,
                                     fg=ModernStyle.TEXT_PRIMARY)
        self.meeting_title.pack(fill=tk.X, ipady=8)
        self.meeting_title.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Time section
        time_label = tk.Label(form_frame, text="TIME (HH:MM) *", font=ModernStyle.get_font("", 8, "bold"),
                             bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        time_label.pack(anchor=tk.W, padx=20, pady=(15, 4))
        
        self.meeting_time = tk.Entry(form_frame, font=ModernStyle.get_font("", 10),
                                    bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.meeting_time.insert(0, "10:00")
        self.meeting_time.pack(fill=tk.X, padx=20, pady=(0, 15), ipady=8)
        self.meeting_time.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Location and Attendees section
        loc_att_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        loc_att_frame.pack(fill=tk.X, padx=20, pady=(15, 15))
        
        location_label = tk.Label(loc_att_frame, text="LOCATION / COMPANY", font=ModernStyle.get_font("", 8, "bold"),
                                 bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        location_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.meeting_location = tk.Entry(loc_att_frame, font=ModernStyle.get_font("", 10),
                                        bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.meeting_location.pack(fill=tk.X, pady=(0, 12), ipady=8)
        self.meeting_location.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        attendees_label = tk.Label(loc_att_frame, text="ATTENDEES", font=ModernStyle.get_font("", 8, "bold"),
                                  bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        attendees_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.meeting_attendees = tk.Entry(loc_att_frame, font=ModernStyle.get_font("", 10),
                                         bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.meeting_attendees.pack(fill=tk.X, ipady=8)
        self.meeting_attendees.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Status section
        status_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        status_frame.pack(fill=tk.X, padx=20, pady=(15, 15))
        
        status_label = tk.Label(status_frame, text="STATUS", font=ModernStyle.get_font("", 8, "bold"),
                               bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        status_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.meeting_status = ttk.Combobox(status_frame, values=["Not Started", "In Progress", "Completed", "Cancelled"],
                                          font=ModernStyle.get_font("", 10), state="readonly")
        self.meeting_status.set("Not Started")
        self.meeting_status.pack(fill=tk.X, ipady=6)
        
        # Structured Notes section - Issue Discussed
        note_label = tk.Label(form_frame, text="ISSUE DISCUSSED", font=ModernStyle.get_font("", 8, "bold"),
                             bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        note_label.pack(anchor=tk.W, padx=20, pady=(15, 4))
        
        self.meeting_issue = tk.Text(form_frame, font=ModernStyle.get_font("", 9),
                                    height=2, bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.meeting_issue.pack(fill=tk.X, padx=10, pady=(0, 12), ipady=8)
        self.meeting_issue.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Corrective Action
        action_label = tk.Label(form_frame, text="CORRECTIVE ACTION", font=ModernStyle.get_font("", 8, "bold"),
                               bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        action_label.pack(anchor=tk.W, padx=20, pady=(0, 4))
        
        self.meeting_action = tk.Text(form_frame, font=ModernStyle.get_font("", 9),
                                     height=2, bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.meeting_action.pack(fill=tk.X, padx=10, pady=(0, 12), ipady=8)
        self.meeting_action.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Responsible Person - single line entry
        resp_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        resp_frame.pack(fill=tk.X, padx=20, pady=(0, 12))
        
        resp_label = tk.Label(resp_frame, text="RESPONSIBLE PERSON", font=ModernStyle.get_font("", 8, "bold"),
                             bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        resp_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.meeting_responsible = tk.Entry(resp_frame, font=ModernStyle.get_font("", 10),
                                           bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.meeting_responsible.pack(fill=tk.X, ipady=8)
        self.meeting_responsible.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Who (entered by user)
        who_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        who_frame.pack(fill=tk.X, padx=20, pady=(0, 12))
        
        who_label = tk.Label(who_frame, text="WHO (Name/Initials)", font=ModernStyle.get_font("", 8, "bold"),
                            bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        who_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.meeting_who = tk.Entry(who_frame, font=ModernStyle.get_font("", 10),
                                   bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.meeting_who.pack(fill=tk.X, ipady=8)
        self.meeting_who.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # When (date/time entered by user)
        when_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        when_frame.pack(fill=tk.X, padx=20, pady=(0, 12))
        
        when_label = tk.Label(when_frame, text="WHEN (Date/Time)", font=ModernStyle.get_font("", 8, "bold"),
                             bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        when_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.meeting_when = tk.Entry(when_frame, font=ModernStyle.get_font("", 10),
                                    bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.meeting_when.pack(fill=tk.X, ipady=8)
        self.meeting_when.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # TRANSCRIPT section with input + scrollable list
        transcript_label = tk.Label(form_frame, text="TRANSCRIPT", font=ModernStyle.get_font("", 8, "bold"),
                                   bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        transcript_label.pack(anchor=tk.W, padx=20, pady=(15, 4))
        
        # Input frame for adding transcript lines
        transcript_input_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        transcript_input_frame.pack(fill=tk.X, padx=20, pady=(0, 8))
        
        self.meeting_transcript_entry = tk.Entry(transcript_input_frame, font=ModernStyle.get_font("", 9),
                                                 bg=ModernStyle.CARD_BG, relief=tk.SOLID, bd=1)
        self.meeting_transcript_entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8), ipady=6)
        self.meeting_transcript_entry.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        add_transcript_btn = tk.Button(transcript_input_frame, text="+ Add", 
                                      font=ModernStyle.get_font("", 8, "bold"),
                                      bg=ModernStyle.SUCCESS, fg="white", relief=tk.FLAT,
                                      padx=10, command=self.add_meeting_transcript_item)
        add_transcript_btn.pack(side=tk.LEFT)
        
        # Transcript items list frame
        transcript_list_frame = tk.Frame(form_frame, bg=ModernStyle.CARD_BG, relief=tk.SOLID, bd=1)
        transcript_list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 25), ipady=0)
        
        # Canvas for scrollable transcript items
        transcript_canvas = tk.Canvas(transcript_list_frame, bg=ModernStyle.CARD_BG, highlightthickness=0, height=120)
        transcript_scrollbar = ttk.Scrollbar(transcript_list_frame, orient="vertical", command=transcript_canvas.yview)
        self.meeting_transcript_items_frame = tk.Frame(transcript_canvas, bg=ModernStyle.CARD_BG)
        
        self.meeting_transcript_items_frame.bind("<Configure>", 
                                                lambda e: transcript_canvas.configure(scrollregion=transcript_canvas.bbox("all")))
        transcript_canvas.create_window((0, 0), window=self.meeting_transcript_items_frame, anchor="nw")
        transcript_canvas.configure(yscrollcommand=transcript_scrollbar.set)
        
        self.meeting_transcript_lines = []  # List to store transcript lines
        
        transcript_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        transcript_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Save button - professional styling
        button_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        button_frame.pack(fill=tk.X, padx=20, pady=(0, 30))
        
        save_btn = ModernStyle.create_button(button_frame, "+ ADD MEETING", 
                                            bg_color=ModernStyle.SUCCESS,
                                            command=self.save_meeting,
                                            font_size=12)
        save_btn.pack(fill=tk.X)
        
        # Enable mouse wheel scrolling
        self.enable_mousewheel(canvas)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_visit_tab(self, parent):
        """Create professional visit form in tab"""
        # Scrollable container
        canvas = tk.Canvas(parent, bg=ModernStyle.BACKGROUND, highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        form_frame = tk.Frame(canvas, bg=ModernStyle.BACKGROUND)
        
        form_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set, bg=ModernStyle.BACKGROUND)
        
        # Date section
        date_section = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        date_section.pack(fill=tk.X, padx=20, pady=(20, 15))
        
        date_label = tk.Label(date_section, text="Date", font=ModernStyle.get_font("", 9, "bold"),
                             bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_SECONDARY)
        date_label.pack(anchor=tk.W, pady=(0, 5))
        
        date_display = tk.Label(date_section, text=self.date_obj.strftime("%A, %B %d, %Y"),
                               font=ModernStyle.get_font("", 13, "bold"),
                               bg=ModernStyle.CARD_BG, fg=ModernStyle.SECONDARY)
        date_display.pack(anchor=tk.W, pady=(0, 10))
        
        # Divider
        divider = tk.Frame(date_section, bg=ModernStyle.BORDER, height=1)
        divider.pack(fill=tk.X, pady=10)
        
        # Company Name section
        company_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        company_frame.pack(fill=tk.X, padx=20, pady=(10, 15))
        
        company_label = tk.Label(company_frame, text="COMPANY NAME *", font=ModernStyle.get_font("", 8, "bold"),
                                bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        company_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.visit_company = tk.Entry(company_frame, font=ModernStyle.get_font("", 10),
                                      bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.visit_company.pack(fill=tk.X, ipady=8)
        self.visit_company.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Visiting Person section
        manager_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        manager_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        manager_label = tk.Label(manager_frame, text="VISITING PERSON *", font=ModernStyle.get_font("", 8, "bold"),
                                bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        manager_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.visit_manager = tk.Entry(manager_frame, font=ModernStyle.get_font("", 10),
                                      bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.visit_manager.pack(fill=tk.X, ipady=8)
        self.visit_manager.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Branch/Location section
        branch_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        branch_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        branch_label = tk.Label(branch_frame, text="BRANCH / LOCATION *", font=ModernStyle.get_font("", 8, "bold"),
                               bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        branch_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.visit_branch = tk.Entry(branch_frame, font=ModernStyle.get_font("", 10),
                                     bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.visit_branch.pack(fill=tk.X, ipady=8)
        self.visit_branch.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Time section
        time_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        time_frame.pack(fill=tk.X, padx=20, pady=(15, 15))
        
        time_label = tk.Label(time_frame, text="VISIT TIME (HH:MM) *", font=ModernStyle.get_font("", 8, "bold"),
                             bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        time_label.pack(anchor=tk.W, pady=(0, 4))
        
        self.visit_time = tk.Entry(time_frame, font=ModernStyle.get_font("", 10),
                                   bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.visit_time.insert(0, "10:00")
        self.visit_time.pack(fill=tk.X, ipady=8)
        self.visit_time.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        # Purpose section - Add purposes one by one
        purpose_label = tk.Label(form_frame, text="PURPOSE OF VISIT *", font=ModernStyle.get_font("", 8, "bold"),
                                bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY)
        purpose_label.pack(anchor=tk.W, padx=20, pady=(15, 4))
        
        # Input frame for adding purposes
        purpose_input_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        purpose_input_frame.pack(fill=tk.X, padx=10, pady=(0, 8))
        
        self.purpose_entry = tk.Entry(purpose_input_frame, font=ModernStyle.get_font("", 9),
                                      bd=0, relief=tk.FLAT, bg=ModernStyle.CARD_BG)
        self.purpose_entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 8), ipady=8)
        self.purpose_entry.config(highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        
        add_purpose_btn = tk.Button(purpose_input_frame, text="+ Add", 
                                   font=ModernStyle.get_font("", 8, "bold"),
                                   bg=ModernStyle.SUCCESS, fg="white", relief=tk.FLAT,
                                   padx=10, command=self.add_purpose_item)
        add_purpose_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Purposes list frame
        purposes_list_frame = tk.Frame(form_frame, bg=ModernStyle.CARD_BG, relief=tk.SOLID, bd=1)
        purposes_list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 25))
        
        # Canvas for scrollable purposes
        purposes_canvas = tk.Canvas(purposes_list_frame, bg=ModernStyle.CARD_BG, highlightthickness=0)
        purposes_scrollbar = ttk.Scrollbar(purposes_list_frame, orient="vertical", command=purposes_canvas.yview)
        self.purposes_items_frame = tk.Frame(purposes_canvas, bg=ModernStyle.CARD_BG)
        
        self.purposes_items_frame.bind("<Configure>", 
                                       lambda e: purposes_canvas.configure(scrollregion=purposes_canvas.bbox("all")))
        purposes_canvas.create_window((0, 0), window=self.purposes_items_frame, anchor="nw")
        purposes_canvas.configure(yscrollcommand=purposes_scrollbar.set)
        
        self.purposes_list = []  # List to store purposes
        
        purposes_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        purposes_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Save button - professional styling
        button_frame = tk.Frame(form_frame, bg=ModernStyle.BACKGROUND)
        button_frame.pack(fill=tk.X, padx=20, pady=(0, 30))
        
        save_btn = ModernStyle.create_button(button_frame, "+ ADD VISIT", 
                                            bg_color="#8b5cf6",
                                            command=self.save_visit,
                                            font_size=12)
        save_btn.pack(fill=tk.X)
        
        # Enable mouse wheel scrolling
        self.enable_mousewheel(canvas)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def save_meeting(self):
        """Save meeting from form"""
        title = self.meeting_title.get().strip()
        time_str = self.meeting_time.get().strip()
        
        if not title:
            messagebox.showerror("Validation Error", "Title is required!")
            return
        
        if not time_str:
            messagebox.showerror("Validation Error", "Time is required!")
            return
        
        try:
            # Validate time format
            parts = time_str.split(':')
            if len(parts) != 2:
                raise ValueError()
            hour = int(parts[0])
            minute = int(parts[1])
            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError()
        except:
            messagebox.showerror("Validation Error", "Time must be in HH:MM format (e.g., 14:30)")
            return
        
        date_str = self.date_obj.strftime("%Y-%m-%d")
        date_time = f"{date_str} {time_str}"
        
        # Combine transcript lines with newlines
        combined_transcript = "\n".join(self.meeting_transcript_lines) if self.meeting_transcript_lines else None
        
        self.cm.add_meeting(
            title=title,
            date_time=date_time,
            location=self.meeting_location.get() or None,
            attendees=self.meeting_attendees.get() or None,
            issue_discussed=self.meeting_issue.get("1.0", tk.END).strip() or None,
            corrective_action=self.meeting_action.get("1.0", tk.END).strip() or None,
            responsible_person=self.meeting_responsible.get().strip() or None,
            note_who=self.meeting_who.get().strip() or None,
            note_when=self.meeting_when.get().strip() or None,
            status=self.meeting_status.get(),
            transcript=combined_transcript
        )
        
        # Refresh the View Meetings tab to show the newly added meeting
        self.refresh_view_meetings()
        
        messagebox.showinfo("Success", "✅ Meeting added successfully!")
        self.meeting_title.delete(0, tk.END)
        self.meeting_attendees.delete(0, tk.END)
        self.meeting_location.delete(0, tk.END)
        self.meeting_issue.delete("1.0", tk.END)
        self.meeting_action.delete("1.0", tk.END)
        self.meeting_responsible.delete(0, tk.END)
        self.meeting_who.delete(0, tk.END)
        self.meeting_when.delete(0, tk.END)
        self.meeting_transcript_entry.delete(0, tk.END)
        self.meeting_transcript_lines.clear()
        for widget in self.meeting_transcript_items_frame.winfo_children():
            widget.destroy()
    
    def add_meeting_transcript_item(self):
        """Add a transcript line to the Add Meeting form"""
        line = self.meeting_transcript_entry.get().strip()
        
        if not line:
            messagebox.showwarning("Warning", "Please enter transcript text before adding")
            return
        
        # Add to list
        self.meeting_transcript_lines.append(line)
        
        # Create item widget
        self.create_meeting_transcript_item_widget(line)
        
        # Clear input
        self.meeting_transcript_entry.delete(0, tk.END)
        self.meeting_transcript_entry.focus()
    
    def create_meeting_transcript_item_widget(self, line):
        """Create a transcript item widget in the Add Meeting form"""
        item_frame = tk.Frame(self.meeting_transcript_items_frame, bg=ModernStyle.CARD_BG, relief=tk.FLAT)
        item_frame.pack(fill=tk.X, padx=5, pady=3)
        
        # Transcript line text
        line_text = tk.Label(item_frame, text=f"• {line}", font=ModernStyle.get_font("", 9),
                            bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_PRIMARY, justify=tk.LEFT, wraplength=280)
        line_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Delete button
        delete_btn = tk.Button(item_frame, text="✕", font=ModernStyle.get_font("", 8),
                              bg=ModernStyle.ACCENT, fg="white", relief=tk.FLAT, width=3,
                              command=lambda: self.remove_meeting_transcript_item(line, item_frame))
        delete_btn.pack(side=tk.RIGHT, padx=5)
    
    def remove_meeting_transcript_item(self, line, frame):
        """Remove a transcript line from the Add Meeting form"""
        self.meeting_transcript_lines.remove(line)
        frame.destroy()
    
    def refresh_view_meetings(self):
        """Refresh the View Meetings tab to show updated data"""
        if self.view_meetings_tab and self.view_meetings_tab.winfo_exists():
            # Clear all widgets from the tab
            for widget in self.view_meetings_tab.winfo_children():
                widget.destroy()
            # Recreate the view
            self.create_view_meetings_tab_dialog(self.view_meetings_tab, self.date_obj)
    
    def add_purpose_item(self):
        """Add a purpose item to the list"""
        purpose = self.purpose_entry.get().strip()
        
        if not purpose:
            messagebox.showwarning("Warning", "Please enter a purpose before adding")
            return
        
        # Add to list
        self.purposes_list.append(purpose)
        
        # Create item frame
        item_frame = tk.Frame(self.purposes_items_frame, bg=ModernStyle.CARD_BG, relief=tk.FLAT)
        item_frame.pack(fill=tk.X, padx=5, pady=3)
        
        # Purpose text
        purpose_text = tk.Label(item_frame, text=f"• {purpose}", font=ModernStyle.get_font("", 9),
                               bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_PRIMARY, justify=tk.LEFT, wraplength=280)
        purpose_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Delete button
        delete_btn = tk.Button(item_frame, text="✕", font=ModernStyle.get_font("", 8),
                              bg=ModernStyle.ACCENT, fg="white", relief=tk.FLAT, width=3,
                              command=lambda: self.remove_purpose_item(purpose, item_frame))
        delete_btn.pack(side=tk.RIGHT, padx=5)
        
        # Clear input
        self.purpose_entry.delete(0, tk.END)
        self.purpose_entry.focus()
    
    def remove_purpose_item(self, purpose, frame):
        """Remove a purpose item from the list"""
        self.purposes_list.remove(purpose)
        frame.destroy()
    
    def save_visit(self):
        """Save visit from form"""
        company = self.visit_company.get().strip()
        manager = self.visit_manager.get().strip()
        branch = self.visit_branch.get().strip()
        time_str = self.visit_time.get().strip()
        
        if not company:
            messagebox.showerror("Validation Error", "Company name is required!")
            return
        
        if not manager:
            messagebox.showerror("Validation Error", "Visiting person is required!")
            return
        
        if not branch:
            messagebox.showerror("Validation Error", "Branch/Location is required!")
            return
        
        if not time_str:
            messagebox.showerror("Validation Error", "Time is required!")
            return
        
        if not self.purposes_list:
            messagebox.showerror("Validation Error", "Please add at least one purpose of visit!")
            return
        
        try:
            parts = time_str.split(':')
            if len(parts) != 2:
                raise ValueError()
            hour = int(parts[0])
            minute = int(parts[1])
            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError()
        except:
            messagebox.showerror("Validation Error", "Time must be in HH:MM format (e.g., 14:30)")
            return
        
        date_str = self.date_obj.strftime("%Y-%m-%d")
        date_time = f"{date_str} {time_str}"
        
        # Combine purposes with newlines
        combined_purpose = "\n".join(self.purposes_list)
        
        self.cm.add_visit(
            company_name=company,
            area_manager=manager,
            branch_location=branch,
            date_time=date_time,
            purpose=combined_purpose
        )
        
        # Refresh the View Visits tab to show the newly added visit
        self.refresh_view_visits()
        
        messagebox.showinfo("Success", "✅ Visit added successfully!")
        self.visit_company.delete(0, tk.END)
        self.visit_manager.delete(0, tk.END)
        self.visit_branch.delete(0, tk.END)
        self.visit_time.delete(0, tk.END)
        self.visit_time.insert(0, "10:00")
        self.purpose_entry.delete(0, tk.END)
        
        # Clear purposes list
        self.purposes_list.clear()
        for widget in self.purposes_items_frame.winfo_children():
            widget.destroy()
        
        # Auto-export to Excel
        self.parent_gui.auto_export_visits()
    
    def refresh_view_visits(self):
        """Refresh the View Visits tab to show updated data"""
        if self.view_visits_tab:
            # Clear all widgets from the tab
            for widget in self.view_visits_tab.winfo_children():
                widget.destroy()
            # Recreate the view
            self.create_view_visits_tab_dialog(self.view_visits_tab, self.date_obj)

    def create_view_meetings_tab_dialog(self, parent, date_obj):
        """Create a table view of meetings for this date with edit/delete options"""
        date_str = date_obj.strftime("%Y-%m-%d")
        meetings = [m for m in self.cm.meetings if m['date_time'].startswith(date_str)]
        
        # Header frame
        header_frame = tk.Frame(parent, bg=ModernStyle.SECONDARY)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        
        headers = ["Time", "Title", "Location", "Status", "Actions"]
        column_widths = [80, 150, 120, 100, 150]
        
        for i, (header, width) in enumerate(zip(headers, column_widths)):
            tk.Label(header_frame, text=header, font=ModernStyle.get_font("", 10, "bold"),
                    bg=ModernStyle.SECONDARY, fg="white", width=width//10, anchor=tk.W).pack(side=tk.LEFT, padx=8, pady=10)
        
        # Canvas for scrollable content
        canvas = tk.Canvas(parent, bg=ModernStyle.CARD_BG, highlightthickness=0, height=200)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        content_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        content_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=content_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        if meetings:
            for meeting in sorted(meetings, key=lambda x: x['date_time']):
                row_frame = tk.Frame(content_frame, bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
                row_frame.pack(fill=tk.X, padx=0, pady=0, ipady=8)
                row_frame.bind("<Button-1>", lambda e, m=meeting: self.select_meeting_for_transcript(m))
                
                # Time
                tk.Label(row_frame, text=meeting['date_time'].split(' ')[1], 
                        font=ModernStyle.get_font("", 9),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY, 
                        width=8, anchor=tk.W).pack(side=tk.LEFT, padx=8)
                row_frame.bind("<Button-1>", lambda e, m=meeting: self.select_meeting_for_transcript(m))
                
                # Title
                tk.Label(row_frame, text=meeting.get('title', ''), 
                        font=ModernStyle.get_font("", 9),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                        width=18, anchor=tk.W).pack(side=tk.LEFT, padx=8)
                
                # Location
                tk.Label(row_frame, text=meeting.get('location', ''), 
                        font=ModernStyle.get_font("", 9),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                        width=14, anchor=tk.W).pack(side=tk.LEFT, padx=8)
                
                # Status
                status_color = {
                    'Completed': ModernStyle.SUCCESS,
                    'In Progress': ModernStyle.TODAY,
                    'Not Started': ModernStyle.BORDER
                }.get(meeting.get('status', ''), ModernStyle.TEXT_SECONDARY)
                
                tk.Label(row_frame, text=meeting.get('status', ''), 
                        font=ModernStyle.get_font("", 9),
                        bg=ModernStyle.BACKGROUND, fg=status_color,
                        width=12, anchor=tk.W).pack(side=tk.LEFT, padx=8)
                
                # Action buttons
                action_frame = tk.Frame(row_frame, bg=ModernStyle.BACKGROUND)
                action_frame.pack(side=tk.LEFT, padx=8)
                
                edit_btn = ModernStyle.create_button(action_frame, "✏️ Edit",
                                                    bg_color=ModernStyle.SECONDARY,
                                                    command=lambda m=meeting: self.parent_gui.edit_meeting_dialog(date_obj, m, self.refresh_view_meetings),
                                                    font_size=8)
                edit_btn.pack(side=tk.LEFT, padx=3)
                
                delete_btn = ModernStyle.create_button(action_frame, "🗑️ Delete",
                                                      bg_color=ModernStyle.ACCENT,
                                                      command=lambda m=meeting: self.parent_gui.delete_meeting(m, self.refresh_view_meetings),
                                                      font_size=8)
                delete_btn.pack(side=tk.LEFT, padx=3)
                
                # Separator
                tk.Frame(content_frame, bg=ModernStyle.BORDER, height=1).pack(fill=tk.X, pady=0)
        else:
            empty = tk.Frame(content_frame, bg=ModernStyle.CARD_BG)
            empty.pack(fill=tk.BOTH, expand=True, padx=15, pady=30)
            tk.Label(empty, text="No meetings scheduled for this date",
                    font=ModernStyle.get_font("", 11), bg=ModernStyle.CARD_BG,
                    fg=ModernStyle.TEXT_SECONDARY).pack()
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_view_visits_tab_dialog(self, parent, date_obj):
        """Create a table view of visits for this date with edit/delete options"""
        date_str = date_obj.strftime("%Y-%m-%d")
        visits = self.cm.get_visits_by_date(date_str)
        
        # Header frame
        header_frame = tk.Frame(parent, bg=ModernStyle.SUCCESS)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        
        headers = ["Time", "Company", "Visiting Person", "Branch", "Actions"]
        column_widths = [60, 140, 140, 120, 150]
        
        for i, (header, width) in enumerate(zip(headers, column_widths)):
            tk.Label(header_frame, text=header, font=ModernStyle.get_font("", 10, "bold"),
                    bg=ModernStyle.SUCCESS, fg="white", width=width//10, anchor=tk.W).pack(side=tk.LEFT, padx=8, pady=10)
        
        # Canvas for scrollable content
        canvas = tk.Canvas(parent, bg=ModernStyle.CARD_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        content_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        content_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=content_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        if visits:
            for visit in sorted(visits, key=lambda x: x['date_time']):
                row_frame = tk.Frame(content_frame, bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
                row_frame.pack(fill=tk.X, padx=0, pady=0, ipady=8)
                
                # Time
                tk.Label(row_frame, text=visit['date_time'].split(' ')[1], 
                        font=ModernStyle.get_font("", 9),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                        width=8, anchor=tk.W).pack(side=tk.LEFT, padx=8)
                
                # Company Name
                tk.Label(row_frame, text=visit.get('company_name', ''), 
                        font=ModernStyle.get_font("", 9),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                        width=16, anchor=tk.W).pack(side=tk.LEFT, padx=8)
                
                # Visiting Person
                tk.Label(row_frame, text=visit.get('area_manager', ''), 
                        font=ModernStyle.get_font("", 9),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                        width=16, anchor=tk.W).pack(side=tk.LEFT, padx=8)
                
                # Branch / Location
                tk.Label(row_frame, text=visit.get('branch_location', ''), 
                        font=ModernStyle.get_font("", 9),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                        width=14, anchor=tk.W).pack(side=tk.LEFT, padx=8)
                
                # Action buttons
                action_frame = tk.Frame(row_frame, bg=ModernStyle.BACKGROUND)
                action_frame.pack(side=tk.LEFT, padx=8)
                
                edit_btn = ModernStyle.create_button(action_frame, "✏️ Edit",
                                                    bg_color=ModernStyle.SECONDARY,
                                                    command=lambda v=visit: self.parent_gui.edit_visit_dialog(date_obj, v, self.refresh_view_visits),
                                                    font_size=8)
                edit_btn.pack(side=tk.LEFT, padx=3)
                
                delete_btn = ModernStyle.create_button(action_frame, "🗑️ Delete",
                                                      bg_color=ModernStyle.ACCENT,
                                                      command=lambda v=visit: self.parent_gui.delete_visit(v, self.refresh_view_visits),
                                                      font_size=8)
                delete_btn.pack(side=tk.LEFT, padx=3)
                
                # Separator
                tk.Frame(content_frame, bg=ModernStyle.BORDER, height=1).pack(fill=tk.X, pady=0)
        else:
            empty = tk.Frame(content_frame, bg=ModernStyle.CARD_BG)
            empty.pack(fill=tk.BOTH, expand=True, padx=15, pady=30)
            tk.Label(empty, text="No visits scheduled for this date",
                    font=ModernStyle.get_font("", 11), bg=ModernStyle.CARD_BG,
                    fg=ModernStyle.TEXT_SECONDARY).pack()
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def cancel(self):
        """Cancel dialog"""
        self.result = None
        self.destroy()


class MeetingDialog(tk.Toplevel):
    """Professional dialog for adding/editing a meeting"""
    def __init__(self, parent, date_obj, cm=None, meeting=None, on_save_callback=None):
        super().__init__(parent)
        self.title("Add Meeting" if not meeting else "Edit Meeting")
        self.geometry("850x900")
        self.resizable(True, True)
        self.cm = cm
        self.date_obj = date_obj
        self.date_str = date_obj.strftime("%Y-%m-%d")
        self.meeting = meeting
        self.on_save_callback = on_save_callback
        self.result = None
        
        # Center dialog on screen
        self.transient(parent)
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        dialog_width = 850
        dialog_height = 900
        x = (screen_width - dialog_width) // 2
        y = (screen_height - dialog_height) // 2
        self.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        # Configure styles
        self.configure(bg=ModernStyle.BACKGROUND)
        
        # Create main frame
        main_frame = tk.Frame(self, bg=ModernStyle.CARD_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Header
        header = tk.Frame(main_frame, bg=ModernStyle.SECONDARY, height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title_text = "Edit Meeting" if meeting else "Add New Meeting"
        title_label = tk.Label(header, text=title_text,
                              font=ModernStyle.get_font("", 18, "bold"),
                              bg=ModernStyle.SECONDARY, fg="white")
        title_label.pack(side=tk.LEFT, padx=30, pady=15)
        
        # Scrollable form
        canvas = tk.Canvas(main_frame, bg=ModernStyle.CARD_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        form_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        form_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Top padding
        tk.Frame(form_frame, bg=ModernStyle.CARD_BG, height=10).pack()
        
        # ===== SECTION 1: Date & Time =====
        section1 = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        section1.pack(fill=tk.X, padx=30, pady=(10, 25))
        
        # Date (read-only display)
        tk.Label(section1, text="Date", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        date_display = tk.Label(section1, text=date_obj.strftime("%A, %B %d, %Y"),
                               font=ModernStyle.get_font("", 11),
                               bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                               relief=tk.SOLID, bd=1)
        date_display.pack(fill=tk.X, pady=(0, 16), ipady=10)
        
        # Time and Duration side by side
        time_duration_frame = tk.Frame(section1, bg=ModernStyle.CARD_BG)
        time_duration_frame.pack(fill=tk.X)
        
        left_frame = tk.Frame(time_duration_frame, bg=ModernStyle.CARD_BG)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        tk.Label(left_frame, text="Time (HH:MM) *", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.time = tk.Entry(left_frame, font=ModernStyle.get_font("", 11),
                            bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if meeting:
            self.time.insert(0, meeting['date_time'].split(' ')[1])
        else:
            self.time.insert(0, "10:00")
        self.time.pack(fill=tk.X, ipady=8)
        

        
        # ===== SECTION 2: Meeting Details =====
        section2 = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        section2.pack(fill=tk.X, padx=30, pady=(0, 25))
        
        tk.Label(section2, text="Title *", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.title_entry = tk.Entry(section2, font=ModernStyle.get_font("", 11),
                                   bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if meeting:
            self.title_entry.insert(0, meeting.get('title', ''))
        self.title_entry.pack(fill=tk.X, pady=(0, 14), ipady=8)
        
        tk.Label(section2, text="Location", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.location = tk.Entry(section2, font=ModernStyle.get_font("", 11),
                                bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if meeting:
            location_val = meeting.get('location', '')
            if isinstance(location_val, list):
                location_val = ', '.join(location_val)
            self.location.insert(0, str(location_val))
        self.location.pack(fill=tk.X, pady=(0, 14), ipady=8)
        
        tk.Label(section2, text="Attendees", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.attendees = tk.Entry(section2, font=ModernStyle.get_font("", 11),
                                 bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if meeting:
            attendees_val = meeting.get('attendees', '')
            if isinstance(attendees_val, list):
                attendees_val = ', '.join(attendees_val)
            self.attendees.insert(0, str(attendees_val))
        self.attendees.pack(fill=tk.X, ipady=8)
        
        # ===== SECTION 3: Structured Notes =====
        section3 = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        section3.pack(fill=tk.X, padx=30, pady=(0, 25))
        
        tk.Label(section3, text="Issue Discussed", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.issue_discussed = tk.Text(section3, font=ModernStyle.get_font("", 10),
                                       bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1, height=2, wrap=tk.WORD)
        if meeting:
            self.issue_discussed.insert("1.0", meeting.get('issue_discussed', ''))
        self.issue_discussed.pack(fill=tk.X, pady=(0, 14), ipady=6)
        
        tk.Label(section3, text="Corrective Action", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.corrective_action = tk.Text(section3, font=ModernStyle.get_font("", 10),
                                        bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1, height=2, wrap=tk.WORD)
        if meeting:
            self.corrective_action.insert("1.0", meeting.get('corrective_action', ''))
        self.corrective_action.pack(fill=tk.X, pady=(0, 14), ipady=6)
        
        tk.Label(section3, text="Responsible Person", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.responsible_person = tk.Entry(section3, font=ModernStyle.get_font("", 11),
                                          bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if meeting:
            self.responsible_person.insert(0, meeting.get('responsible_person', ''))
        self.responsible_person.pack(fill=tk.X, pady=(0, 14), ipady=8)
        
        tk.Label(section3, text="Who (Name/Initials)", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.note_who = tk.Entry(section3, font=ModernStyle.get_font("", 11),
                                bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if meeting:
            self.note_who.insert(0, meeting.get('note_who', ''))
        self.note_who.pack(fill=tk.X, pady=(0, 14), ipady=8)
        
        tk.Label(section3, text="When (Date/Time)", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 14))
        self.note_when = tk.Entry(section3, font=ModernStyle.get_font("", 11),
                                 bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if meeting:
            self.note_when.insert(0, meeting.get('note_when', ''))
        self.note_when.pack(fill=tk.X, ipady=8)
        
        # Bottom padding for buttons
        tk.Frame(form_frame, bg=ModernStyle.CARD_BG, height=20).pack()
        
        # Buttons - sticky to bottom
        btn_frame = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        btn_frame.pack(fill=tk.X, padx=30, pady=(20, 30))
        
        save_btn = ModernStyle.create_button(btn_frame, "✓ Save Meeting", 
                                            bg_color=ModernStyle.SUCCESS,
                                            command=self.save,
                                            font_size=12)
        save_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        cancel_btn = ModernStyle.create_button(btn_frame, "✕ Cancel", 
                                             bg_color=ModernStyle.BORDER,
                                             fg_color=ModernStyle.TEXT_PRIMARY,
                                             command=self.cancel,
                                             font_size=12)
        cancel_btn.pack(side=tk.LEFT)
        
        # Enable mouse wheel scrolling
        self.enable_mousewheel(canvas)
        
        # Update canvas scroll region after all widgets are packed
        form_frame.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def enable_mousewheel(self, canvas):
        """Enable mouse wheel scrolling"""
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def on_enter(event):
            canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        def on_leave(event):
            canvas.unbind_all("<MouseWheel>")
        
        canvas.bind("<Enter>", on_enter)
        canvas.bind("<Leave>", on_leave)
    
    def save(self):
        """Save meeting"""
        title = self.title_entry.get().strip()
        time = self.time.get().strip()
        
        if not title or not time:
            messagebox.showerror("Error", "Title and time are required")
            return
        
        try:
            datetime.strptime(time, "%H:%M")
        except ValueError:
            messagebox.showerror("Error", "Invalid time format. Use HH:MM")
            return
        
        self.result = {
            'title': title,
            'time': time,
            'location': self.location.get().strip(),
            'attendees': self.attendees.get().strip(),
            'status': self.status.get(),
            'issue_discussed': self.issue_discussed.get("1.0", tk.END).strip(),
            'corrective_action': self.corrective_action.get("1.0", tk.END).strip(),
            'responsible_person': self.responsible_person.get().strip(),
            'note_who': self.note_who.get().strip(),
            'note_when': self.note_when.get().strip(),
            'transcript': self.transcript.get("1.0", tk.END).strip(),
            'minutes_items': []
        }
        
        # Call refresh callback if provided (for editing)
        if self.on_save_callback:
            self.on_save_callback()
        
        self.destroy()
    
    def cancel(self):
        """Cancel dialog"""
        self.result = None
        self.destroy()


class VisitsDialog(tk.Toplevel):
    """Professional dialog for adding/editing a visit"""
    def __init__(self, parent, date_obj, cm=None, visit=None, on_save_callback=None):
        super().__init__(parent)
        self.title("Add Visit" if not visit else "Edit Visit")
        self.geometry("900x1000")
        self.resizable(True, True)
        self.cm = cm
        self.date_obj = date_obj
        self.date_str = date_obj.strftime("%Y-%m-%d")
        self.visit = visit
        self.on_save_callback = on_save_callback
        self.result = None
        
        # Center dialog on screen
        self.transient(parent)
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        dialog_width = 900
        dialog_height = 1000
        x = (screen_width - dialog_width) // 2
        y = (screen_height - dialog_height) // 2
        self.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        # Configure styles
        self.configure(bg=ModernStyle.BACKGROUND)
        
        # Create main frame
        main_frame = tk.Frame(self, bg=ModernStyle.CARD_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Header
        header = tk.Frame(main_frame, bg=ModernStyle.SUCCESS, height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title_text = "Edit Visit" if visit else "Add New Visit"
        title_label = tk.Label(header, text=title_text,
                              font=ModernStyle.get_font("", 18, "bold"),
                              bg=ModernStyle.SUCCESS, fg="white")
        title_label.pack(side=tk.LEFT, padx=30, pady=15)
        
        # Scrollable form
        canvas = tk.Canvas(main_frame, bg=ModernStyle.CARD_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        form_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        form_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Top padding
        tk.Frame(form_frame, bg=ModernStyle.CARD_BG, height=10).pack()
        
        # ===== SECTION 1: Visit Date & Time =====
        section1 = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        section1.pack(fill=tk.X, padx=30, pady=(10, 25))
        
        # Visit Date (read-only display)
        tk.Label(section1, text="Visit Date", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        date_display = tk.Label(section1, text=date_obj.strftime("%A, %B %d, %Y"),
                               font=ModernStyle.get_font("", 11),
                               bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                               relief=tk.SOLID, bd=1)
        date_display.pack(fill=tk.X, pady=(0, 14), ipady=10)
        
        # Visit Time (HH:MM)
        tk.Label(section1, text="Visit Time (HH:MM) *", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.visit_time = tk.Entry(section1, font=ModernStyle.get_font("", 11),
                                   bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if visit:
            self.visit_time.insert(0, visit['date_time'].split(' ')[1])
        else:
            self.visit_time.insert(0, "10:00")
        self.visit_time.pack(fill=tk.X, ipady=8)
        
        # ===== SECTION 2: Company & Manager Info =====
        section2 = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        section2.pack(fill=tk.X, padx=30, pady=(0, 25))
        
        tk.Label(section2, text="Company Name *", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.company_name = tk.Entry(section2, font=ModernStyle.get_font("", 11),
                                     bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if visit:
            self.company_name.insert(0, visit.get('company_name', ''))
        self.company_name.pack(fill=tk.X, pady=(0, 14), ipady=8)
        
        tk.Label(section2, text="Visiting Person *", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.area_manager = tk.Entry(section2, font=ModernStyle.get_font("", 11),
                                     bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if visit:
            self.area_manager.insert(0, visit.get('area_manager', ''))
        self.area_manager.pack(fill=tk.X, pady=(0, 14), ipady=8)
        
        tk.Label(section2, text="Branch / Location *", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        self.branch_location = tk.Entry(section2, font=ModernStyle.get_font("", 11),
                                        bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        if visit:
            self.branch_location.insert(0, visit.get('branch_location', ''))
        self.branch_location.pack(fill=tk.X, ipady=8)
        
        # ===== SECTION 3: Visit Purpose =====
        section3 = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        section3.pack(fill=tk.X, padx=30, pady=(0, 25))
        
        tk.Label(section3, text="Purpose of Visit *", font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(anchor="w", pady=(0, 6))
        
        # Input frame for adding purposes
        purpose_input_frame = tk.Frame(section3, bg=ModernStyle.CARD_BG)
        purpose_input_frame.pack(fill=tk.X, pady=(0, 8))
        
        self.purpose_entry = tk.Entry(purpose_input_frame, font=ModernStyle.get_font("", 10),
                                      bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        self.purpose_entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8), ipady=8)
        
        add_purpose_btn = tk.Button(purpose_input_frame, text="+ Add", 
                                   font=ModernStyle.get_font("", 9, "bold"),
                                   bg=ModernStyle.SUCCESS, fg="white", relief=tk.FLAT,
                                   padx=10, command=self.add_dialog_purpose_item)
        add_purpose_btn.pack(side=tk.LEFT)
        
        # Purposes list frame
        purposes_list_frame = tk.Frame(section3, bg=ModernStyle.BACKGROUND, relief=tk.SOLID, bd=1)
        purposes_list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 14))
        
        # Canvas for scrollable purposes
        purposes_canvas = tk.Canvas(purposes_list_frame, bg=ModernStyle.BACKGROUND, highlightthickness=0, height=120)
        purposes_scrollbar = ttk.Scrollbar(purposes_list_frame, orient="vertical", command=purposes_canvas.yview)
        self.purposes_items_frame = tk.Frame(purposes_canvas, bg=ModernStyle.BACKGROUND)
        
        self.purposes_items_frame.bind("<Configure>", 
                                       lambda e: purposes_canvas.configure(scrollregion=purposes_canvas.bbox("all")))
        purposes_canvas.create_window((0, 0), window=self.purposes_items_frame, anchor="nw")
        purposes_canvas.configure(yscrollcommand=purposes_scrollbar.set)
        
        self.purposes_list = []  # List to store purposes
        
        # Populate with existing purposes if editing
        if visit and visit.get('purpose'):
            purpose_text = visit.get('purpose', '')
            # Split by newlines to handle multiple purposes
            purposes = [p.strip() for p in purpose_text.split('\n') if p.strip()]
            for purpose in purposes:
                self.purposes_list.append(purpose)
                self.create_purpose_item_widget(purpose)
        
        purposes_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        purposes_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bottom padding for buttons
        tk.Frame(form_frame, bg=ModernStyle.CARD_BG, height=20).pack()
        
        # Buttons - sticky to bottom
        btn_frame = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        btn_frame.pack(fill=tk.X, padx=30, pady=(20, 30))
        
        save_btn = ModernStyle.create_button(btn_frame, "✓ Save Visit", 
                                            bg_color=ModernStyle.SUCCESS,
                                            command=self.save,
                                            font_size=12)
        save_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        cancel_btn = ModernStyle.create_button(btn_frame, "✕ Cancel", 
                                             bg_color=ModernStyle.BORDER,
                                             fg_color=ModernStyle.TEXT_PRIMARY,
                                             command=self.cancel,
                                             font_size=12)
        cancel_btn.pack(side=tk.LEFT)
        
        # Enable mouse wheel scrolling
        self.enable_mousewheel(canvas)
        
        # Update canvas scroll region after all widgets are packed
        form_frame.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def enable_mousewheel(self, canvas):
        """Enable mouse wheel scrolling"""
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def on_enter(event):
            canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        def on_leave(event):
            canvas.unbind_all("<MouseWheel>")
        
        canvas.bind("<Enter>", on_enter)
        canvas.bind("<Leave>", on_leave)
    
    def create_purpose_item_widget(self, purpose):
        """Create a purpose item widget in the list"""
        item_frame = tk.Frame(self.purposes_items_frame, bg=ModernStyle.BACKGROUND, relief=tk.FLAT)
        item_frame.pack(fill=tk.X, padx=5, pady=3)
        
        # Purpose text
        purpose_text = tk.Label(item_frame, text=f"• {purpose}", font=ModernStyle.get_font("", 9),
                               bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY, justify=tk.LEFT, wraplength=250)
        purpose_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Delete button
        delete_btn = tk.Button(item_frame, text="✕", font=ModernStyle.get_font("", 8),
                              bg=ModernStyle.ACCENT, fg="white", relief=tk.FLAT, width=3,
                              command=lambda: self.remove_dialog_purpose_item(purpose, item_frame))
        delete_btn.pack(side=tk.RIGHT, padx=5)
    
    def add_dialog_purpose_item(self):
        """Add a purpose item to the list"""
        purpose = self.purpose_entry.get().strip()
        
        if not purpose:
            messagebox.showwarning("Warning", "Please enter a purpose before adding")
            return
        
        # Add to list
        self.purposes_list.append(purpose)
        
        # Create item widget
        self.create_purpose_item_widget(purpose)
        
        # Clear input
        self.purpose_entry.delete(0, tk.END)
        self.purpose_entry.focus()
    
    def remove_dialog_purpose_item(self, purpose, frame):
        """Remove a purpose item from the list"""
        self.purposes_list.remove(purpose)
        frame.destroy()
    
    def save(self):
        """Save visit"""
        company_name = self.company_name.get().strip()
        area_manager = self.area_manager.get().strip()
        branch_location = self.branch_location.get().strip()
        visit_time = self.visit_time.get().strip()
        
        if not company_name or not area_manager or not branch_location or not visit_time or not self.purposes_list:
            messagebox.showerror("Error", "All required fields must be filled (marked with *)")
            return
        
        try:
            datetime.strptime(visit_time, "%H:%M")
        except ValueError:
            messagebox.showerror("Error", "Invalid time format. Use HH:MM")
            return
        
        # Combine purposes with newlines
        combined_purpose = "\n".join(self.purposes_list)
        
        self.result = {
            'company_name': company_name,
            'area_manager': area_manager,
            'branch_location': branch_location,
            'visit_time': visit_time,
            'purpose': combined_purpose,
            'remark': None,
            'followup_dates': None
        }
        
        # Call refresh callback if provided (for editing)
        if self.on_save_callback:
            self.on_save_callback()
        
        self.destroy()
    
    def cancel(self):
        """Cancel dialog"""
        self.result = None
        self.destroy()


class DateDetailDialog(tk.Toplevel):
    """Tabbed dialog for managing meetings and visits for a specific date"""
    def __init__(self, parent, date_obj, cm=None):
        super().__init__(parent)
        self.title("Add Meeting")
        self.geometry("780x650")
        self.resizable(True, True)
        self.cm = cm
        self.date_obj = date_obj
        self.date_str = date_obj.strftime("%Y-%m-%d")
        
        # Center dialog on screen
        self.transient(parent)
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        dialog_width = 780
        dialog_height = 650
        x = (screen_width - dialog_width) // 2
        y = (screen_height - dialog_height) // 2
        self.geometry(f"+{x}+{y}")
        
        # Professional styling
        self.configure(bg=ModernStyle.BACKGROUND)
        
        # Create main container
        main_frame = tk.Frame(self, bg=ModernStyle.CARD_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Professional Header with teal background
        header = tk.Frame(main_frame, bg=ModernStyle.SECONDARY, height=65)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title_label = tk.Label(header, text="Add New Meeting", 
                              font=ModernStyle.get_font("", 16, "bold"),
                              bg=ModernStyle.SECONDARY, fg="white")
        title_label.pack(side=tk.LEFT, padx=25, pady=15)
        
        subtitle_label = tk.Label(header, text="Fill in meeting details to get started", 
                                 font=ModernStyle.get_font("", 9),
                                 bg=ModernStyle.SECONDARY, fg="#cbd5e1")
        subtitle_label.pack(side=tk.LEFT, padx=25, pady=(5, 15))
        
        # Create notebook (tabbed interface) - 4 tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Configure tab style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook.Tab', padding=[15, 8])
        
        # Tab 1: Add Meeting
        self.add_meeting_tab = tk.Frame(notebook, bg=ModernStyle.CARD_BG)
        notebook.add(self.add_meeting_tab, text="Add Meeting")
        self.create_add_meeting_tab()
        
        # Tab 2: View Meetings
        self.view_meetings_tab = tk.Frame(notebook, bg=ModernStyle.CARD_BG)
        notebook.add(self.view_meetings_tab, text="View Meetings")
        self.create_view_meetings_tab()
        
        # Tab 3: Visit
        self.add_visit_tab = tk.Frame(notebook, bg=ModernStyle.CARD_BG)
        notebook.add(self.add_visit_tab, text="Visit")
        self.create_add_visit_tab()
        
        # Tab 4: View Visits
        self.view_visits_tab = tk.Frame(notebook, bg=ModernStyle.CARD_BG)
        notebook.add(self.view_visits_tab, text="View Visits")
        self.create_view_visits_tab()
    
    def create_add_meeting_tab(self):
        """Create form to add a new meeting (full-width)"""
        # Scrollable container
        canvas = tk.Canvas(self.add_meeting_tab, bg=ModernStyle.CARD_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.add_meeting_tab, orient="vertical", command=canvas.yview)
        form_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        form_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Date display
        tk.Label(form_frame, text="Date", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(15, 2))
        date_display = tk.Label(form_frame, text=self.date_obj.strftime("%A, %B %d, %Y"),
                               font=ModernStyle.get_font("", 10), bg=ModernStyle.BACKGROUND,
                               fg=ModernStyle.TEXT_PRIMARY, relief=tk.FLAT, bd=0)
        date_display.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Meeting Title
        tk.Label(form_frame, text="Meeting Title *", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.meeting_title = tk.Entry(form_frame, font=ModernStyle.get_font("", 9),
                                     bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
        self.meeting_title.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Time
        tk.Label(form_frame, text="Time (HH:MM) *", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.meeting_time = tk.Entry(form_frame, font=ModernStyle.get_font("", 9),
                                    bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
        self.meeting_time.insert(0, "10:00")
        self.meeting_time.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Duration
        tk.Label(form_frame, text="Duration (minutes)", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.meeting_duration = tk.Entry(form_frame, font=ModernStyle.get_font("", 9),
                                        bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
        self.meeting_duration.insert(0, "60")
        self.meeting_duration.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Location / Link
        tk.Label(form_frame, text="Location / Link", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.meeting_location = tk.Entry(form_frame, font=ModernStyle.get_font("", 9),
                                        bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
        self.meeting_location.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Status
        tk.Label(form_frame, text="Status", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.meeting_status = ttk.Combobox(form_frame, values=['Not Started', 'In Progress', 'Completed', 'On Hold'],
                                          state='readonly')
        self.meeting_status.set('Not Started')
        self.meeting_status.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=4)
        
        # Notes
        tk.Label(form_frame, text="Meeting Transcript / Full Notes", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.meeting_notes = tk.Text(form_frame, font=ModernStyle.get_font("", 8),
                                    bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0, height=4)
        self.meeting_notes.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=6)
        
        # Add Meeting button
        btn_frame = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        btn_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        save_btn = ModernStyle.create_button(btn_frame, "+ Add Meeting", 
                                            bg_color=ModernStyle.SUCCESS,
                                            command=self.save_meeting,
                                            font_size=11)
        save_btn.pack(side=tk.LEFT)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_view_meetings_tab(self):
        """View all meetings for this date"""
        meetings = [m for m in self.cm.meetings if m['date_time'].startswith(self.date_str)]
        
        canvas = tk.Canvas(self.view_meetings_tab, bg=ModernStyle.CARD_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.view_meetings_tab, orient="vertical", command=canvas.yview)
        content_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        content_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=content_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        if meetings:
            for meeting in sorted(meetings, key=lambda x: x['date_time']):
                mtg_frame = tk.Frame(content_frame, bg=ModernStyle.BACKGROUND, relief=tk.RAISED, bd=1)
                mtg_frame.pack(fill=tk.X, padx=15, pady=10)
                
                # Meeting info
                info = tk.Frame(mtg_frame, bg=ModernStyle.BACKGROUND)
                info.pack(fill=tk.X, padx=10, pady=10)
                
                time_title = f"⏰ {meeting['date_time'].split(' ')[1]} - {meeting['title']}"
                tk.Label(info, text=time_title, font=ModernStyle.get_font("", 10, "bold"),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.SECONDARY).pack(anchor=tk.W)
                
                if meeting.get('location'):
                    tk.Label(info, text=f"📍 {meeting['location']}", font=ModernStyle.get_font("", 8),
                            bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY).pack(anchor=tk.W)
                
                tk.Label(info, text=f"Status: {meeting['status']}", font=ModernStyle.get_font("", 8),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY).pack(anchor=tk.W)
                
                # Buttons
                btn_frame = tk.Frame(mtg_frame, bg=ModernStyle.BACKGROUND)
                btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
                
                edit_btn = ModernStyle.create_button(btn_frame, "✎ Edit",
                                                    bg_color=ModernStyle.HOVER,
                                                    command=lambda m=meeting: self.edit_meeting(m),
                                                    font_size=9)
                edit_btn.pack(side=tk.LEFT, padx=2)
                
                delete_btn = ModernStyle.create_button(btn_frame, "🗑 Delete",
                                                      bg_color=ModernStyle.ACCENT,
                                                      command=lambda m=meeting: self.delete_meeting(m),
                                                      font_size=9)
                delete_btn.pack(side=tk.LEFT, padx=2)
        else:
            empty = tk.Frame(content_frame, bg=ModernStyle.CARD_BG)
            empty.pack(fill=tk.BOTH, expand=True, padx=15, pady=30)
            tk.Label(empty, text="No meetings scheduled for this date",
                    font=ModernStyle.get_font("", 10), bg=ModernStyle.CARD_BG,
                    fg=ModernStyle.TEXT_SECONDARY).pack()
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_add_visit_tab(self):
        """Create form to add a new visit (full-width)"""
        canvas = tk.Canvas(self.add_visit_tab, bg=ModernStyle.CARD_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.add_visit_tab, orient="vertical", command=canvas.yview)
        form_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        form_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Date display
        tk.Label(form_frame, text="Date", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(15, 2))
        date_display = tk.Label(form_frame, text=self.date_obj.strftime("%A, %B %d, %Y"),
                               font=ModernStyle.get_font("", 10), bg=ModernStyle.BACKGROUND,
                               fg=ModernStyle.TEXT_PRIMARY, relief=tk.FLAT, bd=0)
        date_display.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Visitor Name
        tk.Label(form_frame, text="Visitor Name *", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.visit_name = tk.Entry(form_frame, font=ModernStyle.get_font("", 9),
                                  bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
        self.visit_name.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Time
        tk.Label(form_frame, text="Time (HH:MM) *", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.visit_time = tk.Entry(form_frame, font=ModernStyle.get_font("", 9),
                                  bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
        self.visit_time.insert(0, "10:00")
        self.visit_time.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Duration
        tk.Label(form_frame, text="Duration (minutes)", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.visit_duration = tk.Entry(form_frame, font=ModernStyle.get_font("", 9),
                                      bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
        self.visit_duration.insert(0, "60")
        self.visit_duration.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Location
        tk.Label(form_frame, text="Location", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.visit_location = tk.Entry(form_frame, font=ModernStyle.get_font("", 9),
                                      bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
        self.visit_location.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=8)
        
        # Status
        tk.Label(form_frame, text="Status", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.visit_status = ttk.Combobox(form_frame, values=['Completed', 'Pending', 'Cancelled'],
                                        state='readonly')
        self.visit_status.set('Completed')
        self.visit_status.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=4)
        
        # Notes
        tk.Label(form_frame, text="Notes", font=ModernStyle.get_font("", 9, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, padx=15, pady=(0, 2))
        self.visit_notes = tk.Text(form_frame, font=ModernStyle.get_font("", 8),
                                  bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0, height=4)
        self.visit_notes.pack(fill=tk.X, padx=15, pady=(0, 15), ipady=6)
        
        # Add Visit button
        btn_frame = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        btn_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        save_btn = ModernStyle.create_button(btn_frame, "+ Add Visit", 
                                            bg_color=ModernStyle.SUCCESS,
                                            command=self.save_visit,
                                            font_size=11)
        save_btn.pack(side=tk.LEFT)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_view_visits_tab(self):
        """View all visits for this date"""
        visits = self.cm.get_visits_by_date(self.date_str)
        
        canvas = tk.Canvas(self.view_visits_tab, bg=ModernStyle.CARD_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.view_visits_tab, orient="vertical", command=canvas.yview)
        content_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        content_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=content_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        if visits:
            for visit in sorted(visits, key=lambda x: x['date_time']):
                visit_frame = tk.Frame(content_frame, bg=ModernStyle.BACKGROUND, relief=tk.RAISED, bd=1)
                visit_frame.pack(fill=tk.X, padx=15, pady=10)
                
                # Visit info
                info = tk.Frame(visit_frame, bg=ModernStyle.BACKGROUND)
                info.pack(fill=tk.X, padx=10, pady=10)
                
                time_visitor = f"⏰ {visit['date_time'].split(' ')[1]} - {visit['visitor_name']}"
                tk.Label(info, text=time_visitor, font=ModernStyle.get_font("", 10, "bold"),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.SECONDARY).pack(anchor=tk.W)
                
                if visit.get('location'):
                    tk.Label(info, text=f"📍 {visit['location']}", font=ModernStyle.get_font("", 8),
                            bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY).pack(anchor=tk.W)
                
                tk.Label(info, text=f"Status: {visit['status']}", font=ModernStyle.get_font("", 8),
                        bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_SECONDARY).pack(anchor=tk.W)
                
                # Buttons
                btn_frame = tk.Frame(visit_frame, bg=ModernStyle.BACKGROUND)
                btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
                
                edit_btn = ModernStyle.create_button(btn_frame, "✎ Edit",
                                                    bg_color=ModernStyle.HOVER,
                                                    command=lambda v=visit: self.edit_visit(v),
                                                    font_size=9)
                edit_btn.pack(side=tk.LEFT, padx=2)
                
                delete_btn = ModernStyle.create_button(btn_frame, "🗑 Delete",
                                                      bg_color=ModernStyle.ACCENT,
                                                      command=lambda v=visit: self.delete_visit(v),
                                                      font_size=9)
                delete_btn.pack(side=tk.LEFT, padx=2)
        else:
            empty = tk.Frame(content_frame, bg=ModernStyle.CARD_BG)
            empty.pack(fill=tk.BOTH, expand=True, padx=15, pady=30)
            tk.Label(empty, text="No visits scheduled for this date",
                    font=ModernStyle.get_font("", 10), bg=ModernStyle.CARD_BG,
                    fg=ModernStyle.TEXT_SECONDARY).pack()
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def save_meeting(self):
        """Save a new meeting"""
        title = self.meeting_title.get().strip()
        time = self.meeting_time.get().strip()
        duration = self.meeting_duration.get().strip() or "60"
        location = self.meeting_location.get().strip()
        status = self.meeting_status.get()
        notes = self.meeting_notes.get("1.0", tk.END).strip()
        
        if not title or not time:
            messagebox.showerror("Error", "Meeting title and time are required")
            return
        
        try:
            datetime.strptime(time, "%H:%M")
        except ValueError:
            messagebox.showerror("Error", "Invalid time format. Use HH:MM")
            return
        
        date_time = f"{self.date_str} {time}"
        self.cm.add_meeting(
            title=title,
            date_time=date_time,
            duration=duration,
            location=location,
            notes=notes,
            status=status
        )
        
        messagebox.showinfo("Success", "✅ Meeting added successfully!")
        self.meeting_title.delete(0, tk.END)
        self.meeting_notes.delete("1.0", tk.END)
    
    def save_visit(self):
        """Save a new visit"""
        visitor_name = self.visit_name.get().strip()
        time = self.visit_time.get().strip()
        duration = self.visit_duration.get().strip() or "60"
        location = self.visit_location.get().strip()
        status = self.visit_status.get()
        notes = self.visit_notes.get("1.0", tk.END).strip()
        
        if not visitor_name or not time:
            messagebox.showerror("Error", "Visitor name and time are required")
            return
        
        try:
            datetime.strptime(time, "%H:%M")
        except ValueError:
            messagebox.showerror("Error", "Invalid time format. Use HH:MM")
            return
        
        date_time = f"{self.date_str} {time}"
        self.cm.add_visit(
            visitor_name=visitor_name,
            date_time=date_time,
            duration=duration,
            location=location,
            notes=notes,
            status=status
        )
        
        messagebox.showinfo("Success", "✅ Visit added successfully!")
        self.visit_name.delete(0, tk.END)
        self.visit_notes.delete("1.0", tk.END)
    
    def edit_meeting(self, meeting):
        """Edit an existing meeting"""
        dialog = MeetingDialog(self, self.date_obj, self.cm, meeting)
        self.wait_window(dialog)
        if dialog.result:
            self.cm.delete_meeting(meeting['id'])
            date_time = f"{self.date_str} {dialog.result['time']}"
            self.cm.add_meeting(
                title=dialog.result['title'],
                date_time=date_time,
                duration=dialog.result['duration'],
                location=dialog.result['location'],
                notes=dialog.result['notes'],
                status=dialog.result['status'],
                transcript=dialog.result['transcript'],
                minutes_items=dialog.result['minutes_items']
            )
            messagebox.showinfo("Success", "✅ Meeting updated!")
    
    def edit_visit(self, visit):
        """Edit an existing visit"""
        dialog = VisitsDialog(self, self.date_obj, self.cm, visit)
        self.wait_window(dialog)
        if dialog.result:
            self.cm.delete_visit(visit['id'])
            date_time = f"{self.date_str} {dialog.result['time']}"
            self.cm.add_visit(
                visitor_name=dialog.result['visitor_name'],
                date_time=date_time,
                duration=dialog.result['duration'],
                location=dialog.result['location'],
                notes=dialog.result['notes'],
                status=dialog.result['status']
            )
            messagebox.showinfo("Success", "✅ Visit updated!")
    
    def delete_meeting(self, meeting):
        """Delete a meeting"""
        if messagebox.askyesno("Confirm", f"Delete meeting '{meeting['title']}'?"):
            self.cm.delete_meeting(meeting['id'])
            messagebox.showinfo("Success", "✅ Meeting deleted!")
    
    def delete_visit(self, visit, on_delete_callback=None):
        """Delete a visit"""
        company_name = visit.get('company_name', visit.get('visitor_name', 'Unknown'))
        if messagebox.askyesno("Confirm", f"Delete visit to {company_name}?"):
            self.cm.delete_visit(visit['id'])
            messagebox.showinfo("Success", "✅ Visit deleted!")
            if on_delete_callback:
                on_delete_callback()



    """Professional dialog for adding/editing visits"""
    def __init__(self, parent, date_obj, cm=None, visit=None):
        super().__init__(parent)
        self.title("Add Visit" if not visit else "Edit Visit")
        self.geometry("800x600")
        self.resizable(True, True)
        self.result = None
        self.cm = cm
        self.date_obj = date_obj
        
        # Center dialog on screen
        self.transient(parent)
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        dialog_width = 800
        dialog_height = 600
        x = (screen_width - dialog_width) // 2
        y = (screen_height - dialog_height) // 2
        self.geometry(f"+{x}+{y}")
        
        # Professional styling
        self.configure(bg=ModernStyle.BACKGROUND)
        
        # Create main container
        main_frame = tk.Frame(self, bg=ModernStyle.CARD_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Professional Header
        header = tk.Frame(main_frame, bg=ModernStyle.SECONDARY, height=65)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title_text = "Add New Visit" if not visit else "Edit Visit Details"
        title_label = tk.Label(header, text=title_text, 
                              font=ModernStyle.get_font("", 16, "bold"),
                              bg=ModernStyle.SECONDARY, fg="white")
        title_label.pack(side=tk.LEFT, padx=25, pady=18)
        
        # Create scrollable form container
        canvas_frame = tk.Frame(main_frame, bg=ModernStyle.CARD_BG)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        canvas = tk.Canvas(canvas_frame, bg=ModernStyle.CARD_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
        form_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        form_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=form_frame, anchor="n")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Create form container
        inner_form_frame = tk.Frame(form_frame, bg=ModernStyle.CARD_BG)
        inner_form_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        centered_column = tk.Frame(inner_form_frame, bg=ModernStyle.CARD_BG, width=500)
        centered_column.pack(anchor=tk.CENTER, padx=0, pady=0, fill=tk.BOTH, expand=True)
        
        content_frame = centered_column
        
        # Date display
        date_label = tk.Label(content_frame, text=f"📅 {date_obj.strftime('%A, %B %d, %Y')}",
                             font=ModernStyle.get_font("", 13, "bold"),
                             bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY)
        date_label.pack(fill=tk.X, pady=(0, 20))
        
        # Visitor Name
        tk.Label(content_frame, text="Visitor Name", 
                font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, pady=(10, 4))
        
        self.visitor_entry = tk.Entry(content_frame, font=ModernStyle.get_font("", 10),
                                      bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                                      relief=tk.FLAT, bd=0)
        self.visitor_entry.pack(fill=tk.X, padx=10, pady=(0, 12), ipady=8)
        
        if visit:
            self.visitor_entry.insert(0, visit.get('visitor_name', ''))
        
        # Time
        tk.Label(content_frame, text="Time (HH:MM)", 
                font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, pady=(10, 4))
        
        self.time_entry = tk.Entry(content_frame, font=ModernStyle.get_font("", 10),
                                   bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                                   relief=tk.FLAT, bd=0)
        self.time_entry.pack(fill=tk.X, padx=10, pady=(0, 12), ipady=8)
        
        if visit:
            time_part = visit.get('date_time', '').split(' ')[1] if ' ' in visit.get('date_time', '') else ''
            self.time_entry.insert(0, time_part)
        else:
            self.time_entry.insert(0, datetime.now().strftime("%H:%M"))
        
        # Duration
        tk.Label(content_frame, text="Duration (minutes)", 
                font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, pady=(10, 4))
        
        self.duration_entry = tk.Entry(content_frame, font=ModernStyle.get_font("", 10),
                                       bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                                       relief=tk.FLAT, bd=0)
        self.duration_entry.pack(fill=tk.X, padx=10, pady=(0, 12), ipady=8)
        
        if visit:
            self.duration_entry.insert(0, str(visit.get('duration', 60)))
        else:
            self.duration_entry.insert(0, "60")
        
        # Location
        tk.Label(content_frame, text="Location", 
                font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, pady=(10, 4))
        
        self.location_entry = tk.Entry(content_frame, font=ModernStyle.get_font("", 10),
                                       bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                                       relief=tk.FLAT, bd=0)
        self.location_entry.pack(fill=tk.X, padx=10, pady=(0, 12), ipady=8)
        
        if visit:
            self.location_entry.insert(0, visit.get('location', ''))
        
        # Status
        tk.Label(content_frame, text="Status", 
                font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, pady=(10, 4))
        
        self.status_var = tk.StringVar(value=visit.get('status', 'Completed') if visit else 'Completed')
        status_combo = ttk.Combobox(content_frame, textvariable=self.status_var,
                                   values=['Completed', 'Pending', 'Cancelled'], 
                                   state='readonly', width=30)
        status_combo.pack(fill=tk.X, padx=10, pady=(0, 12), ipady=6)
        
        # Notes
        tk.Label(content_frame, text="Notes", 
                font=ModernStyle.get_font("", 10, "bold"),
                bg=ModernStyle.CARD_BG, fg=ModernStyle.PRIMARY).pack(fill=tk.X, pady=(10, 4))
        
        self.notes_text = tk.Text(content_frame, font=ModernStyle.get_font("", 9),
                                 bg=ModernStyle.BACKGROUND, fg=ModernStyle.TEXT_PRIMARY,
                                 relief=tk.FLAT, bd=0, height=5, wrap=tk.WORD)
        self.notes_text.pack(fill=tk.X, padx=10, pady=(0, 20), ipady=8)
        
        if visit:
            self.notes_text.insert("1.0", visit.get('notes', ''))
        
        # Buttons
        button_frame = tk.Frame(content_frame, bg=ModernStyle.CARD_BG)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        save_btn = ModernStyle.create_button(button_frame, "Save",
                                            bg_color=ModernStyle.SUCCESS,
                                            command=self.save,
                                            font_size=11)
        save_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = ModernStyle.create_button(button_frame, "Cancel",
                                              bg_color=ModernStyle.BORDER,
                                              fg_color=ModernStyle.TEXT_PRIMARY,
                                              command=self.cancel,
                                              font_size=11)
        cancel_btn.pack(side=tk.LEFT, padx=5)
    
    def save(self):
        """Save visit data"""
        visitor_name = self.visitor_entry.get().strip()
        time = self.time_entry.get().strip()
        duration = self.duration_entry.get().strip() or "60"
        location = self.location_entry.get().strip()
        status = self.status_var.get()
        notes = self.notes_text.get("1.0", tk.END).strip()
        
        # Validation
        if not visitor_name:
            messagebox.showerror("Error", "Please enter visitor name")
            return
        
        if not time:
            messagebox.showerror("Error", "Please enter a time")
            return
        
        try:
            datetime.strptime(time, "%H:%M")
        except ValueError:
            messagebox.showerror("Error", "Invalid time format. Use HH:MM")
            return
        
        try:
            int(duration)
        except ValueError:
            messagebox.showerror("Error", "Duration must be a number")
            return
        
        self.result = {
            'visitor_name': visitor_name,
            'time': time,
            'duration': duration,
            'location': location,
            'status': status,
            'notes': notes
        }
        
        self.destroy()
    
    def cancel(self):
        """Cancel dialog"""
        self.result = None
        self.destroy()


class CalendarGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calendar Manager - Professional Schedule")
        
        # Set window icon
        try:
            # Try to find icon in src folder or bundled location
            icon_paths = [
                os.path.join(os.path.dirname(__file__), 'icon.ico'),
                os.path.join(os.path.dirname(__file__), '..', 'src', 'icon.ico'),
                'icon.ico'
            ]
            for icon_path in icon_paths:
                if os.path.exists(icon_path):
                    self.root.iconbitmap(icon_path)
                    break
        except Exception:
            pass  # If icon doesn't exist, just skip - window will use default icon
        
        # Get screen dimensions and calculate responsive window size
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Calculate window size as 85% of screen size, with reasonable min/max
        # Target 85% of screen while maintaining good aspect ratio
        max_width = min(1600, int(screen_width * 0.85))
        max_height = min(1000, int(screen_height * 0.85))
        
        # Ensure minimum usable size
        window_width = max(1200, max_width)
        window_height = max(700, max_height)
        
        # Clamp to calculated maximums
        window_width = min(window_width, max_width)
        window_height = min(window_height, max_height)
        
        # Set initial window size
        self.root.geometry(f"{window_width}x{window_height}")
        
        # Center window on screen
        self.root.update_idletasks()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        # Set responsive minimum size (60% of calculated window)
        min_width = max(1000, int(window_width * 0.7))
        min_height = max(600, int(window_height * 0.7))
        self.root.minsize(min_width, min_height)
        self.root.resizable(True, True)
        
        # Set color scheme
        self.root.configure(bg=ModernStyle.BACKGROUND)
        
        self.cm = CalendarManager()
        self.current_date = datetime.now()
        
        # Create UI
        self.create_widgets()
        self.cm.meetings = self.cm.load_meetings()
        self.refresh_calendar()
        
    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Define colors
        style.configure('Header.TLabel', background=self.bg_color, font=('Arial', 16, 'bold'), foreground='white')
        style.configure('TLabel', background=self.bg_color, font=('Arial', 10), foreground='white')
        style.configure('TButton', font=('Arial', 9))
        
    def create_widgets(self):
        """Create the main UI layout"""
        # Top header with modern styling
        header = tk.Frame(self.root, bg=ModernStyle.PRIMARY, height=75)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)
        
        # Header content
        header_content = tk.Frame(header, bg=ModernStyle.PRIMARY)
        header_content.pack(fill=tk.BOTH, expand=True, padx=30, pady=18)
        
        # Title with branding
        title_label = tk.Label(header_content, text="📅 Calendar Manager",
                              font=ModernStyle.get_font("", 24, "bold"),
                              bg=ModernStyle.PRIMARY, fg="white")
        title_label.pack(side=tk.LEFT, anchor=tk.W)
        
        subtitle_label = tk.Label(header_content, text="Professional Meeting & Task Tracker",
                                 font=ModernStyle.get_font("", 9),
                                 bg=ModernStyle.PRIMARY, fg="#cbd5e1")
        subtitle_label.pack(side=tk.LEFT, anchor=tk.W, padx=(12, 0), pady=(8, 0))
        
        # Month navigation on right
        nav_frame = tk.Frame(header_content, bg=ModernStyle.PRIMARY)
        nav_frame.pack(side=tk.RIGHT, anchor=tk.E)
        
        prev_btn = ModernStyle.create_button(nav_frame, "◀",
                                            bg_color=ModernStyle.SECONDARY,
                                            command=lambda: self.change_month(-1),
                                            font_size=12)
        prev_btn.pack(side=tk.LEFT, padx=6)
        
        self.month_label = tk.Label(nav_frame, text="",
                                   font=ModernStyle.get_font("", 13, "bold"),
                                   bg=ModernStyle.PRIMARY, fg="white", width=22)
        self.month_label.pack(side=tk.LEFT, padx=12)
        
        next_btn = ModernStyle.create_button(nav_frame, "▶",
                                            bg_color=ModernStyle.SECONDARY,
                                            command=lambda: self.change_month(1),
                                            font_size=12)
        next_btn.pack(side=tk.LEFT, padx=6)
        
        today_btn = ModernStyle.create_button(nav_frame, "Today",
                                             bg_color=ModernStyle.TODAY,
                                             command=self.select_today,
                                             font_size=10)
        today_btn.pack(side=tk.LEFT, padx=6)
        
        # Export buttons
        export_meetings_btn = ModernStyle.create_button(nav_frame, "📊 Export Meetings",
                                                       bg_color=ModernStyle.SECONDARY,
                                                       command=self.export_meetings,
                                                       font_size=10)
        export_meetings_btn.pack(side=tk.LEFT, padx=6)
        
        export_visits_btn = ModernStyle.create_button(nav_frame, "👥 Export Visits",
                                                     bg_color=ModernStyle.ACCENT,
                                                     command=self.export_visits,
                                                     font_size=10)
        export_visits_btn.pack(side=tk.LEFT, padx=6)
        
        # Main content area
        content = tk.Frame(self.root, bg=ModernStyle.BACKGROUND)
        content.pack(fill=tk.BOTH, expand=True, padx=25, pady=20)
        
        # Calendar container with modern card styling
        calendar_bg = tk.Frame(content, bg=ModernStyle.CARD_BG, relief=tk.FLAT, bd=0)
        calendar_bg.pack(fill=tk.BOTH, expand=True)
        
        # Weekday headers with professional styling
        weekdays_frame = tk.Frame(calendar_bg, bg=ModernStyle.PRIMARY, height=50)
        weekdays_frame.pack(fill=tk.X, padx=12, pady=(12, 6))
        weekdays_frame.pack_propagate(False)
        
        weekdays = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']
        for i, day in enumerate(weekdays):
            is_weekend = i == 5 or i == 6  # Saturday and Sunday
            day_label = tk.Label(weekdays_frame, text=day,
                                font=ModernStyle.get_font("", 10, "bold"),
                                bg=ModernStyle.PRIMARY, 
                                fg=ModernStyle.ACCENT if is_weekend else "white",
                                padx=10, pady=14)
            day_label.pack(side=tk.LEFT, expand=True, fill=tk.X)
        
        # Calendar grid with scrollbar
        calendar_scroll_frame = tk.Frame(calendar_bg, bg=ModernStyle.CARD_BG)
        calendar_scroll_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=(6, 12))
        
        # Create canvas and scrollbar for calendar grid
        calendar_canvas = tk.Canvas(calendar_scroll_frame, bg=ModernStyle.CARD_BG, 
                                   highlightthickness=0, relief=tk.FLAT)
        calendar_scrollbar = ttk.Scrollbar(calendar_scroll_frame, orient="vertical", 
                                          command=calendar_canvas.yview)
        
        self.cal_frame = tk.Frame(calendar_canvas, bg=ModernStyle.CARD_BG)
        self.cal_frame.bind("<Configure>", 
                           lambda e: calendar_canvas.configure(scrollregion=calendar_canvas.bbox("all")))
        
        calendar_canvas.create_window((0, 0), window=self.cal_frame, anchor="nw")
        calendar_canvas.configure(yscrollcommand=calendar_scrollbar.set)
        
        calendar_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        calendar_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Enable mousewheel scrolling
        self.enable_mousewheel(calendar_canvas)
        
        self.date_buttons = {}
        
        # Status bar at bottom
        status_bar = tk.Frame(self.root, bg=ModernStyle.PRIMARY, height=50)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        status_bar.pack_propagate(False)
        
        status_content = tk.Frame(status_bar, bg=ModernStyle.PRIMARY)
        status_content.pack(fill=tk.BOTH, expand=True, padx=30, pady=12)
        
        self.status_label = tk.Label(status_content, text="",
                                    font=ModernStyle.get_font("", 9),
                                    bg=ModernStyle.PRIMARY, fg="white")
        self.status_label.pack(side=tk.LEFT)
        
    def refresh_calendar(self):
        """Refresh calendar display with clean, minimal design"""
        # Clear previous calendar dates
        for widget in self.cal_frame.winfo_children():
            widget.destroy()
        
        self.date_buttons = {}
        
        # Update month label
        month_name = self.current_date.strftime("%B")
        year = self.current_date.year
        self.month_label.config(text=f"{month_name} {year}")
        
        # Update status bar
        total_meetings = len(self.cm.meetings)
        total_visits = len(self.cm.visits)
        today_meetings = len([m for m in self.cm.meetings 
                             if m['date_time'].startswith(datetime.now().strftime("%Y-%m-%d"))])
        today_visits = len([v for v in self.cm.visits 
                           if v['date_time'].startswith(datetime.now().strftime("%Y-%m-%d"))])
        self.status_label.config(
            text=f"📊 Meetings: {total_meetings}  |  👥 Visits: {total_visits}  |  📌 Today: {today_meetings} meetings, {today_visits} visits  |  📅 {datetime.now().strftime('%A, %B %d, %Y')}"
        )
        
        # Get calendar for current month
        month = self.current_date.month
        year = self.current_date.year
        # monthcalendar returns weeks starting with Monday
        days_matrix = cal_module.monthcalendar(year, month)
        
        # Configure flexible grid dimensions
        for i in range(6):  # Max 6 weeks in a month
            self.cal_frame.grid_rowconfigure(i, minsize=100, weight=1)
        for i in range(7):  # 7 days per week
            self.cal_frame.grid_columnconfigure(i, weight=1)
        
        # Create date cells with clean design
        row = 0
        today = datetime.now().date()
        
        for week_idx, week in enumerate(days_matrix):
            # Use week as-is since monthcalendar returns Monday-first arrays
            
            for col, day in enumerate(week):
                if day == 0:
                    # Empty cell for padding
                    empty_cell = tk.Frame(self.cal_frame, bg=ModernStyle.BACKGROUND, relief=tk.FLAT)
                    empty_cell.grid(row=row, column=col, sticky='nsew', padx=3, pady=3)
                else:
                    # Determine which month this day belongs to
                    date_month = month
                    date_year = year
                    
                    # Date cell - create proper datetime for actual date
                    date_obj = datetime(date_year, date_month, day).date()
                    date_str = date_obj.strftime("%Y-%m-%d")
                    
                    # Check if has meetings and visits
                    meetings = [m for m in self.cm.meetings if m['date_time'].startswith(date_str)]
                    visits = self.cm.get_visits_by_date(date_str)
                    
                    # Determine cell background
                    is_today = date_obj == today
                    is_weekend = col == 5 or col == 6  # Saturday (col 5) or Sunday (col 6) in Monday-first layout
                    
                    if is_today:
                        cell_bg = ModernStyle.TODAY  # Orange for today
                        border_color = ModernStyle.ACCENT
                        border_width = 3
                    elif meetings or visits:
                        cell_bg = ModernStyle.CARD_BG
                        border_color = ModernStyle.BORDER
                        border_width = 1
                    else:
                        cell_bg = ModernStyle.CARD_BG
                        border_color = ModernStyle.BORDER
                        border_width = 1
                    
                    # Create main date frame
                    date_frame = tk.Frame(self.cal_frame, bg=cell_bg, relief=tk.SOLID, 
                                         bd=border_width, highlightthickness=0)
                    date_frame.grid(row=row, column=col, sticky='nsew', padx=3, pady=3)
                    
                    # Date number - large and prominent
                    day_text_color = "white" if is_today else ModernStyle.TEXT_PRIMARY
                    day_btn = tk.Button(date_frame, text=str(day),
                                       font=ModernStyle.get_font("", 13, "bold"),
                                       bg=cell_bg, fg=day_text_color,
                                       border=0, relief=tk.FLAT,
                                       cursor="hand2", activebackground=cell_bg,
                                       activeforeground=day_text_color,
                                       command=lambda d=date_obj: self.show_meetings(d),
                                       padx=0, pady=0, height=1)
                    day_btn.pack(fill=tk.X, padx=8, pady=(6, 4))
                    
                    # Events container - simple colored bars
                    events_frame = tk.Frame(date_frame, bg=cell_bg)
                    events_frame.pack(fill=tk.BOTH, expand=True, padx=6, pady=(2, 6))
                    
                    # Show meetings as colored bars
                    for meeting in meetings[:2]:  # Show max 2 events
                        meeting_bar = tk.Frame(events_frame, bg=ModernStyle.SECONDARY, height=18, relief=tk.FLAT)
                        meeting_bar.pack(fill=tk.X, pady=2, ipady=1)
                        meeting_bar.pack_propagate(False)
                        
                        meeting_label = tk.Label(meeting_bar, text="📌 " + meeting['title'][:12],
                                               font=ModernStyle.get_font("", 7),
                                               bg=ModernStyle.SECONDARY, fg="white",
                                               justify=tk.LEFT, wraplength=70)
                        meeting_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=3, pady=1)
                    
                    # Show visits as colored bars
                    for visit in visits[:2]:  # Show max 2 events
                        visit_name = visit.get('company_name') or visit.get('visitor_name') or 'Visit'
                        visit_bar = tk.Frame(events_frame, bg="#8b5cf6", height=18, relief=tk.FLAT)
                        visit_bar.pack(fill=tk.X, pady=2, ipady=1)
                        visit_bar.pack_propagate(False)
                        
                        visit_label = tk.Label(visit_bar, text="👥 " + str(visit_name)[:12],
                                             font=ModernStyle.get_font("", 7),
                                             bg="#8b5cf6", fg="white",
                                             justify=tk.LEFT, wraplength=70)
                        visit_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=3, pady=1)
                    
                    # Show indicator if more events exist
                    total_events = len(meetings) + len(visits)
                    if total_events > 4:
                        more_label = tk.Label(events_frame, text=f"+{total_events - 4} more",
                                            font=ModernStyle.get_font("", 6),
                                            bg=cell_bg, fg=ModernStyle.TEXT_SECONDARY)
                        more_label.pack(fill=tk.X, padx=3)
                    
                    self.date_buttons[date_str] = date_frame
            row += 1
    
    def change_month(self, delta):
        """Change calendar month"""
        if self.current_date.month == 1 and delta == -1:
            self.current_date = self.current_date.replace(year=self.current_date.year - 1, month=12)
        elif self.current_date.month == 12 and delta == 1:
            self.current_date = self.current_date.replace(year=self.current_date.year + 1, month=1)
        else:
            self.current_date = self.current_date.replace(month=self.current_date.month + delta)
        
        self.refresh_calendar()
    
    def select_today(self):
        """Jump to today's date"""
        self.current_date = datetime.now()
        self.refresh_calendar()
    
    def show_meetings(self, date_obj):
        """Show tabbed dialog to add meeting or visit"""
        dialog = AddItemDialog(self.root, date_obj, self.cm, parent_gui=self)
        self.root.wait_window(dialog)
        self.refresh_calendar()
    
    def add_meeting_dialog(self, date_obj):
        """Show dialog to add a meeting"""
        dialog = MeetingDialog(self.root, date_obj, self.cm)
        self.root.wait_window(dialog)
        
        if dialog.result:
            date_str = date_obj.strftime("%Y-%m-%d")
            time_str = dialog.result['time']
            date_time = f"{date_str} {time_str}"
            
            self.cm.add_meeting(
                title=dialog.result['title'],
                date_time=date_time,
                attendees=dialog.result['attendees'],
                location=dialog.result['location'],
                issue_discussed=dialog.result['issue_discussed'],
                corrective_action=dialog.result['corrective_action'],
                responsible_person=dialog.result['responsible_person'],
                note_who=dialog.result['note_who'],
                note_when=dialog.result['note_when'],
                status=dialog.result['status'],
                transcript=dialog.result['transcript'],
                minutes_items=dialog.result['minutes_items']
            )
            
            messagebox.showinfo("Success", "✅ Meeting added successfully!")
            self.refresh_calendar()
    
    def edit_meeting_dialog(self, date_obj, meeting, on_save_callback=None):
        """Show dialog to edit a meeting"""
        dialog = MeetingDialog(self.root, date_obj, self.cm, meeting, on_save_callback)
        self.root.wait_window(dialog)
        
        if dialog.result:
            # Delete old and add new
            self.cm.delete_meeting(meeting['id'])
            
            date_str = date_obj.strftime("%Y-%m-%d")
            time_str = dialog.result['time']
            date_time = f"{date_str} {time_str}"
            
            self.cm.add_meeting(
                title=dialog.result['title'],
                date_time=date_time,
                attendees=dialog.result['attendees'],
                location=dialog.result['location'],
                issue_discussed=dialog.result['issue_discussed'],
                corrective_action=dialog.result['corrective_action'],
                responsible_person=dialog.result['responsible_person'],
                note_who=dialog.result['note_who'],
                note_when=dialog.result['note_when'],
                status=dialog.result['status'],
                transcript=dialog.result['transcript'],
                minutes_items=dialog.result['minutes_items']
            )
            
            messagebox.showinfo("Success", "✅ Meeting updated successfully!")
            
            # Call callback to refresh the View tab immediately if provided
            if on_save_callback:
                on_save_callback()
            else:
                self.refresh_calendar()
    
    def delete_meeting(self, meeting, on_delete_callback=None):
        """Delete a meeting"""
        if messagebox.askyesno("Confirm", f"Delete '{meeting['title']}'?"):
            self.cm.delete_meeting(meeting['id'])
            messagebox.showinfo("Success", "✅ Meeting deleted!")
            # Call callback to refresh the View tab immediately if provided
            if on_delete_callback:
                on_delete_callback()
            else:
                self.refresh_calendar()
    
    def add_visit_dialog(self, date_obj):
        """Show dialog to add a visit"""
        dialog = VisitsDialog(self.root, date_obj, self.cm)
        self.root.wait_window(dialog)
        
        if dialog.result:
            date_str = date_obj.strftime("%Y-%m-%d")
            time_str = dialog.result['visit_time']
            date_time = f"{date_str} {time_str}"
            
            self.cm.add_visit(
                company_name=dialog.result['company_name'],
                area_manager=dialog.result['area_manager'],
                branch_location=dialog.result['branch_location'],
                date_time=date_time,
                purpose=dialog.result['purpose'],
                remark=dialog.result['remark'],
                followup_dates=dialog.result['followup_dates']
            )
            
            messagebox.showinfo("Success", "✅ Visit added successfully!")
            self.refresh_calendar()
    
    def edit_visit_dialog(self, date_obj, visit, on_save_callback=None):
        """Show dialog to edit a visit"""
        dialog = VisitsDialog(self.root, date_obj, self.cm, visit, on_save_callback)
        self.root.wait_window(dialog)
        
        if dialog.result:
            # Delete old and add new
            self.cm.delete_visit(visit['id'])
            
            date_str = date_obj.strftime("%Y-%m-%d")
            time_str = dialog.result['visit_time']
            date_time = f"{date_str} {time_str}"
            
            self.cm.add_visit(
                company_name=dialog.result['company_name'],
                area_manager=dialog.result['area_manager'],
                branch_location=dialog.result['branch_location'],
                date_time=date_time,
                purpose=dialog.result['purpose'],
                remark=dialog.result['remark'],
                followup_dates=dialog.result['followup_dates']
            )
            
            messagebox.showinfo("Success", "✅ Visit updated successfully!")
            self.refresh_calendar()
    
    def delete_visit(self, visit, on_delete_callback=None):
        """Delete a visit"""
        company_name = visit.get('company_name', 'Unknown')
        if messagebox.askyesno("Confirm", f"Delete visit to {company_name}?"):
            self.cm.delete_visit(visit['id'])
            messagebox.showinfo("Success", "✅ Visit deleted!")
            # Call callback to refresh UI if provided
            if on_delete_callback:
                on_delete_callback()
            else:
                self.refresh_calendar()
    
    def export_meetings(self):
        """Export meetings to Excel file"""
        try:
            # Show date range dialog
            date_dialog = DateRangeDialog(self.root, "Select Date Range for Meetings Export")
            self.root.wait_window(date_dialog)
            
            if not date_dialog.result:
                return
            
            start_date = date_dialog.result['start_date']
            end_date = date_dialog.result['end_date']
            
            # Filter meetings by date range
            filtered_meetings = [m for m in self.cm.meetings 
                               if start_date <= datetime.strptime(m['date_time'].split(' ')[0], "%Y-%m-%d").date() <= end_date]
            
            if not filtered_meetings:
                messagebox.showinfo("Info", f"No meetings found between {start_date} and {end_date}")
                return
            
            from openpyxl import Workbook
            from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
            import tkinter.filedialog as filedialog
            
            # Ask user for file location
            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                initialfile=f"Meetings_Report_{start_date}_to_{end_date}.xlsx"
            )
            
            if not file_path:
                return
            
            # Create workbook
            wb = Workbook()
            ws = wb.active
            ws.title = "Meetings Report"
            
            # Title row
            title_cell = ws.merge_cells('A1:M1')
            ws['A1'] = f"Meetings Report: {start_date} to {end_date}"
            ws['A1'].font = Font(bold=True, size=14, color="ffffff")
            ws['A1'].fill = PatternFill(start_color="0f766e", end_color="0f766e", fill_type="solid")
            ws['A1'].alignment = Alignment(horizontal="center", vertical="center")
            ws.row_dimensions[1].height = 25
            
            # Header styling
            header_fill = PatternFill(start_color="0f766e", end_color="0f766e", fill_type="solid")
            header_font = Font(bold=True, color="ffffff", size=11)
            border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            
            # Headers
            headers = ["Title", "Date & Time", "Location / Company", "Attendees", "Status", "Issue Discussed", "Corrective Action", "Responsible Person", "Who", "When", "Transcript", "Link"]
            ws.append(headers)
            
            for cell in ws[2]:
                cell.fill = header_fill
                cell.font = header_font
                cell.border = border
                cell.alignment = Alignment(horizontal="center", vertical="center")
            
            ws.row_dimensions[2].height = 20
            
            # Add meetings data
            for meeting in sorted(filtered_meetings, key=lambda x: x['date_time']):
                date_time = meeting['date_time']
                date_part = date_time.split(' ')[0]
                time_part = date_time.split(' ')[1] if ' ' in date_time else ''
                
                # Convert all values to strings to avoid Excel conversion errors
                attendees = meeting.get('attendees', '')
                if isinstance(attendees, list):
                    attendees = ', '.join(attendees) if attendees else ''
                attendees = str(attendees)
                
                transcript = meeting.get('transcript', '')
                if isinstance(transcript, list):
                    transcript = ', '.join(transcript) if transcript else ''
                transcript = str(transcript)
                
                ws.append([
                    str(meeting.get('title', '')),
                    f"{date_part} {time_part}",
                    str(meeting.get('location', '')),
                    attendees,
                    str(meeting.get('status', '')),
                    str(meeting.get('issue_discussed', '')),
                    str(meeting.get('corrective_action', '')),
                    str(meeting.get('responsible_person', '')),
                    str(meeting.get('note_who', '')),
                    str(meeting.get('note_when', '')),
                    transcript,
                    ''  # Link column
                ])
            
                for cell in ws[ws.max_row]:
                    cell.border = border
                    cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
            
            # Adjust column widths
            ws.column_dimensions['A'].width = 20
            ws.column_dimensions['B'].width = 18
            ws.column_dimensions['C'].width = 14
            ws.column_dimensions['D'].width = 20
            ws.column_dimensions['E'].width = 12
            ws.column_dimensions['F'].width = 18
            ws.column_dimensions['G'].width = 18
            ws.column_dimensions['H'].width = 15
            ws.column_dimensions['I'].width = 12
            ws.column_dimensions['J'].width = 14
            ws.column_dimensions['K'].width = 20
            ws.column_dimensions['L'].width = 15
            
            # Save
            wb.save(file_path)
            messagebox.showinfo("Success", f"✅ {len(filtered_meetings)} meetings exported to:\n{file_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export meetings:\n{str(e)}")
    
    def export_visits(self):
        """Export visits to Excel file"""
        try:
            # Show date range dialog
            date_dialog = DateRangeDialog(self.root, "Select Date Range for Visits Export")
            self.root.wait_window(date_dialog)
            
            if not date_dialog.result:
                return
            
            start_date = date_dialog.result['start_date']
            end_date = date_dialog.result['end_date']
            
            # Filter visits by date range
            filtered_visits = [v for v in self.cm.visits 
                             if start_date <= datetime.strptime(v['date_time'].split(' ')[0], "%Y-%m-%d").date() <= end_date]
            
            if not filtered_visits:
                messagebox.showinfo("Info", f"No visits found between {start_date} and {end_date}")
                return
            
            from openpyxl import Workbook
            from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
            import tkinter.filedialog as filedialog
            
            # Ask user for file location
            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                initialfile=f"Visits_Report_{start_date}_to_{end_date}.xlsx"
            )
            
            if not file_path:
                return
            
            # Create workbook
            wb = Workbook()
            ws = wb.active
            ws.title = "Visits Report"
            
            # Title row
            title_cell = ws.merge_cells('A1:F1')
            ws['A1'] = f"Visits Report: {start_date} to {end_date}"
            ws['A1'].font = Font(bold=True, size=14, color="ffffff")
            ws['A1'].fill = PatternFill(start_color="16a34a", end_color="16a34a", fill_type="solid")
            ws['A1'].alignment = Alignment(horizontal="center", vertical="center")
            ws.row_dimensions[1].height = 25
            
            # Header styling
            header_fill = PatternFill(start_color="16a34a", end_color="16a34a", fill_type="solid")
            header_font = Font(bold=True, color="ffffff", size=11)
            border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            
            # Headers
            headers = ["Date", "Time", "Company Name", "Visiting Person", "Branch/Location", "Purpose of Visit"]
            ws.append(headers)
            
            for cell in ws[2]:
                cell.fill = header_fill
                cell.font = header_font
                cell.border = border
                cell.alignment = Alignment(horizontal="center", vertical="center")
            
            ws.row_dimensions[2].height = 20
            
            # Add visits data
            for idx, visit in enumerate(sorted(filtered_visits, key=lambda x: x['date_time']), 1):
                date_time = visit['date_time']
                date_part = date_time.split(' ')[0] if ' ' in date_time else date_time
                time_part = date_time.split(' ')[1] if ' ' in date_time else ''
                
                # Convert all values to strings to avoid Excel conversion errors
                purpose = visit.get('purpose', '')
                if isinstance(purpose, list):
                    purpose = ', '.join(purpose) if purpose else ''
                purpose = str(purpose)
                
                ws.append([
                    date_part,
                    time_part,
                    str(visit.get('company_name', '')),
                    str(visit.get('area_manager', '')),
                    str(visit.get('branch_location', '')),
                    purpose
                ])
            
                for cell in ws[ws.max_row]:
                    cell.border = border
                    cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
            
            # Adjust column widths
            ws.column_dimensions['A'].width = 12
            ws.column_dimensions['B'].width = 12
            ws.column_dimensions['C'].width = 20
            ws.column_dimensions['D'].width = 20
            ws.column_dimensions['E'].width = 18
            ws.column_dimensions['F'].width = 25
            
            # Save
            wb.save(file_path)
            messagebox.showinfo("Success", f"✅ {len(filtered_visits)} visits exported to:\n{file_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export visits:\n{str(e)}")
    
    def show_visits(self, date_obj):
        """Show tabbed dialog to add meeting or visit"""
        dialog = AddItemDialog(self.root, date_obj, self.cm, parent_gui=self)
        self.root.wait_window(dialog)
        self.refresh_calendar()


def main():
        
        # Header
        header = tk.Frame(window, bg=ModernStyle.SECONDARY, height=60)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        header_label = tk.Label(header, text=f"👥 Visits for {date_obj.strftime('%b %d, %Y')}",
                               font=ModernStyle.get_font("", 14, "bold"),
                               bg=ModernStyle.SECONDARY, fg="white")
        header_label.pack(side=tk.LEFT, padx=20, pady=15)
        
        # Add button
        add_btn = ModernStyle.create_button(header, "+ ADD",
                                           bg_color=ModernStyle.SUCCESS,
                                           command=lambda: (window.destroy(), self.add_visit_dialog(date_obj)),
                                           font_size=10)
        add_btn.pack(side=tk.RIGHT, padx=20, pady=12)
        
        # Content
        content_frame = tk.Frame(window, bg=ModernStyle.CARD_BG)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=18, pady=15)
        
        # Scrollable visits list
        canvas = tk.Canvas(content_frame, bg=ModernStyle.CARD_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=ModernStyle.CARD_BG)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Add visits
        for visit in sorted(visits, key=lambda x: x['date_time']):
            visit_frame = tk.Frame(scrollable_frame, bg=ModernStyle.BACKGROUND, relief=tk.FLAT, bd=0)
            visit_frame.pack(fill=tk.X, pady=10)
            
            # Visit header
            time_part = visit['date_time'].split(' ')[1]
            header_text = f"⏰ {time_part}  •  {visit['visitor_name']}"
            
            visit_header = tk.Label(visit_frame, text=header_text,
                                   font=ModernStyle.get_font("", 11, "bold"),
                                   bg=ModernStyle.SECONDARY, fg="white",
                                   padx=14, pady=11, justify=tk.LEFT, wraplength=540)
            visit_header.pack(fill=tk.X)
            
            # Visit details
            details_frame = tk.Frame(visit_frame, bg=ModernStyle.CARD_BG, relief=tk.FLAT, bd=0)
            details_frame.pack(fill=tk.X, padx=0, pady=0)
            
            details_inner = tk.Frame(details_frame, bg=ModernStyle.CARD_BG)
            details_inner.pack(fill=tk.X, padx=14, pady=11)
            
            if visit.get('location'):
                loc_label = tk.Label(details_inner, text=f"📍 {visit['location']}",
                                    font=ModernStyle.get_font("", 9),
                                    bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_PRIMARY,
                                    justify=tk.LEFT)
                loc_label.pack(anchor=tk.W, pady=2)
            
            if visit.get('duration'):
                dur_label = tk.Label(details_inner, text=f"⏱️ {visit['duration']} minutes",
                                    font=ModernStyle.get_font("", 9),
                                    bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_PRIMARY,
                                    justify=tk.LEFT)
                dur_label.pack(anchor=tk.W, pady=2)
            
            status_color = {
                'Completed': ModernStyle.SUCCESS,
                'Pending': ModernStyle.TODAY,
                'Cancelled': ModernStyle.ACCENT
            }.get(visit.get('status', 'Completed'), ModernStyle.TEXT_PRIMARY)
            
            status_label = tk.Label(details_inner, text=f"📊 Status: {visit['status']}",
                                   font=ModernStyle.get_font("", 9, "bold"),
                                   bg=ModernStyle.CARD_BG, fg=status_color,
                                   justify=tk.LEFT)
            status_label.pack(anchor=tk.W, pady=2)
            
            if visit.get('notes'):
                notes_label = tk.Label(details_inner, 
                                      text=f"📝 Notes:\n{visit['notes'][:150]}{'...' if len(visit['notes']) > 150 else ''}",
                                      font=ModernStyle.get_font("", 8),
                                      bg=ModernStyle.CARD_BG, fg=ModernStyle.TEXT_SECONDARY,
                                      justify=tk.LEFT, wraplength=450)
                notes_label.pack(anchor=tk.W, pady=3)
            
            # Action buttons
            btn_frame = tk.Frame(details_inner, bg=ModernStyle.CARD_BG)
            btn_frame.pack(fill=tk.X, pady=(8, 0))
            
            edit_btn = tk.Button(btn_frame, text="✎ Edit", bg=ModernStyle.HOVER, fg="white",
                                font=ModernStyle.get_font("", 8, "bold"), padx=10, pady=4,
                                relief=tk.FLAT, cursor="hand2",
                                command=lambda v=visit: self.edit_visit_dialog(date_obj, v))
            edit_btn.pack(side=tk.LEFT, padx=2)
            
            delete_btn = tk.Button(btn_frame, text="🗑 Delete", bg=ModernStyle.ACCENT, fg="white",
                                  font=ModernStyle.get_font("", 8, "bold"), padx=10, pady=4,
                                  relief=tk.FLAT, cursor="hand2",
                                  command=lambda v=visit: self.delete_visit(v))
            delete_btn.pack(side=tk.LEFT, padx=2)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)



def main():
    root = tk.Tk()
    app = CalendarGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
