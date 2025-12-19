import tkinter as tk

class RoundButton(tk.Canvas):
    def __init__(self, master, text, command, bg="#000000", fg="white", diameter=70, font=("Helvetica", 16, "bold")):
        super().__init__(master, width=diameter, height=diameter, bg=master["bg"], highlightthickness=0)
        self.command = command
        self.diameter = diameter

        self.create_oval(2, 2, diameter - 2, diameter - 2, fill=bg, outline=bg)
        self.create_text(diameter / 2, diameter / 2, text=text, fill=fg, font=font)

        self.bind("<Button-1>", lambda e: command())

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.configure(bg="#2F2E2E")
        self.expression = ""

        window_width = 370
        window_height = 520
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2)
        root.geometry(f"{window_width}x{window_height}+{x}+{y}")

        self.frame = tk.Frame(root, bg="#2b2b2b")
        self.frame.pack(expand=True)

        self.display = tk.Entry(self.frame, font=("Helvetica", 24), bd=0, bg="#1e1e1e", fg="white", justify="right")
        self.display.grid(row=0, column=0, columnspan=4, pady=(10, 20), padx=10, ipady=15, sticky="we")

        buttons = [
            ("7",), ("8",), ("9",), ("/", "white", "black"),
            ("4",), ("5",), ("6",), ("*", "white", "black"),
            ("1",), ("2",), ("3",), ("-", "white", "black"),
            ("0",), ("CE", "orange", "white"), ("=", "white", "black"), ("+", "white", "black")
        ]

        row, col = 1, 0
        for btn in buttons:
            text = btn[0]
            bg = btn[1] if len(btn) > 1 else "#111111"
            fg = btn[2] if len(btn) > 2 else "white"

            action = lambda x=text: self.on_button_click(x)
            button = RoundButton(self.frame, text=text, command=action, bg=bg, fg=fg)
            button.grid(row=row, column=col, padx=8, pady=8)

            col += 1
            if col > 3:
                col = 0
                row += 1

    def on_button_click(self, char):
        if char == "CE":
            self.expression = ""
        elif char == "=":
            try:
                self.expression = str(eval(self.expression))
            except:
                self.expression = "Error"
        else:
            self.expression += char

        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()
