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

game_top = tk.Toplevel()
game_top.geometry("%dx%d+%d+%d" % (window_width // 2, window_height // 2, window_width // 4, window_height // 4))
game_top.withdraw()

def change_scene(before, after):
    for i in before:
        if type(i) == Door or type(i) == Camera:
            i.change_visibility(False)
            i.withdraw()
        elif type(i) == tk.Toplevel or type(i) == tk.Tk:
            i.withdraw()
        else:
            i.pack_forget()
    for i in after:
        if type(i) == Door or type(i) == Camera:
            i.change_visibility(True)
            i.rearrange()
        elif type(i) == tk.Toplevel or type(i) == tk.Tk:
            i.deiconify()
        else:
            i.pack()

class Door(tk.Toplevel):
    def __init__(self, width, height, widthh, heighth, image, myside):
        super().__init__()

        self.master = game_top
        
        self.width = width
        self.height = height
        self.widthh = widthh
        self.heighth = heighth
        self.myside = myside

        self.resizable(False, False)
        self.closed = False
        self.lightened = False
        self.activating = False
        self.doorframe = tk.Toplevel()
        self.doorframe.resizable(False, False)
        self.withdraw()
        self.doorframe.withdraw()
        self.door_button = tk.Button(game_top, text="닫기", command=self.interact_door)
        self.light_button = tk.Button(game_top, text="let there be light", command=self.interact_light)

        self.door_photoimage = tk.PhotoImage(file=image)
        self.door_image = tk.Label(self.doorframe, image=self.door_photoimage)

        self.rearrange()

    def change_visibility(self, ahh):
        if ahh:
            self.deiconify()
            self.doorframe.deiconify()
            self.door_button.pack(side=self.myside)
            self.light_button.pack(side=self.myside)
            self.door_image.pack()
        else:
            self.withdraw()
            self.doorframe.withdraw()
            self.door_button.pack_forget()
            self.light_button.pack_forget()
            self.door_image.pack_forget()

    def rearrange(self):
        self.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, self.heighth))
        self.doorframe.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, -self.height))
        self.closed = False
        self.lightened = False
        self.activating = False
        self.door_button.config(text="닫기")
        self.light_button.config(text="let there be light")

    def interact_door(self):
        if not self.activating:
            if self.closed:
                self.doorframe.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, -self.height))
                self.closed = False
                self.door_button.config(text="닫기")
            else:
                self.doorframe.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, self.heighth))
                self.closed = True
                self.door_button.config(text="열기")

    def interact_light(self):
        if self.lightened:
            self.lightened = False
            self.light_button.config(text="let there be light")
        else:
            self.lightened = True
            self.light_button.config(text="no")

class Camera(tk.Toplevel):
    def __init__(self):
        super().__init__()

        self.opened = False

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        self.master = game_top
        self.width = window_width
        self.height = window_height
        self.widthh = window_width
        self.heighth = window_height
        self.resizable(False, False)
        self.open_button = tk.Button(game_top, text="열다", command=lambda: self.interact_camera(True))
        self.close_button = tk.Button(self, text="닫다", command=lambda: self.interact_camera(False), width=self.width, height=self.height // 200)

        self.camera_image_frame = ttk.Labelframe(self, text="camera")
        self.asdfas = tk.Label(self.camera_image_frame, text="undertale")

        self.camera_buttons_frame = ttk.Labelframe(self, text="buttons")
        self.aasdfas = tk.Label(self.camera_buttons_frame, text="undertale")

        self.withdraw()
        self.rearrange()

    def change_visibility(self, ahh):
        if ahh:
            self.open_button.pack()
            self.camera_image_frame.grid(row=0, column=0, sticky="nsw")
            self.camera_buttons_frame.grid(row=0, column=1, sticky="nse")
            self.close_button.grid(row=1, column=0, columnspan=2, sticky="s")
            self.asdfas.pack()
            self.aasdfas.pack()
        else:
            self.withdraw()
            self.open_button.pack_forget()
            self.close_button.pack_forget()

    def rearrange(self):
        self.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, self.heighth))
        self.opened = False
    
    def interact_camera(self, dying_in_fire):
        if dying_in_fire:
            self.geometry("%dx%d+%d+%d" % (self.width, self.height, 0, 0))
            self.opened = True
            self.deiconify()
        else:
            self.geometry("%dx%d+%d+%d" % (self.width, self.height, self.widthh, self.heighth))
            self.opened = False
            self.withdraw()

left_door = Door(window_width // 4, window_height, 0, 0, "door.png", "left")
right_door = Door(window_width // 4, window_height, window_width // 4 * 3, 0, "door.png", "right")

camera = Camera()

start_button = tk.Button(window, text="시작", command=lambda: change_scene(classifryer["menu"], classifryer["game"]))
suicide_button = tk.Button(window, text="죽기", command=window.destroy)

hell_button = tk.Button(game_top, text="지옥가기", command=lambda: change_scene(classifryer["game"], classifryer["menu"]))

start_button.pack()
suicide_button.pack()

classifryer = {"menu": [window, start_button, suicide_button], "game": [game_top, left_door, right_door, camera, hell_button]}

window.mainloop()
