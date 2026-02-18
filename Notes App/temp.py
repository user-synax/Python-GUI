import tkinter as tk
from tkinter import filedialog, messagebox, font, colorchooser

class Notepad:
    def __init__(self, root):
        self.root = root
        self.root.title("Notepad")
        self.root.geometry("800x600")
        self.filename = None

        # Set default font
        self.text_font = font.Font(family="Consolas", size=12)
        
        # Create menu
        self.create_menu()

        # Create text area with scrollbar
        self.text_area = tk.Text(self.root, wrap="word", undo=True, font=self.text_font, bg="#f9f9f9")
        self.text_area.pack(fill="both", expand=1, padx=2, pady=2)
        self.scroll = tk.Scrollbar(self.text_area)
        self.scroll.pack(side="right", fill="y")
        self.text_area.config(yscrollcommand=self.scroll.set)
        self.scroll.config(command=self.text_area.yview)

        # Status bar
        self.status = tk.Label(self.root, text="Ready", anchor="w", bg="#eaeaea")
        self.status.pack(side="bottom", fill="x")
        self.text_area.bind("<<Modified>>", self.on_modified)

    def create_menu(self):
        menubar = tk.Menu(self.root)
        # File menu
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="New", accelerator="Ctrl+N", command=self.new_file)
        filemenu.add_command(label="Open...", accelerator="Ctrl+O", command=self.open_file)
        filemenu.add_command(label="Save", accelerator="Ctrl+S", command=self.save_file)
        filemenu.add_command(label="Save As...", command=self.save_as)
        filemenu.add_separator()
        filemenu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=filemenu)

        # Edit menu
        editmenu = tk.Menu(menubar, tearoff=0)
        editmenu.add_command(label="Undo", accelerator="Ctrl+Z", command=lambda: self.text_area.event_generate("<<Undo>>"))
        editmenu.add_command(label="Redo", accelerator="Ctrl+Y", command=lambda: self.text_area.event_generate("<<Redo>>"))
        editmenu.add_separator()
        editmenu.add_command(label="Cut", accelerator="Ctrl+X", command=lambda: self.text_area.event_generate("<<Cut>>"))
        editmenu.add_command(label="Copy", accelerator="Ctrl+C", command=lambda: self.text_area.event_generate("<<Copy>>"))
        editmenu.add_command(label="Paste", accelerator="Ctrl+V", command=lambda: self.text_area.event_generate("<<Paste>>"))
        editmenu.add_separator()
        editmenu.add_command(label="Select All", accelerator="Ctrl+A", command=lambda: self.text_area.event_generate("<<SelectAll>>"))
        menubar.add_cascade(label="Edit", menu=editmenu)

        # Format menu
        formatmenu = tk.Menu(menubar, tearoff=0)
        formatmenu.add_command(label="Font...", command=self.choose_font)
        formatmenu.add_command(label="Text Color...", command=self.choose_text_color)
        formatmenu.add_command(label="Background Color...", command=self.choose_bg_color)
        menubar.add_cascade(label="Format", menu=formatmenu)

        # Help menu
        helpmenu = tk.Menu(menubar, tearoff=0)
        helpmenu.add_command(label="About", command=self.show_about)
        menubar.add_cascade(label="Help", menu=helpmenu)

        self.root.config(menu=menubar)

        # Keyboard shortcuts
        self.root.bind('<Control-n>', lambda e: self.new_file())
        self.root.bind('<Control-o>', lambda e: self.open_file())
        self.root.bind('<Control-s>', lambda e: self.save_file())
        self.root.bind('<Control-a>', lambda e: self.select_all())
        self.root.bind('<Control-z>', lambda e: self.text_area.event_generate("<<Undo>>"))
        self.root.bind('<Control-y>', lambda e: self.text_area.event_generate("<<Redo>>"))

    def new_file(self):
        if self.confirm_unsaved():
            self.text_area.delete(1.0, tk.END)
            self.filename = None
            self.root.title("Notepad")
            self.status.config(text="New File")

    def open_file(self):
        if not self.confirm_unsaved():
            return
        file = filedialog.askopenfilename(defaultextension=".txt",
                                            filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")])
        if file:
            try:
                with open(file, "r", encoding="utf-8") as f:
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(tk.END, f.read())
                self.filename = file
                self.root.title(f"Notepad - {self.filename}")
                self.status.config(text=f"Opened {self.filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Could not open file: {e}")

    def save_file(self):
        if self.filename:
            try:
                with open(self.filename, "w", encoding="utf-8") as f:
                    f.write(self.text_area.get(1.0, tk.END))
                self.status.config(text=f"Saved {self.filename}")
                self.text_area.edit_modified(False)
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file: {e}")
        else:
            self.save_as()

    def save_as(self):
        file = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")])
        if file:
            try:
                with open(file, "w", encoding="utf-8") as f:
                    f.write(self.text_area.get(1.0, tk.END))
                self.filename = file
                self.root.title(f"Notepad - {self.filename}")
                self.status.config(text=f"Saved {self.filename}")
                self.text_area.edit_modified(False)
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file: {e}")

    def confirm_unsaved(self):
        if self.text_area.edit_modified():
            answer = messagebox.askyesnocancel("Unsaved Changes", "Do you want to save changes?")
            if answer:  # Yes
                self.save_file()
                return True
            elif answer is None:  # Cancel
                return False
            else:  # No
                return True
        return True

    def select_all(self):
        self.text_area.tag_add("sel", "1.0", "end")

    def choose_font(self):
        fonts = list(font.families())
        fonts.sort()
        top = tk.Toplevel(self.root)
        top.title("Choose Font")
        tk.Label(top, text="Font:").grid(row=0, column=0, padx=5, pady=5)
        font_var = tk.StringVar(value=self.text_font.actual("family"))
        font_box = tk.Listbox(top, listvariable=tk.StringVar(value=fonts), height=10)
        font_box.grid(row=0, column=1, padx=5, pady=5)
        font_box.selection_set(fonts.index(self.text_font.actual("family")))

        tk.Label(top, text="Size:").grid(row=1, column=0, padx=5, pady=5)
        size_var = tk.IntVar(value=self.text_font.actual("size"))
        size_box = tk.Spinbox(top, from_=8, to=72, textvariable=size_var)
        size_box.grid(row=1, column=1, padx=5, pady=5)

        def apply_font():
            selected_font = font_box.get(font_box.curselection())
            selected_size = size_var.get()
            self.text_font.config(family=selected_font, size=selected_size)
            self.text_area.config(font=self.text_font)
            top.destroy()

        tk.Button(top, text="Apply", command=apply_font).grid(row=2, column=0, columnspan=2, pady=10)

    def choose_text_color(self):
        color = colorchooser.askcolor(title="Choose text color")
        if color[1]:
            self.text_area.config(fg=color[1])

    def choose_bg_color(self):
        color = colorchooser.askcolor(title="Choose background color")
        if color[1]:
            self.text_area.config(bg=color[1])

    def show_about(self):
        messagebox.showinfo("About Notepad", "Beautiful Notepad App\nBuilt with Tkinter\n© 2024")

    def on_modified(self, event):
        self.status.config(text="Unsaved Changes")
        self.text_area.edit_modified(False)

if __name__ == "__main__":
    root = tk.Tk()
    app = Notepad(root)
    root.mainloop()