from tkinter import*
window=Tk()
window.geometry("400x300")
window.title("Main window")
def topwin():
    top=Toplevel()
    top.geometry("180x100")
    top.title("Toplevel window")
    l1=Label(top,text="This is toplevel window ")
    l1.pack()
    top.mainloop()
btn=Button(window,text="click here to open another window",command=topwin)
btn.pack()
window.mainloop()