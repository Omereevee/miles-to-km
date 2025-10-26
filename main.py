from tkinter import *

window = Tk()
window.title("mile to km calculator")
window.config(padx=20,pady=20)


#functionality

def calculate():
    kms.config( text= int(miles_input.get()) * 1.609 )

# creating the things

miles_input = Entry()
miles_input.grid(row=1,column=2)

miles_label = Label(text="Miles", font=("Arial", 15, "bold"))
miles_label.grid(row=1,column=3)
miles_label.config(padx=10,pady=10)

equeal_label = Label(text="is = to: ", font=("Arial", 15, "bold"))
equeal_label.grid(row=2,column=1)

kms = Label(text=f"0", font=("Arial", 15, "bold"))
kms.grid(row=2,column=2)

km_label = Label(text=f"km", font=("Arial", 15, "bold"))
km_label.grid(row=2,column=3)

button = Button(text="calculate",command=calculate)
button.grid(row=3,column=2)
button.config(padx=10,pady=10)


window.mainloop()
