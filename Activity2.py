from tkinter import*
from tkinter import messagebox
window=Tk()
window.title("Denomination Calculater")
window.geometry("600x400")
window.configure(bg="light blue")
l1=Label(window,text="Welcome to denomination counter application",bg="light blue")
l1.place(relx=0.5,y=340,anchor=CENTER)
def messsage():
    msg_box=messagebox.showinfo("Alert","Do you want to count the denomination ")
    if msg_box=="ok":
        topwin()
btn1=Button(window,text="lets get started",command=messsage,bg="brown",fg="white")
btn1.place(x=260,y=360)
def topwin():
    top=Toplevel()
    top.title("denomination calculator")
    top.geometry("650x450")
    top.configure(bg="light grey")
    lb2=Label(top,text="Enter total amount",bg="light grey")
    entry=Entry(top)
    le1=Label(top,text="2000",bg="light grey")
    le2=Label(top,text="500",bg="light grey")
    le3=Label(top,text="100",bg="light grey")
    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
    def calculator():
        try:
            global amount
            amount=int(entry.get())
            note2000=amount//2000
            amount=amount%2000
            note500=amount//500
            amount=amount%500
            note100=amount//100
            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)
            t1.insert(END,str(note2000))
            t2.insert(END,str(note500))
            t3.insert(END,str(note100))
        except ValueError:
            messagebox.showerror("Error","please enter a valid number")
    bt1=Button(top,text="calculate",command=calculator,bg="brown",fg="white")
    l1.place(x=230,y=50)
    entry.place(x=200,y=80)
    bt1.place(x=240,y=120)
    le1.place(x=180,y=200)
    le2.place(x=180,y=230)
    le3.place(x=180,y=260)
    t1.place(x=270,y=200)
    t2.place(x=270,y=230) 
    t3.place(x=270,y=260)
    top.mainloop()
window.mainloop()  