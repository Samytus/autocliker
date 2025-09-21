import time
import threading
import tkinter as tk
from pynput.mouse import Button, Controller
from pynput.keyboard import Listener, KeyCode

TOGGLE_KEY = KeyCode(char="t")
EXIT_KEY = KeyCode(char="r")

delay = 60  # oletusviive (s)
clicking = False
mouse = Controller()

# --- Funktiot ---
def update_status():
    if clicking:
        status_label.config(text="Päällä", fg="green")
    else:
        status_label.config(text="Kiinni", fg="red")
    root.after(200, update_status)

def clicker():
    global clicking, delay
    while True:
        if clicking:
            mouse.click(Button.left, 1)
            time.sleep(delay)
        else:
            time.sleep(0.01)

def toggle_event(key):
    global clicking
    if key == TOGGLE_KEY:
        clicking = not clicking
    elif key == EXIT_KEY:
        root.quit()
        return False

def set_delay():
    """Päivitä viive käyttäjän syötteestä"""
    global delay
    try:
        new_delay = float(delay_entry.get())
        if new_delay <= 0:
            raise ValueError
        delay = new_delay
        delay_label.config(text=f"Klikkausväli: {delay} s", fg="blue")
    except ValueError:
        delay_label.config(text="Virheellinen arvo!", fg="red")

# --- UI ---
root = tk.Tk()
root.title("Autoclicker")
root.geometry("400x300") 
root.resizable(False, False)

status_label = tk.Label(root, text="Pois", fg="red", font=("Arial", 20))
status_label.pack(pady=20)

delay_label = tk.Label(root, text=f"Klikkausväli: {delay} s", font=("Arial", 12))
delay_label.pack(pady=5)

delay_entry = tk.Entry(root, width=10, font=("Arial", 12))
delay_entry.insert(0, str(delay))
delay_entry.pack(pady=5)

set_button = tk.Button(root, text="Aseta viive", command=set_delay, font=("Arial", 12))
set_button.pack(pady=10)

info_label = tk.Label(root, text="T = ON/OFF                                              R = Close window", font=("Arial", 10))
info_label.pack(side="bottom", pady=15)

# --- Säikeet ja kuuntelijat ---
click_thread = threading.Thread(target=clicker, daemon=True)
click_thread.start()

listener = Listener(on_press=toggle_event)
listener.start()

update_status()
root.mainloop()
