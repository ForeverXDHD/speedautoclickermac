import tkinter as tk
import threading
import time
import pyautogui
from pynput import keyboard

clicking = False
clicks_per_second = 10
click_duty_cycle = 50  # % of click time mouse is held down
toggle_key = 'q'


def clicker():
    global clicking, clicks_per_second, click_duty_cycle
    while True:
        if clicking:
            delay = 1 / clicks_per_second
            hold_time = delay * (click_duty_cycle / 100)
            
            pyautogui.mouseDown()
            time.sleep(hold_time)
            pyautogui.mouseUp()
            
            time.sleep(delay - hold_time)
        else:
            time.sleep(0.01)


def on_press(key):
    global clicking, toggle_key
    try:
        if key.char == toggle_key:
            clicking = not clicking
            print(f"{'Started' if clicking else 'Stopped'} clicking.")
    except AttributeError:
        pass


def start_listener():
    listener = keyboard.Listener(on_press=on_press)
    listener.start()


def apply_settings(cps_entry, cdc_entry, hotkey_entry):
    global clicks_per_second, click_duty_cycle, toggle_key
    try:
        clicks_per_second = float(cps_entry.get())
    except ValueError:
        clicks_per_second = 10
    
    try:
        click_duty_cycle = float(cdc_entry.get())
    except ValueError:
        click_duty_cycle = 50

    toggle_key = hotkey_entry.get().strip().lower() or 'q'
    print(f"Settings applied: CPS={clicks_per_second}, CDC={click_duty_cycle}%, Hotkey={toggle_key}")


def create_gui():
    root = tk.Tk()
    root.title("Mac SpeedAutoClicker")
    root.geometry("300x220")
    root.resizable(False, False)

    tk.Label(root, text="Clicks per Second (CPS):").pack()
    cps_entry = tk.Entry(root)
    cps_entry.insert(0, "10")
    cps_entry.pack()

    tk.Label(root, text="Click Duty Cycle (%):").pack()
    cdc_entry = tk.Entry(root)
    cdc_entry.insert(0, "50")
    cdc_entry.pack()

    tk.Label(root, text="Toggle Hotkey:").pack()
    hotkey_entry = tk.Entry(root)
    hotkey_entry.insert(0, "q")
    hotkey_entry.pack()

    tk.Button(root, text="Apply Settings", command=lambda: apply_settings(cps_entry, cdc_entry, hotkey_entry)).pack(pady=10)

    tk.Label(root, text="Press Q to start/stop clicking\nWorks in background").pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    threading.Thread(target=clicker, daemon=True).start()
    start_listener()
    create_gui()
