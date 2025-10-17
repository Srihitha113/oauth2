import screen_brightness_control as sbc
import tkinter as tk

def set_brightness(value):
    sbc.set_brightness(int(value))

root = tk.Tk()
root.title("💡 Brightness Controller")
root.geometry("300x100")

slider = tk.Scale(root, from_=0, to=100, orient="horizontal",
                  label="Brightness", command=set_brightness)
slider.set(sbc.get_brightness(display=0)[0])
slider.pack(pady=20)

root.mainloop()
