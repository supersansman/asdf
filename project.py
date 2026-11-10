import tkinter as tk
from tkinter import ttk
import time
import threading

window = tk.Tk()
window_width = window.winfo_screenwidth()
window_height = window.winfo_screenheight()

window.geometry("%dx%d+%d+%d" % (window_width // 2, window_height // 2, window_width // 4, window_height // 4))
window.resizable(False, False)


menu_frame = tk.Frame(window)
menu_frame.pack()

game_frame = tk.Frame()

def change_scene(before, after):
    for i in before:
        if type(i) == Door:
            i.change_visibility(False)
        else:
            i.pack_forget()
    for i in after:
        if type(i) == Door:
            i.change_visibility(True)
            i.rearrange()
        else:
            i.pack()

class Door(tk.Toplevel):
    def __init__(self, width, height, widthh, heighth, image):
        super().__init__()

        self.master = game_frame
        
        self.width = width
        self.height = height
        self.widthh = widthh
        self.heighth = heighth

        self.resizable(False, False)
        self.closed = False
        self.doorframe = tk.Toplevel()
        self.withdraw()
        self.doorframe.withdraw()
        self.close_door_button = tk.Button(window, text="block", command=self.close_door)
        self.open_door_button = tk.Button(window, text="open", command=self.open_door)
        self.light_button = tk.Button(window, text="let there be light")

        self.door_photoimage = tk.PhotoImage(file=image)
        self.door_image = tk.Label(self.doorframe, image=self.door_photoimage)

        self.rearrange()

    def change_visibility(self, ahh):
        if ahh:
            self.deiconify()
            self.doorframe.deiconify()
            self.close_door_button.pack()
            self.light_button.pack()
        else:
            self.withdraw()
            self.doorframe.withdraw()
            self.close_door_button.pack_forget()
            self.light_button.pack_forget()

    def rearrange(self):
        self.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, self.heighth))
        self.doorframe.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, -self.height))
        self.closed = False
    
    def close_door(self):
        self.doorframe.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, self.height))
        self.closed = True
        self.close_door_button.pack_forget()
        self.open_door_button.pack()
    
    def open_door(self):
        self.doorframe.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, -self.height))
        self.closed = False
        self.open_door_button.pack_forget()
        self.close_door_button.pack()

left_door = Door(window_width // 4, window_height, 0, 0, "door.png")
right_door = Door(window_width // 4, window_height, window_width // 4 * 3, 0, "door.png")

start_button = tk.Button(window, text="시작", command=lambda: change_scene(classifryer["menu"], classifryer["game"]))
suicide_button = tk.Button(window, text="죽기", command=window.destroy)

start_button.pack()
suicide_button.pack()

classifryer = {"menu": [start_button, suicide_button], "game": [left_door, right_door]}

window.mainloop()
