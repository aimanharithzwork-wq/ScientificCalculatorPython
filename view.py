import customtkinter as ctk

class CalculatorView(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Calculator")
        self.geometry("400x750")
        self.configure(fg_color="#F2F2F2") # Light background
        self.resizable(True, True)
        self.minsize(320, 600)
        
        ctk.set_appearance_mode("light")
        
        self._setup_fonts_and_colors()
        self._create_display()
        self._create_buttons()

    def _setup_fonts_and_colors(self):
        self.display_font = ctk.CTkFont(family="Arial", size=55, weight="normal")
        self.history_font = ctk.CTkFont(family="Arial", size=22, weight="normal")
        self.button_font = ctk.CTkFont(family="Arial", size=26, weight="normal")
        self.small_button_font = ctk.CTkFont(family="Arial", size=18, weight="normal")
        
        # Samsung Calculator inspired colors
        self.colors = {
            "bg": "#F2F2F2",
            "btn_num_bg": "#FFFFFF",      # White background for numbers
            "btn_num_fg": "#000000",      # Black text
            "btn_num_hover": "#E5E5E5",   # Light grey hover
            "btn_op_bg": "#FFFFFF",       # White bg for operators
            "btn_op_fg": "#14A44D",       # Darker neon green text for clear visibility
            "btn_op_hover": "#E5E5E5",
            "btn_equal_bg": "#14A44D",    # Solid green circle
            "btn_equal_fg": "#FFFFFF",    # White text (best visibility in light mode)
            "btn_equal_hover": "#118D41", 
            "btn_sci_bg": "#EAEAEA",      # Light grey for sci features
            "btn_sci_fg": "#555555",      # Gray text
            "btn_sci_hover": "#D5D5D5"
        }

    def _create_display(self):
        # Display frame
        display_frame = ctk.CTkFrame(self, fg_color="transparent")
        display_frame.pack(expand=False, fill="both", padx=20, pady=(40, 20))
        
        self.lbl_history = ctk.CTkLabel(
            display_frame, text="", fg_color="transparent", text_color="#7A7A7A",
            font=self.history_font, anchor="e"
        )
        self.lbl_history.pack(expand=True, fill="both", side="top", pady=(0, 10))

        self.txt_display = ctk.CTkEntry(
            display_frame, font=self.display_font, fg_color="transparent", text_color="#000000",
            border_width=0, justify="right"
        )
        self.txt_display.pack(expand=True, fill="both", side="bottom")
        self.txt_display.insert(0, "0")

    def _create_buttons(self):
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(expand=True, fill="both", padx=15, pady=10)
        
        # Grid weights
        for i in range(8):
            btn_frame.rowconfigure(i, weight=1)
        for i in range(4):
            btn_frame.columnconfigure(i, weight=1)

        buttons = [
            # Sci buttons
            ('sin(', 0, 0), ('cos(', 0, 1), ('tan(', 0, 2), ('log(', 0, 3),
            ('arcsin(', 1, 0), ('arccos(', 1, 1), ('arctan(', 1, 2), ('ln(', 1, 3),
            ('sqrt(', 2, 0), ('pi', 2, 1), ('e', 2, 2), ('^', 2, 3),
            # Standard buttons
            ('C', 3, 0), ('(', 3, 1), (')', 3, 2), ('÷', 3, 3),
            ('7', 4, 0), ('8', 4, 1), ('9', 4, 2), ('×', 4, 3),
            ('4', 5, 0), ('5', 5, 1), ('6', 5, 2), ('-', 5, 3),
            ('1', 6, 0), ('2', 6, 1), ('3', 6, 2), ('+', 6, 3),
            ('0', 7, 0), ('.', 7, 1), ('Del', 7, 2), ('=', 7, 3),
        ]
        
        self.buttons = {}
        for (text, row, col) in buttons:
            btn = self._create_button(btn_frame, text)
            # Use extra padding to make them appear separated
            btn.grid(row=row, column=col, sticky="nsew", padx=8, pady=8)
            self.buttons[text] = btn

    def _create_button(self, parent, text):
        if text == '=':
            bg_color = self.colors["btn_equal_bg"]
            fg_color = self.colors["btn_equal_fg"]
            h_color = self.colors["btn_equal_hover"]
            fnt = self.button_font
        elif text in ['÷', '×', '-', '+', 'C', '(', ')']:
            bg_color = self.colors["btn_op_bg"]
            fg_color = self.colors["btn_op_fg"]
            h_color = self.colors["btn_op_hover"]
            fnt = self.button_font
        elif text in ['sin(', 'cos(', 'tan(', 'log(', 'arcsin(', 'arccos(', 'arctan(', 'ln(', '^', 'sqrt(', 'pi', 'e']:
            bg_color = self.colors["btn_sci_bg"]
            fg_color = self.colors["btn_sci_fg"]
            h_color = self.colors["btn_sci_hover"]
            fnt = self.small_button_font
        else: # Numbers and Del
            bg_color = self.colors["btn_num_bg"]
            fg_color = self.colors["btn_num_fg"]
            h_color = self.colors["btn_num_hover"]
            fnt = self.button_font

        # Provide a fully circular shape by providing a large corner radius
        btn = ctk.CTkButton(
            parent, text=text, fg_color=bg_color, text_color=fg_color, font=fnt,
            hover_color=h_color, corner_radius=1000
        )
        
        return btn

    def get_current_expression(self) -> str:
        return self.txt_display.get()

    def set_display(self, text: str):
        self.txt_display.configure(state="normal")
        self.txt_display.delete(0, 'end')
        self.txt_display.insert(0, text)
        
    def set_history(self, text: str):
        self.lbl_history.configure(text=text)

    def bind_button(self, btn_text: str, callback):
        if btn_text in self.buttons:
            self.buttons[btn_text].configure(command=lambda t=btn_text: callback(t))

    def bind_key(self, key: str, callback):
        self.bind(key, lambda event, k=key: callback(k))
        
    def bind_return(self, callback):
        self.bind('<Return>', lambda event: callback('='))
