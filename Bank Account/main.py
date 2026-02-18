import tkinter as tk

class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

class BankApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Bank Account Management")
        self.root.geometry("400x400")
        self.root.configure(bg="#181c24")
        self.accounts = {}

        self.primary = "#2196f3"
        self.bg = "#181c24"
        self.fg = "#f5f5f5"
        self.entry_bg = "#232a34"

        self.current_frame = None
        self.show_home()

    def clear_frame(self):
        if self.current_frame:
            self.current_frame.destroy()

    def show_home(self):
        self.clear_frame()
        frame = tk.Frame(self.root, bg=self.bg)
        frame.pack(expand=True, fill="both")
        self.current_frame = frame

        tk.Label(frame, text="Bank Account Management", font=("Segoe UI", 18, "bold"),
                bg=self.bg, fg=self.primary).pack(pady=(30, 20))

        btn_style = dict(font=("Segoe UI", 12), bg=self.primary, fg=self.fg, bd=0, relief="flat", activebackground="#1565c0", activeforeground=self.fg, width=20, pady=8)
        tk.Button(frame, text="Create Account", command=self.show_create, **btn_style).pack(pady=8)
        tk.Button(frame, text="View Account", command=self.show_view, **btn_style).pack(pady=8)
        tk.Button(frame, text="Add Money", command=self.show_deposit, **btn_style).pack(pady=8)
        tk.Button(frame, text="Withdraw Money", command=self.show_withdraw, **btn_style).pack(pady=8)
        tk.Button(frame, text="Exit", command=self.root.quit, **btn_style).pack(pady=8)

    def show_create(self):
        self.clear_frame()
        frame = tk.Frame(self.root, bg=self.bg)
        frame.pack(expand=True, fill="both")
        self.current_frame = frame

        tk.Label(frame, text="Create Account", font=("Segoe UI", 16, "bold"), bg=self.bg, fg=self.primary).pack(pady=20)
        tk.Label(frame, text="Account Holder's Name:", bg=self.bg, fg=self.fg, anchor="w").pack(pady=(10,0), padx=40, fill="x")
        name_entry = tk.Entry(frame, font=("Segoe UI", 12), bg=self.entry_bg, fg=self.fg, insertbackground=self.fg)
        name_entry.pack(padx=40, fill="x")

        tk.Label(frame, text="Initial Balance:", bg=self.bg, fg=self.fg, anchor="w").pack(pady=(10,0), padx=40, fill="x")
        balance_entry = tk.Entry(frame, font=("Segoe UI", 12), bg=self.entry_bg, fg=self.fg, insertbackground=self.fg)
        balance_entry.pack(padx=40, fill="x")

        msg = tk.Label(frame, text="", bg=self.bg, fg="#ff5252", font=("Segoe UI", 10))
        msg.pack(pady=10)

        def create():
            name = name_entry.get().strip()
            try:
                balance = float(balance_entry.get())
            except ValueError:
                msg.config(text="Invalid balance amount!")
                return
            if not name:
                msg.config(text="Name required!")
                return
            if name in self.accounts:
                msg.config(text="Account already exists!")
                return
            self.accounts[name] = BankAccount(name, balance)
            msg.config(text=f"Account created for {name}!", fg="#4caf50")
            name_entry.delete(0, tk.END)
            balance_entry.delete(0, tk.END)

        btn_style = dict(font=("Segoe UI", 12), bg=self.primary, fg=self.fg, bd=0, relief="flat", activebackground="#1565c0", activeforeground=self.fg, width=15, pady=6)
        tk.Button(frame, text="Create", command=create, **btn_style).pack(pady=8)
        tk.Button(frame, text="Back", command=self.show_home, **btn_style).pack(pady=8)

    def show_view(self):
        self.clear_frame()
        frame = tk.Frame(self.root, bg=self.bg)
        frame.pack(expand=True, fill="both")
        self.current_frame = frame

        tk.Label(frame, text="View Account", font=("Segoe UI", 16, "bold"), bg=self.bg, fg=self.primary).pack(pady=20)
        tk.Label(frame, text="Account Holder's Name:", bg=self.bg, fg=self.fg, anchor="w").pack(pady=(10,0), padx=40, fill="x")
        name_entry = tk.Entry(frame, font=("Segoe UI", 12), bg=self.entry_bg, fg=self.fg, insertbackground=self.fg)
        name_entry.pack(padx=40, fill="x")

        result = tk.Label(frame, text="", bg=self.bg, fg=self.fg, font=("Segoe UI", 12))
        result.pack(pady=20)

        def view():
            name = name_entry.get().strip()
            if not name or name not in self.accounts:
                result.config(text="Account not found!", fg="#ff5252")
                return
            acc = self.accounts[name]
            result.config(text=f"Name: {acc.name}\nBalance: {acc.balance}", fg=self.fg)

        btn_style = dict(font=("Segoe UI", 12), bg=self.primary, fg=self.fg, bd=0, relief="flat", activebackground="#1565c0", activeforeground=self.fg, width=15, pady=6)
        tk.Button(frame, text="View", command=view, **btn_style).pack(pady=8)
        tk.Button(frame, text="Back", command=self.show_home, **btn_style).pack(pady=8)

    def show_deposit(self):
        self.clear_frame()
        frame = tk.Frame(self.root, bg=self.bg)
        frame.pack(expand=True, fill="both")
        self.current_frame = frame

        tk.Label(frame, text="Add Money", font=("Segoe UI", 16, "bold"), bg=self.bg, fg=self.primary).pack(pady=20)
        tk.Label(frame, text="Account Holder's Name:", bg=self.bg, fg=self.fg, anchor="w").pack(pady=(10,0), padx=40, fill="x")
        name_entry = tk.Entry(frame, font=("Segoe UI", 12), bg=self.entry_bg, fg=self.fg, insertbackground=self.fg)
        name_entry.pack(padx=40, fill="x")

        tk.Label(frame, text="Amount to Deposit:", bg=self.bg, fg=self.fg, anchor="w").pack(pady=(10,0), padx=40, fill="x")
        amount_entry = tk.Entry(frame, font=("Segoe UI", 12), bg=self.entry_bg, fg=self.fg, insertbackground=self.fg)
        amount_entry.pack(padx=40, fill="x")

        msg = tk.Label(frame, text="", bg=self.bg, fg="#ff5252", font=("Segoe UI", 10))
        msg.pack(pady=10)

        def deposit():
            name = name_entry.get().strip()
            try:
                amount = float(amount_entry.get())
                if amount <= 0:
                    raise ValueError
            except ValueError:
                msg.config(text="Invalid amount!")
                return
            if not name or name not in self.accounts:
                msg.config(text="Account not found!")
                return
            self.accounts[name].deposit(amount)
            msg.config(text=f"Deposited {amount} to {name}.\nNew Balance: {self.accounts[name].balance}", fg="#4caf50")
            amount_entry.delete(0, tk.END)

        btn_style = dict(font=("Segoe UI", 12), bg=self.primary, fg=self.fg, bd=0, relief="flat", activebackground="#1565c0", activeforeground=self.fg, width=15, pady=6)
        tk.Button(frame, text="Deposit", command=deposit, **btn_style).pack(pady=8)
        tk.Button(frame, text="Back", command=self.show_home, **btn_style).pack(pady=8)

    def show_withdraw(self):
        self.clear_frame()
        frame = tk.Frame(self.root, bg=self.bg)
        frame.pack(expand=True, fill="both")
        self.current_frame = frame

        tk.Label(frame, text="Withdraw Money", font=("Segoe UI", 16, "bold"), bg=self.bg, fg=self.primary).pack(pady=20)
        tk.Label(frame, text="Account Holder's Name:", bg=self.bg, fg=self.fg, anchor="w").pack(pady=(10,0), padx=40, fill="x")
        name_entry = tk.Entry(frame, font=("Segoe UI", 12), bg=self.entry_bg, fg=self.fg, insertbackground=self.fg)
        name_entry.pack(padx=40, fill="x")

        tk.Label(frame, text="Amount to Withdraw:", bg=self.bg, fg=self.fg, anchor="w").pack(pady=(10,0), padx=40, fill="x")
        amount_entry = tk.Entry(frame, font=("Segoe UI", 12), bg=self.entry_bg, fg=self.fg, insertbackground=self.fg)
        amount_entry.pack(padx=40, fill="x")

        msg = tk.Label(frame, text="", bg=self.bg, fg="#ff5252", font=("Segoe UI", 10))
        msg.pack(pady=10)

        def withdraw():
            name = name_entry.get().strip()
            try:
                amount = float(amount_entry.get())
                if amount <= 0:
                    raise ValueError
            except ValueError:
                msg.config(text="Invalid amount!")
                return
            if not name or name not in self.accounts:
                msg.config(text="Account not found!")
                return
            if self.accounts[name].withdraw(amount):
                msg.config(text=f"Withdrew {amount} from {name}.\nNew Balance: {self.accounts[name].balance}", fg="#4caf50")
                amount_entry.delete(0, tk.END)
            else:
                msg.config(text="Insufficient balance!", fg="#ff5252")

        btn_style = dict(font=("Segoe UI", 12), bg=self.primary, fg=self.fg, bd=0, relief="flat", activebackground="#1565c0", activeforeground=self.fg, width=15, pady=6)
        tk.Button(frame, text="Withdraw", command=withdraw, **btn_style).pack(pady=8)
        tk.Button(frame, text="Back", command=self.show_home, **btn_style).pack(pady=8)

if __name__ == "__main__":
    root = tk.Tk()
    app = BankApp(root)
    root.mainloop()