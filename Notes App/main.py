from pydoc import text
import tkinter as tk
from datetime import datetime
# import random

# Configurations
time = datetime.now()
date = time.date()

# Storage Area --------------------------------

notes = []

# ----------------------------------------------------
# ===========================================================================================
# Functions Area --------------------------

def add_note():
    data = N_Input.get()
    if data == '':
        show_info.config(text='Enter Something')
    else:
        show_info.configure(text=f'New Note Added: {data}', fg='orange')
        notes.append(data)
    # for x in notes:
    #     print(f'{x}')

def view_note():
    for i in notes:
        print(i)
    show_info.config(text="Notes Printed on the Terminal Take a Look")

def save_notes():
    if len(notes) == 0:
        show_info.config(text="Nothing To Save Enter Some Notes", fg='Red')
    else:
        with open('notes.txt', 'w')as file:
            for x in notes:
                file.write(f'{date} : {x}{'\n'}')
        show_info.config(text='File Saved Succesfully', fg='green')

# ----------------------------------


app = tk.Tk()
app.geometry('700x400')
app.title("Notes App")
app.configure(bg='#1f1f1f')

N_Label = tk.Label(app,
                    text="Enter Note",
                    bg='#1f1f1f',
                    fg='#fff',
                    font=('popins', 20))
N_Label.pack(pady=20)

N_Input = tk.Entry(app,
                    width=30,
                    border=1,
                    font=('Arial', 25),
                    highlightcolor='blue',
                    highlightthickness=2,
                    justify="center",
                    bg='#1f1f1f',
                    fg='#fff'
                    )
N_Input.pack(pady=10)

add_btn = tk.Button(app,
                    text="Add Note",
                    width=40,
                    height=2,
                    bg='Green',
                    fg='#fff',
                    command=add_note)
add_btn.pack(pady=10)

view_btn = tk.Button(app,
                    text="View Notes",
                    width=40,
                    height=2,
                    bg='#1f1f1f',
                    fg='#fff',
                    command=view_note)
view_btn.pack(pady=10)


save_btn = tk.Button(app,
                    text="Save Notes",
                    width=40,
                    height=2,
                    bg='#1f1f1f',
                    fg='#fff',
                    command=save_notes)
save_btn.pack(pady=10)

show_info = tk.Label(app,
                    bg='#1f1f1f',
                    fg='#fff',)
show_info.pack()





app.mainloop()

