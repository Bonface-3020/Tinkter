import tkinter as tk
from tkinter import messagebox

def claculate_notes():
    try:
        amount=int(entry_amount.get())
        if amount%50!=0:
            messagebox.showerror("Invalid", "Amount must be a multiple of 50")
            return
        notes_1000=amount//1000
        amount%=1000
        notes_500=amount//500
        amount%=500
        notes_100=amount//100
        amount%=100
        notes_50=amount//50
        amount%=50

        result=(
            f"1000s:{notes_1000}\n"
            f"500s:{notes_500}\n"
            f"100s:{notes_100}\n"
            f"50s:{notes_50}\n"
        )
        label_result.config(text=result)
    except ValueError:
        messagebox.showerror("Invalid", "please enter a valid amount!!")
root=tk.Tk()
root.title("Denomination Calculator")
tk.Label(root,text="Enter Amount").grid(row=0,column=0,padx=10,pady=10)
entry_amount=tk.Entry(root)
entry_amount.grid(row=0, column=1, padx=10, pady=10)
tk.Button(root,text="Calculate", command=claculate_notes).grid(row=1,column=0,columnspan=2,pady=10)

label_result=tk.Label(root,text="",font=("Arial",12))
label_result.grid(row=2,column=0,columnspan=2,pady=10)

root.mainloop()


