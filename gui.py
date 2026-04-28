import customtkinter as ctk
from constants import *
from PIL import Image
from functions import *

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}") 
        self.title("DoomScrollApp")

        #Instagram Button
        instagram_image = ctk.CTkImage(Image.open(INSTAGRAM_PICTURE),size=(50,50)) # Makes image as ctk image
        self.instagram_button = ctk.CTkButton(self,
                                                command=self.button_press_instagram,
                                                width = 50,
                                                height = 50,
                                                image = instagram_image,
                                                text = "Instagram") # Creates button
        self.instagram_button.grid(row=0, column=0, padx=20, pady=10) # Pack button on screen
        

    # Open instagram function
    def button_press_instagram(self):
        open_instagram()


app = App()
app.mainloop()