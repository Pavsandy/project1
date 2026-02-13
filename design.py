import tkinter as tk
from tkinter.ttk import *
from tkinter import *

root = Tk()
root.title(" Bank App")
root.geometry("650x400")
# first_frame = Frame(root)
# second_frame = Frame(root)

# Первая часть
login_entry = Entry()
login_entry.grid(row=1,column=0,padx=10,pady=10,)
password_entry = Entry()
password_entry.grid(row=2,column=0,padx=10,pady=10)
# Запомнить пароль
# remember_label = Label(text="Запомнить пароль")
# remember_label.grid(row=3,column=0,padx=10,pady=10)
# remember_check = Checkbutton()
# remember_check.grid(row=3,column=1,padx=0,pady=0)
# Авторизация
authorisation_button = Button(root,text="Авторизоваться")
authorisation_button.grid(row=5,column=0,padx=10,pady=10)
# Регистрация
registration_label = Label(text="Ещё незарегистрированы ?")
registration_label.grid(row=6,column=0,padx=10,pady=10)

registration_button = Button(root,text="Зарегистрироваться")
registration_button.grid(row=7,column=0,padx=10,pady=10)

# Надписи
smart_label_part_1 = Label(text="Умная система переводов",font="Arial 14 bold")
smart_label_part_1.grid(row=1,column=1,padx=10,pady=10,columnspan=2)
smart_label_part_2 = Label(text="С внедрением современных ИИ",font="Arial 10 bold")
smart_label_part_2.grid(row=2,column=1,padx=10,pady=10,columnspan=2)
# Ввод данных
code_card = Entry()
code_card.grid(row=3,column=1,padx=10,pady=10,columnspan=2)
date_card = Entry()
date_card.grid(row=4,column=1,padx=10,pady=10)
cvv_card = Entry()
cvv_card.grid(row=4,column=2,padx=10,pady=10)
# Ввод данных
translation_sum_text = Label(text="Cумма перевода")
translation_sum_text.grid(row=5,column=1,padx=10,pady=10)
translation_sum = Entry()
translation_sum.grid(row=6,column=1,padx=10,pady=10)
translation_text = Label(text="Сообщение получателю")
translation_text.grid(row=7,column=1,padx=10,pady=10)
translation_entry = Entry()
translation_entry.grid(row=8,column=1,padx=10,pady=10)

# Картинки
photo1 = PhotoImage(file="Заголовок1.png")
image_label = tk.Label(root, image=photo1)
image_label.grid(row=0,column=0)
# text_dop = Text(root,width=60,height=40)
# text_dop.grid(row=1,column=3)
# photo2 = PhotoImage(file="Компании.png")
# image_label = tk.Label(root, image=photo2)
# image_label.grid(row=3,column=3)
root.mainloop()
