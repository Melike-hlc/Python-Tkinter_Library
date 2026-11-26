from tkinter import *

def doSomething(event):
    #print("You pressed: " + event.keysym)
    label.config(text=event.keysym)

window = Tk()

window.bind("<Key>",doSomething) # bind(event,function)

label = Label(window,font=("Helvetica",100))
label.pack()

window.mainloop()