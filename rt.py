import tkinter as tk
from tkinter import messagebox
import sqlite3
from PIL import Image, ImageTk
import subprocess
import os

def init_db():
    conn = sqlite3.connect("users.db", timeout=10)  
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)
        conn.commit()
    except sqlite3.DatabaseError as e:
        messagebox.showerror("Database Error", f"Error initializing database: {e}")
    finally:
        conn.close()

def add_placeholder(entry, placeholder):
    entry.insert(0, placeholder)
    entry.config(fg="grey")
    
    def on_focus_in(event):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg="black")

    def on_focus_out(event):
        if not entry.get():
            entry.insert(0, placeholder)
            entry.config(fg="grey")

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)

def register():
    def save_user():
        username = entry_username.get()
        password = entry_password.get()
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        try:
            conn = sqlite3.connect("users.db", timeout=10) 
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            messagebox.showinfo("Registration", "Registration Successful")
            register_window.destroy()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Username already exists")
        except sqlite3.DatabaseError as e:
            messagebox.showerror("Database Error", f"Error during registration: {e}")
        finally:
            conn.close()  

    register_window = tk.Toplevel(window)
    register_window.title("Register")
    register_window.geometry("800x600")  

    # Background image or fallback
    if os.path.isfile("logo.png"):
        bg_image = Image.open("logo.png")
        bg_image = bg_image.resize((800, 600), Image.Resampling.LANCZOS)
        bg_photo = ImageTk.PhotoImage(bg_image)
        bg_label = tk.Label(register_window, image=bg_photo)
        bg_label.image = bg_photo
    else:
        bg_label = tk.Label(register_window, bg="#e0e0e0")
    bg_label.place(relwidth=1, relheight=1)

    entry_username = tk.Entry(register_window)
    entry_username.place(relx=0.5, rely=0.4, anchor="center", width=200)
    add_placeholder(entry_username, "Enter Username")

    entry_password = tk.Entry(register_window, show="*")
    entry_password.place(relx=0.5, rely=0.5, anchor="center", width=200)
    add_placeholder(entry_password, "Enter Password")

    tk.Button(register_window, text="Register", command=save_user).place(relx=0.5, rely=0.6, anchor="center")

def login():
    username = entry_username.get()
    password = entry_password.get()
    if not username or not password:
        messagebox.showerror("Error", "Please enter both username and password")
        return
    try:
        conn = sqlite3.connect("users.db", timeout=10) 
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
        user = cursor.fetchone()
        if user:
            run_sdp1_script()
        else:
            messagebox.showerror("Login Error", "Incorrect username or password")
    except sqlite3.DatabaseError as e:
        messagebox.showerror("Database Error", f"Error during login: {e}")
    finally:
        conn.close()

def run_sdp1_script():
    try:
        subprocess.run(["python", "sdp1.py"])
    except FileNotFoundError:
        messagebox.showerror("Error", "sdp1.py not found")

# Main window
window = tk.Tk()
window.title("Login")
window.geometry("800x600")  # Increased size

# Background image or fallback
if os.path.isfile("logo.png"):
    bg_image = Image.open("logo.png")
    bg_image = bg_image.resize((800, 600), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)
    bg_label = tk.Label(window, image=bg_photo)
    bg_label.image = bg_photo
else:
    bg_label = tk.Label(window, bg="#e0e0e0")
bg_label.place(relwidth=1, relheight=1)

# Username and password fields
entry_username = tk.Entry(window)
entry_username.place(relx=.5, rely=0.4, anchor="center", width=200)
add_placeholder(entry_username, "Enter Username")

entry_password = tk.Entry(window)
entry_password.place(relx=0.5, rely=0.5, anchor="center", width=200)
entry_password.insert(0, "Enter Password")
entry_password.config(fg="grey")

def on_focus_in(event):
    if entry_password.get() == "Enter Password":
        entry_password.delete(0, tk.END)
        entry_password.config(fg="black", show="*")  # Mask input when focused

def on_focus_out(event):
    if not entry_password.get():
        entry_password.insert(0, "Enter Password")
        entry_password.config(fg="grey", show="")  # Show placeholder when empty

entry_password.bind("<FocusIn>", on_focus_in)
entry_password.bind("<FocusOut>", on_focus_out)

tk.Button(window, text="Login", command=login).place(relx=0.45, rely=0.6, anchor="center")
tk.Button(window, text="Register", command=register).place(relx=0.55, rely=0.6, anchor="center")

init_db()
window.mainloop()