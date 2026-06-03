import tkinter as tk
from tkinter import ttk, messagebox
import calendar
from datetime import datetime
import json
import os

class ModernBlackCalendarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pinnacle Calendar & Planner - Jet Black Pro")
        self.root.geometry("1000x680")
        
        # Color Palette: Premium High-Contrast Jet Black & Cyberpunk Neon
        self.colors = {
            "bg": "#08080A",           # Pure Jet Black background
            "card": "#121215",         # Ultra-dark charcoal for containers/cards
            "header": "#020203",       # Extreme black for the main branding header
            "text_light": "#E2E8F0",   # High-contrast crisp white/silver for labels
            "text_dark": "#475569",    # Dim gray for completed/secondary elements
            "primary": "#BB9AF7",      # Glowing Neon Violet
            "primary_hover": "#89DDFF",# Vivid Cyan
            "selected": "#7AA2F7",     # Vivid Electric Blue for active state
            "border": "#1E1E24",       # Subtle dark slate borders
            "urgent": "#FF5555",       # Cyberpunk Rose Red
            "important": "#FFB86C",    # Warm Pastel Orange/Gold
            "general": "#50FA7B",      # Radioactive Neon Green
            "white": "#FFFFFF"
        }
        
        self.root.configure(bg=self.colors["bg"])
        self.root.resizable(False, False)

        # File to store reminders persistently
        self.reminders_file = "reminders.json"
        self.reminders = self.load_reminders()

        # Date Tracking State
        self.current_date = datetime.now()
        self.current_year = self.current_date.year
        self.current_month = self.current_date.month
        self.selected_date_str = self.current_date.strftime("%Y-%m-%d")

        # Setup custom dark themes for standard TTK components
        self.setup_styles()
        
        # Build UI layout panels
        self.create_header()
        self.create_layout_panels()
        self.create_calendar_section()
        self.create_reminder_section()

        # Initialize background clock, dates, and active configurations
        self.update_clock()
        self.update_calendar_view()
        self.select_date(self.current_date.day)

    def load_reminders(self):
        """Loads persistent reminders from a local JSON file."""
        if os.path.exists(self.reminders_file):
            try:
                with open(self.reminders_file, 'r', encoding='utf-8') as file:
                    return json.load(file)
            except Exception:
                return {}
        return {}

    def save_reminders(self):
        """Saves current state list back to disk."""
        try:
            with open(self.reminders_file, 'w', encoding='utf-8') as file:
                json.dump(self.reminders, file, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"Failed saving data: {str(e)}")

    def setup_styles(self):
        """Configures pure dark styling for core Tkinter widgets."""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Base TTK layout setup
        self.style.configure('.', background=self.colors["bg"], foreground=self.colors["text_light"])
        
        # Styling comboboxes for pure Jet Black drop-downs
        self.style.configure('TCombobox', 
                             fieldbackground=self.colors['card'], 
                             background=self.colors['card'], 
                             foreground=self.colors['white'], 
                             arrowcolor=self.colors['primary'],
                             bordercolor=self.colors['border'],
                             font=('Segoe UI', 10))
        self.style.map('TCombobox', fieldbackground=[('readonly', self.colors['card'])], foreground=[('readonly', self.colors['white'])])

        # Style dropdown popup menu lists to prevent high-contrast default white popups
        self.root.option_add('*TCombobox*Listbox.background', self.colors['card'])
        self.root.option_add('*TCombobox*Listbox.foreground', self.colors['text_light'])
        self.root.option_add('*TCombobox*Listbox.selectBackground', self.colors['primary'])
        self.root.option_add('*TCombobox*Listbox.selectForeground', self.colors['bg'])

    def create_header(self):
        """Builds a beautiful premium black banner with a ticking live clock."""
        header_frame = tk.Frame(self.root, bg=self.colors["header"], height=75)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        # Brand Layout
        brand_container = tk.Frame(header_frame, bg=self.colors["header"])
        brand_container.pack(side="left", padx=25, fill="y")
        
        brand_logo = tk.Label(brand_container, text="✦", font=("Segoe UI", 20, "bold"), fg=self.colors["primary"], bg=self.colors["header"])
        brand_logo.pack(side="left", padx=(0, 10))
        
        brand_lbl = tk.Label(
            brand_container, 
            text="PINNACLE LABS", 
            fg=self.colors["white"], 
            bg=self.colors["header"], 
            font=("Segoe UI", 14, "bold")
        )
        brand_lbl.pack(side="left")

        sub_lbl = tk.Label(
            brand_container, 
            text=" |  Jet Black Smart Planner", 
            fg=self.colors["text_dark"], 
            bg=self.colors["header"], 
            font=("Segoe UI", 10)
        )
        sub_lbl.pack(side="left")

        # Live Digital Clock Pane (High contrast violet border)
        clock_container = tk.Frame(header_frame, bg=self.colors["card"], bd=1, relief="solid", highlightbackground=self.colors["border"])
        clock_container.pack(side="right", padx=25, pady=18)
        
        self.clock_lbl = tk.Label(
            clock_container, 
            text="00:00:00 AM", 
            fg=self.colors["primary_hover"], 
            bg=self.colors["card"], 
            font=("Consolas", 12, "bold"),
            padx=12,
            pady=2
        )
        self.clock_lbl.pack()

    def update_clock(self):
        """Keeps clock synced dynamically with actual computer time."""
        now_str = datetime.now().strftime("%I:%M:%S %p")
        self.clock_lbl.config(text=now_str)
        self.root.after(1000, self.update_clock)

    def create_layout_panels(self):
        """Splits workspace into left/right glass panels."""
        self.workspace = tk.Frame(self.root, bg=self.colors['bg'])
        self.workspace.pack(fill="both", expand=True, padx=25, pady=25)

        # Left Section: Calendar Area (Ultra dark Card)
        self.left_panel = tk.Frame(
            self.workspace, 
            bg=self.colors['card'], 
            highlightbackground=self.colors['border'], 
            highlightthickness=1
        )
        self.left_panel.pack(side="left", fill="both", expand=True, padx=(0, 15))

        # Right Section: Planner Area
        self.right_panel = tk.Frame(
            self.workspace, 
            bg=self.colors['card'], 
            highlightbackground=self.colors['border'], 
            highlightthickness=1, 
            width=390
        )
        self.right_panel.pack(side="right", fill="both", padx=(15, 0))
        self.right_panel.pack_propagate(False)

    def create_calendar_section(self):
        """Constructs modern black calendar navigators and layout grid."""
        nav_bar = tk.Frame(self.left_panel, bg=self.colors['header'], height=60, highlightbackground=self.colors['border'], highlightthickness=1)
        nav_bar.pack(fill="x", side="top")
        nav_bar.pack_propagate(False)

        # Flat navigation buttons
        self.prev_btn = tk.Button(
            nav_bar, text="  ◀  ", font=("Segoe UI", 11, "bold"), 
            bg=self.colors['card'], fg=self.colors['text_light'], 
            activebackground=self.colors['bg'], activeforeground=self.colors['primary'],
            relief="flat", cursor="hand2", padx=10, bd=0,
            command=self.prev_month
        )
        self.prev_btn.pack(side="left", padx=15, pady=12)
        self.prev_btn.bind("<Enter>", lambda e: self.prev_btn.config(bg=self.colors['border'], fg=self.colors['primary']))
        self.prev_btn.bind("<Leave>", lambda e: self.prev_btn.config(bg=self.colors['card'], fg=self.colors['text_light']))

        self.month_year_label = tk.Label(
            nav_bar, text="Month Year", font=("Segoe UI", 14, "bold"), 
            bg=self.colors['header'], fg=self.colors['white']
        )
        self.month_year_label.pack(side="left", fill="x", expand=True)

        self.next_btn = tk.Button(
            nav_bar, text="  ▶  ", font=("Segoe UI", 11, "bold"), 
            bg=self.colors['card'], fg=self.colors['text_light'], 
            activebackground=self.colors['bg'], activeforeground=self.colors['primary'],
            relief="flat", cursor="hand2", padx=10, bd=0,
            command=self.next_month
        )
        self.next_btn.pack(side="right", padx=15, pady=12)
        self.next_btn.bind("<Enter>", lambda e: self.next_btn.config(bg=self.colors['border'], fg=self.colors['primary']))
        self.next_btn.bind("<Leave>", lambda e: self.next_btn.config(bg=self.colors['card'], fg=self.colors['text_light']))

        # Setup grid layout space for calendar dates
        self.grid_frame = tk.Frame(self.left_panel, bg=self.colors['card'])
        self.grid_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Weekday headers
        weekdays = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]
        for col_idx, day_name in enumerate(weekdays):
            lbl = tk.Label(
                self.grid_frame, 
                text=day_name, 
                font=("Segoe UI", 9, "bold"), 
                fg=self.colors['text_dark'], 
                bg=self.colors['card']
            )
            lbl.grid(row=0, column=col_idx, sticky="nsew", pady=(0, 15))

        # Dynamically scale columns
        for i in range(7):
            self.grid_frame.columnconfigure(i, weight=1)
        for j in range(1, 7):
            self.grid_frame.rowconfigure(j, weight=1)

        # Populate buttons with hover listeners
        self.day_buttons = []
        for r in range(1, 7):
            button_row = []
            for c in range(7):
                btn = tk.Button(
                    self.grid_frame,
                    text="",
                    font=("Segoe UI", 11, "bold"),
                    relief="flat",
                    bg=self.colors['card'],
                    activebackground=self.colors['border'],
                    cursor="hand2",
                    bd=0,
                    highlightthickness=0,
                    fg=self.colors['text_light']
                )
                btn.grid(row=r, column=c, sticky="nsew", padx=4, pady=4)
                
                # Attach hover listeners
                btn.bind("<Enter>", lambda e, b=btn: self.on_hover_enter(b))
                btn.bind("<Leave>", lambda e, b=btn: self.on_hover_leave(b))
                
                button_row.append(btn)
            self.day_buttons.append(button_row)

    def create_reminder_section(self):
        """Constructs right sidebar scheduler panels, forms, and dropdown selectors."""
        # Top Header Date Banner (Sleek deep Indigo highlight)
        self.reminder_header = tk.Frame(self.right_panel, bg=self.colors['primary'], height=50)
        self.reminder_header.pack(fill="x")
        self.reminder_header.pack_propagate(False)

        self.reminder_title_lbl = tk.Label(
            self.reminder_header, 
            text="Selected Date", 
            font=("Segoe UI", 11, "bold"), 
            bg=self.colors['primary'], 
            fg=self.colors['header']
        )
        self.reminder_title_lbl.pack(pady=12, fill="both")

        # Container for Listbox
        list_container = tk.Frame(self.right_panel, bg=self.colors['card'])
        list_container.pack(fill="both", expand=True, padx=20, pady=(15, 10))

        tk.Label(
            list_container, 
            text="★ Reminders Scheduled:", 
            font=("Segoe UI", 10, "bold"), 
            bg=self.colors['card'], 
            fg=self.colors['white']
        ).pack(anchor="w", pady=(0, 6))

        # Premium Deep Black Listbox
        self.reminder_listbox = tk.Listbox(
            list_container, 
            font=("Segoe UI", 10, "bold"), 
            bd=1, 
            relief="solid", 
            highlightthickness=0,
            bg=self.colors['header'],
            fg=self.colors['text_light'],
            selectbackground=self.colors['border'],
            selectforeground=self.colors['primary_hover'],
            borderwidth=1,
            highlightcolor=self.colors['border']
        )
        self.reminder_listbox.pack(fill="both", expand=True, side="left")

        # Customized Dark Scrollbar
        scrollbar = tk.Scrollbar(list_container, orient="vertical", command=self.reminder_listbox.yview, bg=self.colors['header'])
        scrollbar.pack(fill="y", side="right")
        self.reminder_listbox.config(yscrollcommand=scrollbar.set)

        # Interactive Form Container (Flat dark box)
        form_frame = tk.Frame(self.right_panel, bg=self.colors['header'], bd=1, relief="solid", highlightbackground=self.colors['border'])
        form_frame.pack(fill="x", padx=20, pady=(5, 15))

        # Entry Description Field
        tk.Label(
            form_frame, 
            text="✏️ New Task Description:", 
            font=("Segoe UI", 9, "bold"), 
            bg=self.colors['header'], 
            fg=self.colors['text_light']
        ).pack(anchor="w", padx=15, pady=(10, 4))

        self.reminder_entry = tk.Entry(
            form_frame, 
            font=("Segoe UI", 11), 
            bd=0, 
            highlightbackground=self.colors['border'], 
            highlightthickness=1, 
            bg=self.colors['card'],
            fg=self.colors['white'],
            insertbackground=self.colors['white'] # White cursor
        )
        self.reminder_entry.pack(fill="x", padx=15, pady=(0, 8), ipady=5)
        self.reminder_entry.bind("<Return>", lambda event: self.add_reminder())
        
        # Premium Focus Border Transitions
        self.reminder_entry.bind("<FocusIn>", lambda e: self.reminder_entry.config(highlightbackground=self.colors['primary'], highlightcolor=self.colors['primary']))
        self.reminder_entry.bind("<FocusOut>", lambda e: self.reminder_entry.config(highlightbackground=self.colors['border'], highlightcolor=self.colors['border']))

        # Time Dropdowns (Hours, Minutes, AM/PM)
        time_container = tk.Frame(form_frame, bg=self.colors['header'])
        time_container.pack(fill="x", padx=15, pady=(0, 10))

        tk.Label(
            time_container, 
            text="🕒 Time:", 
            font=("Segoe UI", 9, "bold"), 
            fg=self.colors['text_light'], 
            bg=self.colors['header']
        ).pack(side="left", padx=(0, 8))

        # Hour Select Combobox
        hours_list = [f"{i:02d}" for i in range(1, 13)]
        self.hour_select = ttk.Combobox(time_container, values=hours_list, width=4, state="readonly")
        self.hour_select.set("10")
        self.hour_select.pack(side="left", padx=2)

        tk.Label(time_container, text=":", fg=self.colors['text_light'], bg=self.colors['header']).pack(side="left")

        # Minute Select Combobox
        mins_list = [f"{i:02d}" for i in range(0, 60)]
        self.min_select = ttk.Combobox(time_container, values=mins_list, width=4, state="readonly")
        self.min_select.set("00")
        self.min_select.pack(side="left", padx=2)

        # AM / PM select
        self.ampm_select = ttk.Combobox(time_container, values=["AM", "PM"], width=4, state="readonly")
        self.ampm_select.set("PM")
        self.ampm_select.pack(side="left", padx=6)

        # Priority Selection Container
        priority_frame = tk.Frame(form_frame, bg=self.colors['header'])
        priority_frame.pack(fill="x", padx=15, pady=(0, 10))

        tk.Label(
            priority_frame, 
            text="Priority:", 
            font=("Segoe UI", 9, "bold"), 
            fg=self.colors['text_light'], 
            bg=self.colors['header']
        ).pack(side="left", padx=(0, 8))

        self.priority_var = tk.StringVar(value="General")
        
        # Customized Interactive tk.Radiobuttons to support native color labels
        r1 = tk.Radiobutton(
            priority_frame, 
            text="Gen 🟢", 
            value="General", 
            variable=self.priority_var,
            font=("Segoe UI", 9, "bold"),
            bg=self.colors['header'],
            fg=self.colors['general'],
            activebackground=self.colors['header'],
            activeforeground=self.colors['general'],
            selectcolor=self.colors['card'],
            bd=0,
            cursor="hand2"
        )
        r1.pack(side="left", padx=5)
        
        r2 = tk.Radiobutton(
            priority_frame, 
            text="Imp 🟡", 
            value="Important", 
            variable=self.priority_var,
            font=("Segoe UI", 9, "bold"),
            bg=self.colors['header'],
            fg=self.colors['important'],
            activebackground=self.colors['header'],
            activeforeground=self.colors['important'],
            selectcolor=self.colors['card'],
            bd=0,
            cursor="hand2"
        )
        r2.pack(side="left", padx=5)
        
        r3 = tk.Radiobutton(
            priority_frame, 
            text="Urg 🔴", 
            value="Urgent", 
            variable=self.priority_var,
            font=("Segoe UI", 9, "bold"),
            bg=self.colors['header'],
            fg=self.colors['urgent'],
            activebackground=self.colors['header'],
            activeforeground=self.colors['urgent'],
            selectcolor=self.colors['card'],
            bd=0,
            cursor="hand2"
        )
        r3.pack(side="left", padx=5)

        # Action Execution Buttons
        btn_frame = tk.Frame(self.right_panel, bg=self.colors['card'])
        btn_frame.pack(fill="x", padx=20, pady=(0, 20))

        # Primary Save Button (Glowing electric Violet)
        self.add_btn_widget = tk.Button(
            btn_frame, 
            text="Save Task with Time", 
            font=("Segoe UI", 10, "bold"), 
            bg=self.colors['primary'], 
            fg=self.colors['header'], 
            relief="flat", 
            cursor="hand2", 
            pady=8,
            command=self.add_reminder
        )
        self.add_btn_widget.pack(fill="x", pady=(0, 8))
        self.add_btn_widget.bind("<Enter>", lambda e: self.add_btn_widget.config(bg=self.colors['primary_hover']))
        self.add_btn_widget.bind("<Leave>", lambda e: self.add_btn_widget.config(bg=self.colors['primary']))

        # Complete & Delete Bottom Control Frames
        sub_actions_frame = tk.Frame(btn_frame, bg=self.colors['card'])
        sub_actions_frame.pack(fill="x")

        # Mark Done (High Contrast Green inversion hover)
        self.done_btn_widget = tk.Button(
            sub_actions_frame, 
            text="✓ Mark Done", 
            font=("Segoe UI", 9, "bold"), 
            bg="#102518", 
            fg=self.colors['general'], 
            relief="flat", 
            cursor="hand2", 
            pady=6,
            command=self.toggle_complete_reminder
        )
        self.done_btn_widget.pack(side="left", fill="x", expand=True, padx=(0, 4))
        self.done_btn_widget.bind("<Enter>", lambda e: self.done_btn_widget.config(bg=self.colors['general'], fg=self.colors['header']))
        self.done_btn_widget.bind("<Leave>", lambda e: self.done_btn_widget.config(bg="#102518", fg=self.colors['general']))

        # Delete Selected (High Contrast Red inversion hover)
        self.del_btn_widget = tk.Button(
            sub_actions_frame, 
            text="✕ Delete", 
            font=("Segoe UI", 9, "bold"), 
            bg="#2E1116", 
            fg=self.colors['urgent'], 
            relief="flat", 
            cursor="hand2", 
            pady=6,
            command=self.delete_reminder
        )
        self.del_btn_widget.pack(side="right", fill="x", expand=True, padx=(4, 0))
        self.del_btn_widget.bind("<Enter>", lambda e: self.del_btn_widget.config(bg=self.colors['urgent'], fg=self.colors['header']))
        self.del_btn_widget.bind("<Leave>", lambda e: self.del_btn_widget.config(bg="#2E1116", fg=self.colors['urgent']))

    def update_calendar_view(self):
        """Builds dates grid layout, hiding unnecessary weeks and coloring priorities."""
        month_name = calendar.month_name[self.current_month]
        self.month_year_label.config(text=f"{month_name} {self.current_year}")

        cal = calendar.Calendar(firstweekday=6)
        month_days = cal.monthdayscalendar(self.current_year, self.current_month)

        for r in range(6):
            row_exists = r < len(month_days)

            for c in range(7):
                btn = self.day_buttons[r][c]
                
                if row_exists:
                    day_num = month_days[r][c]
                    btn.grid(row=r+1, column=c, sticky="nsew", padx=4, pady=4)
                else:
                    day_num = 0
                    btn.grid_forget()
                    continue

                btn.config(command=lambda: None)
                btn.day_value = day_num 

                if day_num == 0:
                    btn.config(text="", state="disabled", bg=self.colors['card'], relief="flat")
                else:
                    date_str = f"{self.current_year}-{self.current_month:02d}-{day_num:02d}"
                    btn.config(text=str(day_num), state="normal", bg=self.colors['card'], fg=self.colors['text_light'], relief="flat")
                    
                    # 1. Color highlights based on maximum priority level
                    if date_str in self.reminders and self.reminders[date_str]:
                        highest_priority = self.get_highest_priority(date_str)
                        if highest_priority == "Urgent":
                            btn.config(bg="#240D11", fg=self.colors['urgent'])       # Deep ruby neon edge
                        elif highest_priority == "Important":
                            btn.config(bg="#24190C", fg=self.colors['important'])    # Deep gold amber edge
                        else:
                            btn.config(bg="#0E2113", fg=self.colors['general'])      # Deep radioactive green edge
                    
                    # 2. Strong highlighted background on Selected Day
                    if date_str == self.selected_date_str:
                        btn.config(bg=self.colors['selected'], fg=self.colors['header'])

                    # Attach button trigger behavior
                    btn.config(command=lambda d=day_num: self.select_date(d))

    def get_highest_priority(self, date_str):
        """Scans date items to retrieve highest priority tag."""
        if date_str not in self.reminders:
            return None
        priorities = [task.get("priority", "General") for task in self.reminders[date_str]]
        if "Urgent" in priorities:
            return "Urgent"
        if "Important" in priorities:
            return "Important"
        return "General"

    def select_date(self, day):
        """Loads and selects targeted calendar date."""
        self.selected_date_str = f"{self.current_year}-{self.current_month:02d}-{day:02d}"
        
        formatted_date = datetime.strptime(self.selected_date_str, "%Y-%m-%d").strftime("%A, %B %d, %Y")
        self.reminder_title_lbl.config(text=f"📅 {formatted_date}")

        self.update_calendar_view()
        self.refresh_reminder_list()

    def refresh_reminder_list(self):
        """Updates and sorts list elements chronologically."""
        self.reminder_listbox.delete(0, tk.END)
        if self.selected_date_str in self.reminders:
            tasks = self.reminders[self.selected_date_str]
            
            # Sort utility function converting time AM/PM strings safely to military/sorting format
            def get_sortable_time(task):
                time_str = task.get("time", "12:00 AM")
                try:
                    return datetime.strptime(time_str, "%I:%M %p").time()
                except Exception:
                    return datetime.min.time()

            sorted_tasks = sorted(tasks, key=get_sortable_time)
            
            # Save the sorted sequence order back directly
            self.reminders[self.selected_date_str] = sorted_tasks

            for idx, reminder in enumerate(sorted_tasks):
                done_marker = " [COMPLETED] ✓" if reminder.get("completed", False) else ""
                priority_emoji = "🟢" if reminder.get("priority") == "General" else ("🟡" if reminder.get("priority") == "Important" else "🔴")
                time_tag = f"[{reminder.get('time', '12:00 AM')}] "
                
                task_str = f"  {priority_emoji}  {time_tag} {reminder.get('text')}{done_marker}"
                self.reminder_listbox.insert(tk.END, task_str)
                
                # Apply custom item styling in listbox based on completion or priority
                if reminder.get("completed", False):
                    self.reminder_listbox.itemconfig(idx, fg=self.colors['text_dark']) # Dim finished task text
                else:
                    if reminder.get("priority") == "Urgent":
                        self.reminder_listbox.itemconfig(idx, fg=self.colors['urgent'])
                    elif reminder.get("priority") == "Important":
                        self.reminder_listbox.itemconfig(idx, fg=self.colors['important'])
                    else:
                        self.reminder_listbox.itemconfig(idx, fg=self.colors['general'])

    def add_reminder(self):
        """Stores new scheduled calendar item matching selected priority & scheduled time."""
        text = self.reminder_entry.get().strip()
        if not text:
            messagebox.showwarning("Empty Task", "Please write a task description.")
            return

        priority = self.priority_var.get()
        time_string = f"{self.hour_select.get()}:{self.min_select.get()} {self.ampm_select.get()}"

        new_task = {
            "text": text,
            "priority": priority,
            "time": time_string,
            "completed": False
        }

        if self.selected_date_str not in self.reminders:
            self.reminders[self.selected_date_str] = []

        self.reminders[self.selected_date_str].append(new_task)
        self.save_reminders()

        # Input Cleanup
        self.reminder_entry.delete(0, tk.END)
        self.priority_var.set("General")
        self.refresh_reminder_list()
        self.update_calendar_view()

    def toggle_complete_reminder(self):
        """Toggles checkmark completed state of the selected task."""
        selected_indices = self.reminder_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Select Task", "Please select a task from the list to toggle completion.")
            return

        idx = selected_indices[0]
        if self.selected_date_str in self.reminders:
            self.reminders[self.selected_date_str][idx]["completed"] = not self.reminders[self.selected_date_str][idx].get("completed", False)
            self.save_reminders()
            self.refresh_reminder_list()

    def delete_reminder(self):
        """Deletes the selected task from the list and cleans up empty date trackers."""
        selected_indices = self.reminder_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Select Task", "Please select a task from the list to delete.")
            return

        idx = selected_indices[0]
        if self.selected_date_str in self.reminders:
            self.reminders[self.selected_date_str].pop(idx)
            
            # Cleanup date entry key if there are no reminders left
            if not self.reminders[self.selected_date_str]:
                del self.reminders[self.selected_date_str]

            self.save_reminders()
            self.refresh_reminder_list()
            self.update_calendar_view()

    def prev_month(self):
        if self.current_month == 1:
            self.current_month = 12
            self.current_year -= 1
        else:
            self.current_month -= 1
        self.update_calendar_view()

    def next_month(self):
        if self.current_month == 12:
            self.current_month = 1
            self.current_year += 1
        else:
            self.current_month += 1
        self.update_calendar_view()

    # Dynamic Hover Animators
    def on_hover_enter(self, btn):
        """Triggers smooth hover states on standard active days."""
        if btn.day_value != 0:
            date_str = f"{self.current_year}-{self.current_month:02d}-{btn.day_value:02d}"
            if date_str != self.selected_date_str:
                btn.config(bg=self.colors['border'], fg=self.colors['primary'])

    def on_hover_leave(self, btn):
        """Gracefully restores initial button colors when mouse pointer leaves."""
        if btn.day_value != 0:
            date_str = f"{self.current_year}-{self.current_month:02d}-{btn.day_value:02d}"
            if date_str != self.selected_date_str:
                # Recalculate color according to task priority
                if date_str in self.reminders and self.reminders[date_str]:
                    highest_priority = self.get_highest_priority(date_str)
                    if highest_priority == "Urgent":
                        btn.config(bg="#240D11", fg=self.colors['urgent'])
                    elif highest_priority == "Important":
                        btn.config(bg="#24190C", fg=self.colors['important'])
                    else:
                        btn.config(bg="#0E2113", fg=self.colors['general'])
                else:
                    btn.config(bg=self.colors['card'], fg=self.colors['text_light'])

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernBlackCalendarApp(root)
    root.mainloop()