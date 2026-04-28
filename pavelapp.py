import mouse as m
import time as t 
import tkinter as tk
import webbrowser

window = tk.Tk()

def but_press():
    
    webbrowser.open("https://www.instagram.com/reels/")
    t.sleep(2)
    m.move(400,500)
    t.sleep(2)
    m.click()

    while True:
        m.wheel(-1)
        t.sleep(5)

    

window.geometry("200x200")

button = tk.Button(window, 
                   text="Start", 
                   command=but_press,
                   activebackground="blue", 
                   activeforeground="white",
                   anchor="center",
                   bd=3,
                   bg="lightgray",
                   cursor="hand2",
                   disabledforeground="gray",
                   fg="black",
                   font=("Arial", 12),
)


button.pack(padx=20, pady=20)



window.mainloop()


