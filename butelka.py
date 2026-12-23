# losowanie.py
import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog
from PIL import Image, ImageTk
from questions_db import QuestionsDatabase
from bottle_animation import PipeSpinner
import os
import sys

COLORS = {
    'bg': '#080808',
    'card_panel': '#080808',
    'accent': '#30D158',
    'secondary': '#1C1C1E',
    'text_main': '#FFFFFF',
    'border': '#66666A',
    'strong_border': '#A7A7AA'
}

class LosowanieApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔥 PIPE GAME")
        self.db = QuestionsDatabase()
        self.players = []
        self.spinner = None
        self.card_raw_image = None
        self.card_image_tk = None
        
        # Stan wyniku dla responsywności
        self.current_selected_player = ""
        self.current_task = ""
        self.show_result = False

        self.root.geometry("1150x800")
        self.root.minsize(900, 650)
        self.root.configure(bg=COLORS['bg'])
        
        # 1. Header (USUNIĘTO NAPIS PIPE GAME PRO)

        # 2. Input Section
        self.input_card = tk.Frame(root, bg='#121212', padx=30, pady=15,
                                  highlightbackground=COLORS['strong_border'], highlightthickness=2)
        self.input_card.pack(padx=50, pady=(40, 10), fill='x')

        tk.Label(self.input_card, text="LISTA GRACZY (ODDZIEL PRZECINKIEM):", 
                 font=("Arial", 12, "bold"), bg='#121212', fg=COLORS['accent']).pack(anchor='w')

        self.entry = tk.Entry(self.input_card, bg='#FFFFFF', fg='#777777',
                              insertbackground='#111111', selectbackground=COLORS['accent'],
                              relief='flat', highlightbackground=COLORS['strong_border'],
                              highlightcolor=COLORS['accent'], highlightthickness=2,
                              font=("Arial", 16), bd=8, width=50, takefocus=True)
        self.entry.pack(fill='x', pady=5)
        self.entry.insert(0, "Wpisz graczy...")
        self.entry.bind("<FocusIn>", self._on_player_entry_focus)
        self.entry.bind("<FocusOut>", self._on_player_entry_blur)

        # Sekcja kategorii i pytan
        cat_frame = tk.Frame(self.input_card, bg='#121212')
        cat_frame.pack(fill='x', pady=5)
        
        tk.Label(cat_frame, text="KATEGORIA:", font=("Arial", 12, "bold"), bg='#121212', fg=COLORS['accent']).pack(side='left')

        self.cat_var = tk.StringVar(value="Domyślne")
        self.cat_menu = tk.OptionMenu(cat_frame, self.cat_var, *self.db.get_categories())
        self.cat_menu.config(bg=COLORS['accent'], fg='black', font=("Arial", 12, "bold"),
                             relief='raised', bd=2, width=15,
                             highlightbackground=COLORS['strong_border'], highlightthickness=2)
        self.cat_menu.pack(side='left', padx=10)

        # Przycisk ladowania pytan z pliku
        self.btn_load_questions = tk.Button(cat_frame, text="📂 WCZYTAJ PYTANIA (.TXT)", command=self.load_questions_from_file,
                                           bg=COLORS['secondary'], fg=COLORS['text_main'], font=("Arial", 12, "bold"),
                                           relief='raised', bd=2, padx=15, cursor="hand2",
                                           highlightbackground=COLORS['strong_border'], highlightthickness=1)
        self.btn_load_questions.pack(side='right')

        # 3. Game Area
        self.game_frame = tk.Frame(root, bg=COLORS['bg'])
        self.game_frame.pack(fill='both', expand=True, padx=50, pady=20)

        # Lewo: Spinner
        self.anim_side = tk.Frame(self.game_frame, bg=COLORS['bg'])
        self.anim_side.pack(side='left', fill='both', expand=True)

        # Prawo: Responsywny Canvas dla Wyników
        self.result_canvas = tk.Canvas(self.game_frame, bg=COLORS['bg'],
                                       highlightbackground=COLORS['strong_border'], highlightthickness=2)
        self.result_canvas.pack(side='right', fill='both', expand=True, padx=20)
        self.result_canvas.bind("<Configure>", self._on_canvas_resize)
        
        # Załadowanie bazowego obrazu karty
        try:
            resource_dir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
            self.card_raw_image = Image.open(os.path.join(resource_dir, "card.png")).convert("RGBA")
        except Exception as e:
            print(f"Błąd ładowania card.png: {e}")

        # 4. Buttons
        self.bottom_frame = tk.Frame(root, bg=COLORS['bg'], pady=25)
        self.bottom_frame.pack(fill='x', side='bottom')

        tk.Button(self.bottom_frame, text="📝 WCZYTAJ GRACZY", command=self.load,
                  bg='#FFFFFF', fg='#000000', font=("Arial", 16, "bold"), padx=35,
                  relief='raised', bd=3, activebackground='#E5E5EA').pack(side='left', expand=True)

        self.btn_spin = tk.Button(self.bottom_frame, text="🔥 ZAKRĘĆ LUFKĄ!", command=self.spin, 
                                 bg=COLORS['accent'], fg='#000000', font=("Arial", 20, "bold"),
                                 state='disabled', padx=50, relief='raised', bd=3,
                                 activebackground='#64E085', highlightthickness=2)
        self.btn_spin.pack(side='left', expand=True)

    def _on_canvas_resize(self, event=None):
        self._draw_result()

    def _on_player_entry_focus(self, event=None):
        if self.entry.get() == "Wpisz graczy...":
            self.entry.delete(0, 'end')
            self.entry.config(fg='#111111')

    def _on_player_entry_blur(self, event=None):
        if not self.entry.get().strip():
            self.entry.insert(0, "Wpisz graczy...")
            self.entry.config(fg='#777777')

    def _draw_result(self):
        self.result_canvas.delete("all")
        width = self.result_canvas.winfo_width()
        height = self.result_canvas.winfo_height()
        cx, cy = width // 2, height // 2
        if width > 2 and height > 2:
            self.result_canvas.create_rectangle(2, 2, width - 3, height - 3,
                                                outline=COLORS['strong_border'], width=2)

        if not self.show_result and not self.current_selected_player:
            self.result_canvas.create_text(cx, cy, text="CZEKAMY...",
                                           font=("Arial", 32, "bold"), fill=COLORS['text_main'],
                                           activefill=COLORS['accent'])
            return

        if self.show_result == "spinning":
            self.result_canvas.create_text(cx, cy, text="LOSOWANIE...",
                                           font=("Arial", 32, "bold"), fill=COLORS['accent'])
            return

        self.result_canvas.create_text(cx, 60, text=self.current_selected_player.upper(), 
                                      font=("Arial", 36, "bold"), fill=COLORS['accent'])

        if self.show_result is True and self.card_raw_image:
            target_h = int(height * 0.7)
            target_w = int(width * 0.9)
            img_copy = self.card_raw_image.copy()
            img_copy.thumbnail((target_w, target_h), Image.Resampling.LANCZOS)
            self.card_image_tk = ImageTk.PhotoImage(img_copy)
            card_y = (height + 100) // 2
            self.result_canvas.create_image(cx, card_y, image=self.card_image_tk)
            safe_text_width = int(img_copy.width * 0.65)
            font_size = 16 if len(self.current_task) < 50 else 13
            if len(self.current_task) > 120: font_size = 11
            self.result_canvas.create_text(cx, card_y, text=f"\"{self.current_task}\"", 
                                          font=("Verdana", font_size, "italic"), 
                                          fill="white", width=safe_text_width, justify='center')

    def load_questions_from_file(self):
        """Wczytuje zestaw pytan z pliku tekstowego jako nowa kategoria"""
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    questions = [line.strip() for line in f if line.strip()]
                
                if not questions:
                    messagebox.showwarning("Błąd", "Plik jest pusty!")
                    return

                # Nazwa kategorii to nazwa pliku bez rozszerzenia
                category_name = os.path.basename(file_path).replace('.txt', '')
                
                # Dodaj do bazy
                if category_name in self.db.get_categories():
                    if not messagebox.askyesno("Kategoria istnieje", f"Kategoria '{category_name}' już istnieje. Czy chcesz dopisać pytania?"):
                        return
                else:
                    self.db.add_category(category_name)
                
                for q in questions:
                    self.db.add_question(category_name, q)
                
                # Aktualizuj menu
                self._update_category_menu()
                self.cat_var.set(category_name)
                
                messagebox.showinfo("Sukces", f"Wczytano {len(questions)} pytań do kategorii: {category_name}")
            except Exception as e:
                messagebox.showerror("Błąd", f"Nie udało się odczytać pliku: {e}")

    def _update_category_menu(self):
        """Odświeża listę kategorii w OptionMenu"""
        menu = self.cat_menu["menu"]
        menu.delete(0, "end")
        for category in self.db.get_categories():
            menu.add_command(label=category, command=lambda c=category: self.cat_var.set(c))

    def load(self):
        names = [n.strip() for n in self.entry.get().split(",") if n.strip() and n != "Wpisz graczy..."]
        if len(names) < 2: 
            messagebox.showwarning("Błąd", "Wprowadź co najmniej 2 graczy!")
            return
        self.players = names
        if self.spinner: self.spinner.destroy()
        self.spinner = PipeSpinner(self.anim_side, players=self.players, callback=self.on_stop, bg=COLORS['bg'], size=300)
        self.spinner.pack(fill='both', expand=True)
        self.btn_spin.config(state='normal')
        self.current_selected_player = "GOTOWI?"
        self.show_result = False
        self._draw_result()

    def spin(self):
        if not self.players or (self.spinner and self.spinner.is_spinning): return
        self.current_selected_player = ""
        self.show_result = "spinning"
        self._draw_result()
        self.spinner.spin()

    def on_stop(self, player):
        self.current_task = self.db.get_random_question(self.cat_var.get())
        self.current_selected_player = player
        self.show_result = True
        self._draw_result()

if __name__ == "__main__":
    root = tk.Tk()
    app = LosowanieApp(root)
    root.mainloop()
