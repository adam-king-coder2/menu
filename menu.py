import tkinter as tk
root = tk.Tk()

root.title("simple menu bar")
root.geometry('400x300')

menubar = tk.Menu(root)

file_menu = tk.Menu(menubar,tearoff=0)


def new_file():
    new_window = tk.Toplevel(root)
    new_window.title("file2")
    new_window.geometry('300x400')
    tk.Label(new_window,text= 'this is a new file', font = ("arial",12)).pack(pady=20)


file_menu.add_command(label = "New" , command=new_file)
file_menu.add_separator()
file_menu.add_command(label = "exit" , command=root.destroy)

menubar.add_cascade(label="file", menu=file_menu)

root.config(menu=menubar)





root.mainloop()