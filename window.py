from tkinter import *

window = Tk()

window.title("My first GUI")
window.geometry("420x420")
window.config(background="blue")

icon= PhotoImage(file='yeni_resim.png')
window.iconphoto(True, icon)

window.mainloop()






