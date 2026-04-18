from tkinter import*
from tkinter.ttk import*
from time import strftime
screen=Tk()
screen.title("Digital Clock")

def time():
    time1=strftime("%H:%M:%S %p")
    clock.config(text=time1)
    clock.after(1000,time1)
    
clock=Label(screen,font=("asset",70,"bold"),foreground="white",background="orange")
clock.pack(anchor="center")

time()
screen.mainloop()