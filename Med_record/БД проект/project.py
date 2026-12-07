import sqlite3
import tkinter as tk
import tkinter.ttk as ttk
from tkinter.messagebox import showerror, showwarning, showinfo

def filtr():
    filtr_win=tk.Toplevel()
    filtr_win.grab_set()
    filtr_win.geometry("500x300")
    filtr_text=ttk.Label(filtr_win, text="Фильтровать:")
    filtr_text.place(x=0, y=100)
    columns=('Номер приема', 'Врач', "Дата", "Время", "Жалоба", "Диагноз", "Система",
             "Часть тела", "Лечение", "Форма заболевания")
    column=ttk.Combobox(filtr_win)
    column['values']=columns
    column['state']='readonly'
    column.place(x=100, y=100)
    filtr_pole=ttk.Entry(filtr_win)
    filtr_pole.place(x=300, y=100)
    ready=ttk.Button(filtr_win, text="Применить", command=lambda: [find("", "", dict_col.get(f"{column.get()}"), filtr_pole.get(), "", "", ""), filtr_win.destroy()])
    ready.place(x=50, y=150)

def sort():
    sort_win=tk.Toplevel()
    sort_win.grab_set()
    sort_win.geometry("500x300")
    sort_text=ttk.Label(sort_win, text="Сортировать:")
    sort_text.place(x=0, y=100)
    columns=('Номер приема', 'Врач', "Дата", "Время", "Жалоба", "Диагноз", "Система",
             "Часть тела", "Лечение", "Форма заболевания")
    column=ttk.Combobox(sort_win)
    column['values']=columns
    column['state']='readonly'
    column.place(x=100, y=100)
    orders=("По возрастанию", "По убыванию")
    order=ttk.Combobox(sort_win)
    order['values']=orders
    order['state']='readonly'
    order.place(x=300, y=100)
    ready=ttk.Button(sort_win, text="Применить", command=lambda: [find(dict_col.get(f"{column.get()}"), dict_order.get(f"{order.get()}"), "", "", "", "", ""), sort_win.destroy()])
    ready.place(x=50, y=150)

def win():
    #des("FIO", "Врач")
    log=login.get()
    pas=password.get()
    r=role.get()
    dict_role={"Врач":"doctor", "Пациент":"patient"}
    with sqlite3.connect('project.db') as connection:
        cursor=connection.cursor()
        cursor.execute(f"SELECT * FROM {dict_role.get(r)}")
        for row in cursor.fetchall():
            if (log in row) and (pas in row):
                afto=True
                name=row[1]
                break
            else:
                afto=False
        if afto:
            des(name, r)
        else:
            showerror(title="Ошибка", message="Такой учетной записи не существует")

def des(name, r):
    root.destroy()
    global new_root
    new_root=tk.Tk()
    new_root.geometry("600x500")
    new_root.option_add("*tearOff", tk.FALSE)
    '''if r=="Врач":
        main_menu = tk.Menu(new_root)
        file_menu=tk.Menu(new_root)
        main_menu.add_command(label="Пациенты")
        main_menu.add_command(label="Обследования")
        main_menu.add_command(label="Приемы")
        file_menu.add_cascade(label="Вставить", menu=main_menu)
        file_menu.add_cascade(label="Удалить", menu=main_menu)
        file_menu.add_cascade(label="Обновить", menu=main_menu)
        new_root.config(menu=file_menu)'''
    global poisk
    poisk=ttk.Entry(new_root)
    poisk.place(x=0, y=30)
    poisk_btn=ttk.Button(new_root, text="Поиск", command=lambda: find("", "", "", "", "", "", ""))
    poisk_btn.place(x=100, y=30)
    uchet=ttk.Label(new_root, text=f"{name} | {r}")
    uchet.place(x=0, y=0)
    sort_btn=ttk.Button(new_root, text="Сортировать", command=sort)
    sort_btn.place(x=200, y=30)
    filtr_btn=ttk.Button(new_root, text="Фильтровать", command=filtr)
    filtr_btn.place(x=300, y=30)
    new_root.mainloop()
        
def smt(a ,b, c):
    print(a ,b, c)

def find(sort_col, sort_order, filtr_col, filtr_where, a, b, c):
    fio=poisk.get()
    with sqlite3.connect('project.db') as connection:
        cursor=connection.cursor()
        cursor.execute(f"SELECT * FROM patient")
        for row in cursor.fetchall():
            if fio in row:
                global id_p
                id_p=row[0]
                break
        global titlestory
        try:
            titlestory.destroy()
        except:
            print("d")
        try:
            original=f"""select pr_id, doctor.FIO, date, time, complaint, priem.diagnosis, type_sys, place, medicine, form from priem, doctor, system  
                where priem.d_id=doctor.d_id and priem.diagnosis=system.diagnosis and p_id={int(id_p)}"""
            if sort_col!="" and sort_order!="":
                original+=f""" order by {sort_col} {sort_order}"""
            if filtr_col!="" and filtr_where!="":
                original+=f""" and {filtr_col}="{filtr_where}" """
            if a!="" and b!="" and c!="":
                original+=f""" and type_sys="{a}" and place="{b}" and form="{c}" """
            print(original)
            cursor.execute(original)
            titlestory=ttk.LabelFrame(new_root, text=f"История: {fio}")
            scrollbar = ttk.Scrollbar(titlestory, orient="vertical")
            scrollbar.pack(side='right', fill='x')
            titlestory.place(x=0, y=60)
            space=ttk.Label(titlestory, text="="*30)
            space.pack(anchor="nw")
            cursor1=connection.cursor()
            for row in cursor.fetchall():
                number=ttk.Label(titlestory, text=f"№ приема: {row[0]}")
                number.pack(anchor="nw")
                doctor=ttk.Label(titlestory, text=f"Лечащий врач: {row[1]}")
                doctor.pack(anchor="nw")
                datetime=ttk.Label(titlestory, text=f"Дата и время приема: {row[2]} : {row[3]}")
                datetime.pack(anchor="nw")
                complaint=ttk.Label(titlestory, text=f"Жалоба: {row[4]}")
                complaint.pack(anchor="nw")
                diagnosis=ttk.Label(titlestory, text=f"Диагноз: {row[5]}")
                diagnosis.pack(anchor="nw")
                typer=ttk.Label(titlestory, text=f"Система: {row[6]}")
                typer.pack(anchor="nw")
                place=ttk.Label(titlestory, text=f"Часть тела: {row[7]}")
                place.pack(anchor="nw")
                medicine=ttk.Label(titlestory, text=f"Лечение: {row[8]}")
                medicine.pack(anchor="nw")
                form=ttk.Label(titlestory, text=f"Форма заболевания: {row[9]}")
                form.pack(anchor="nw")
                space=ttk.Label(titlestory, text="="*30)
                space.pack(anchor="nw")
            btn_menu=ttk.LabelFrame(new_root, text="Анатомическая карта по системам")
            btn_menu.place(x=350, y=100)
            btn_skin=ttk.Button(btn_menu, text="Кожа", command=lambda : maper("кожа"))
            btn_skin.pack(anchor="n", pady=5)
            btn_skin=ttk.Button(btn_menu, text="Мышцы", command=lambda : maper("мышца"))
            btn_skin.pack(anchor="n", pady=5)
            btn_skin=ttk.Button(btn_menu, text="Органы", command=lambda : maper("орган"))
            btn_skin.pack(anchor="n", pady=5)
            btn_skin=ttk.Button(btn_menu, text="Скелет", command=lambda : maper("кость"))
            btn_skin.pack(anchor="n", pady=5)
        except:
            showerror(title="Ошибка", message="Такого приема с таким человеком нет")
        
def maper(type_sys):
    window=tk.Toplevel()
    window.grab_set()
    canvas=tk.Canvas(window, bg="white", width=500, height=500)
    canvas.pack(anchor="center", expand="1")
    with sqlite3.connect('project.db') as connection:
        cursor = connection.cursor()
        cursor.execute(f"""select system.diagnosis, place, form from system, priem where system.diagnosis in(select diagnosis from priem where p_id={int(id_p)}) and system.type_sys="{type_sys}" and system.diagnosis=priem.diagnosis""")
        parts=[]
        forms=[]
        for row in cursor.fetchall():
            parts.append(row[1])
            forms.append(row[2])
        for i in range(len(parts)):
            part=dict_part.get(parts[i])
            form=dict_color.get(forms[i])
            dict_partcolor[part]=form
    head=canvas.create_oval(200, 10, 300, 110, outline="white", fill=f'{dict_partcolor.get("head")}', width=1)#head
    color1=dict_partcolor.get("head")
    canvas.tag_bind(head, '<Button-1>', lambda event: find("", "", "", "", type_sys, "голова", list(dict_color.keys())[list(dict_color.values()).index(color1)]))
    head=ttk.Label(canvas, text="голова")
    head.config(background=f'{dict_partcolor.get("head")}')
    head.place(x=220, y=40)
    neck=canvas.create_rectangle(235, 105, 265, 120, outline="white", fill=f'{dict_partcolor.get("neck")}', width=1)#neck
    color2=dict_partcolor.get("neck")
    canvas.tag_bind(neck, '<Button-1>', lambda event: find("", "", "", "", type_sys, "шея", list(dict_color.keys())[list(dict_color.values()).index(color2)]))
    neck=ttk.Label(canvas, text="шея")
    neck.config(background=f'white')
    neck.place(x=190, y=100)
    chest=canvas.create_rectangle(200, 120, 300, 195, outline="white", fill=f'{dict_partcolor.get("chest")}', width=1)#chest
    color3=dict_partcolor.get("chest")
    canvas.tag_bind(chest, '<Button-1>', lambda event: find("", "", "", "", type_sys, "грудь", list(dict_color.keys())[list(dict_color.values()).index(color3)]))
    chest=ttk.Label(canvas, text="грудь")
    chest.config(background=f'{dict_partcolor.get("chest")}')
    chest.place(x=240, y=150)
    stomach=canvas.create_rectangle(200, 195, 300, 270, outline="white", fill=f'{dict_partcolor.get("stomach")}', width=1)#stomach
    color4=dict_partcolor.get("stomach")
    canvas.tag_bind(stomach, '<Button-1>', lambda event: find("", "", "", "", type_sys, "живот", list(dict_color.keys())[list(dict_color.values()).index(color4)]))
    stomach=ttk.Label(canvas, text="живот")
    stomach.config(background=f'{dict_partcolor.get("stomach")}')
    stomach.place(x=240, y=210)
    r_shoulder=canvas.create_rectangle(170, 120, 200, 195, outline="white", fill=f'{dict_partcolor.get("r_shoulder")}', width=1)#r_shoulder
    color5=dict_partcolor.get("r_shoulder")
    canvas.tag_bind(r_shoulder, '<Button-1>', lambda event: find("", "", "", "", type_sys, "правое плечо", list(dict_color.keys())[list(dict_color.values()).index(color5)]))
    r_shoulder=ttk.Label(canvas, text="правое плечо")
    r_shoulder.config(background=f'white')
    r_shoulder.place(x=80, y=130)
    r_wrist=canvas.create_rectangle(170, 195, 200, 270, outline="white", fill=f'{dict_partcolor.get("r_wrist")}', width=1)#r_wrist
    color6=dict_partcolor.get("r_wrist")
    canvas.tag_bind(r_wrist, '<Button-1>', lambda event: find("", "", "", "", type_sys, "правое запястье", list(dict_color.keys())[list(dict_color.values()).index(color6)]))
    r_wrist=ttk.Label(canvas, text="правое запястье")
    r_wrist.config(background=f'white')
    r_wrist.place(x=70, y=210)
    r_hand=canvas.create_rectangle(170, 270, 200, 300, outline="white", fill=f'{dict_partcolor.get("r_hand")}', width=1)#r_hand
    color7=dict_partcolor.get("r_hand")
    canvas.tag_bind(r_hand, '<Button-1>', lambda event: find("", "", "", "", type_sys, "правая ладонь", list(dict_color.keys())[list(dict_color.values()).index(color7)]))
    r_hand=ttk.Label(canvas, text="правая ладонь")
    r_hand.config(background=f'white')
    r_hand.place(x=80, y=280)
    l_shoulder=canvas.create_rectangle(300, 120, 330, 195, outline="white", fill=f'{dict_partcolor.get("l_shoulder")}', width=1)#l_shoulder
    color8=dict_partcolor.get("l_shoulder")
    canvas.tag_bind(l_shoulder, '<Button-1>', lambda event: find("", "", "", "", type_sys, "левое плечо", list(dict_color.keys())[list(dict_color.values()).index(color8)]))
    l_shoulder=ttk.Label(canvas, text="левое плечо")
    l_shoulder.config(background=f'white')
    l_shoulder.place(x=350, y=130)
    l_wrist=canvas.create_rectangle(300, 195, 330, 270, outline="white", fill=f'{dict_partcolor.get("l_wrist")}', width=1)#l_wrist
    color9=dict_partcolor.get("l_wrist")
    canvas.tag_bind(l_wrist, '<Button-1>', lambda event: find("", "", "", "", type_sys, "левое запястье", list(dict_color.keys())[list(dict_color.values()).index(color9)]))
    l_wrist=ttk.Label(canvas, text="левое запястье")
    l_wrist.config(background=f'white')
    l_wrist.place(x=350, y=210)
    l_hand=canvas.create_rectangle(300, 270, 330, 300, outline="white", fill=f'{dict_partcolor.get("l_hand")}', width=1)#l_hand
    color10=dict_partcolor.get("l_hand")
    canvas.tag_bind(l_hand, '<Button-1>', lambda event: find("", "", "", "", type_sys, "левая ладонь", list(dict_color.keys())[list(dict_color.values()).index(color10)]))
    l_hand=ttk.Label(canvas, text="левая ладонь")
    l_hand.config(background=f'white')
    l_hand.place(x=350, y=280)
    pelvis=canvas.create_rectangle(200, 270, 300, 300, outline="white", fill=f'{dict_partcolor.get("pelvis")}', width=1)#pelvis
    color11=dict_partcolor.get("pelvis")
    canvas.tag_bind(pelvis, '<Button-1>', lambda event: find("", "", "", "", type_sys, "таз", list(dict_color.keys())[list(dict_color.values()).index(color11)]))
    pelvis=ttk.Label(canvas, text="таз")
    pelvis.config(background=f'{dict_partcolor.get("pelvis")}')
    pelvis.place(x=230, y=275)
    r_hip=canvas.create_rectangle(200, 300, 250, 375, outline="white", fill=f'{dict_partcolor.get("r_hip")}', width=1)#r_hip
    color12=dict_partcolor.get("r_hip")
    canvas.tag_bind(r_hip, '<Button-1>', lambda event: find("", "", "", "", type_sys, "правое бедро", list(dict_color.keys())[list(dict_color.values()).index(color12)]))
    r_hip=ttk.Label(canvas, text="правое бедро")
    r_hip.config(background=f'white')
    r_hip.place(x=110, y=310)
    r_shin=canvas.create_rectangle(200, 375, 250, 450, outline="white", fill=f'{dict_partcolor.get("r_shin")}', width=1)#r_shin
    color13=dict_partcolor.get("r_shin")
    canvas.tag_bind(r_shin, '<Button-1>', lambda event: find("", "", "", "", type_sys, "правая голень", list(dict_color.keys())[list(dict_color.values()).index(color13)]))
    r_shin=ttk.Label(canvas, text="правая голень")
    r_shin.config(background=f'white')
    r_shin.place(x=110, y=390)
    r_foot=canvas.create_rectangle(200, 450, 250, 480, outline="white", fill=f'{dict_partcolor.get("r_foot")}', width=1)#r_foot
    color14=dict_partcolor.get("r_foot")
    canvas.tag_bind(r_foot, '<Button-1>', lambda event: find("", "", "", "", type_sys, "правая стопа", list(dict_color.keys())[list(dict_color.values()).index(color14)]))
    r_foot=ttk.Label(canvas, text="правая стопа")
    r_foot.config(background=f'white')
    r_foot.place(x=110, y=460)
    l_hip=canvas.create_rectangle(250, 300, 300, 375, outline="white", fill=f'{dict_partcolor.get("l_hip")}', width=1)#l_hip
    color15=dict_partcolor.get("l_hip")
    canvas.tag_bind(l_hip, '<Button-1>', lambda event: find("", "", "", "", type_sys, "левое бедро", list(dict_color.keys())[list(dict_color.values()).index(color15)]))
    l_hip=ttk.Label(canvas, text="левое бедро")
    l_hip.config(background=f'white')
    l_hip.place(x=320, y=310)
    l_shin=canvas.create_rectangle(250, 375, 300, 450, outline="white", fill=f'{dict_partcolor.get("l_shin")}', width=1)#l_shin
    color16=dict_partcolor.get("l_shin")
    canvas.tag_bind(l_shin, '<Button-1>', lambda event: find("", "", "", "", type_sys, "левая голень", list(dict_color.keys())[list(dict_color.values()).index(color16)]))
    l_shin=ttk.Label(canvas, text="левая голень")
    l_shin.config(background=f'white')
    l_shin.place(x=320, y=390)
    l_foot=canvas.create_rectangle(250, 450, 300, 480, outline="white", fill=f'{dict_partcolor.get("l_foot")}', width=1)#l_foot
    color17=dict_partcolor.get("l_foot")
    canvas.tag_bind(l_foot, '<Button-1>', lambda event: find("", "", "", "", type_sys, "левая стопа", list(dict_color.keys())[list(dict_color.values()).index(color17)]))
    l_foot=ttk.Label(canvas, text="левая стопа")
    l_foot.config(background=f'white')
    l_foot.place(x=320, y=460)
    for i in range(len(parts)):
        part=dict_part.get(parts[i])
        dict_partcolor[part]="green"
    print(dict_partcolor)       

        
dict_col={"Номер приема":"pr_id", "Врач":"doctor.FIO", "Дата":"date", "Время":"time", "Жалоба":"complaint",
          "Диагноз":"priem.diagnosis", "Система":"type_sys", "Часть тела":"place", "Лечение":"medicine", "Форма заболевания":"form"}
dict_order={"По возрастанию":"ASC", "По убыванию":"DESC"}
dict_partcolor={
    "head":"green", "neck":"green", "chest":"green", "stomach":"green", "r_shoulder":"green",
    "r_wrist":"green", "r_hand":"green", "l_shoulder":"green", "l_wrist":"green", "l_hand":"green",
    "pelvis":"green", "r_hip":"green", "r_shin":"green", "r_foot":"green", "l_hip":"green",
    "l_shin":"green", "l_foot":"green"
    }
dict_part={
    "голова":"head", "шея":"neck", "грудь":"chest", "живот":"stomach", "правое плечо":"r_shoulder",
    "правое запястье":"r_wrist", "правая кисть":"r_hand", "левое плечо":"l_shoulder", "левое запястье":"l_wrist", "левая кисть":"l_hand",
    "таз":"pelvis", "правое бедро":"r_hip", "правая голень":"r_shin", "правая ступня":"r_foot", "левое бедро":"l_hip",
    "левая голень":"l_shin", "левая ступня":"l_foot"
    }
dict_color={
    "нормальная форма":"green", "легкая форма":"yellow", "средняя форма":"orange", "тяжелая/неизлечимая форма":"red", "хроническая форма":"purple",
    "отсутствие частей/мертвые части":"black"
    }
parts=(
    "голова", "шея", "грудь", "живот", "правое плечо",
    "правое запястье", "правая кисть", "левое плечо", "левое запястье", "левая кисть",
    "таз", "правое бедро", "правая голень", "правая ступня", "левое бедро",
    "левая голень", "левая ступня"
    )
root=tk.Tk()
root.geometry("200x200")
title=ttk.Label(text="Авторизация")
title.pack(anchor="n")
login=ttk.Entry()
login.pack(anchor="n", pady=5)
password=ttk.Entry(show="*")
password.pack(anchor="n", pady=5)
roles=('Пациент', 'Врач')
role=ttk.Combobox(root)
role['values']=roles
role['state']='readonly'
role.pack(anchor="n", pady=5)
afto=ttk.Button(text="Войти", command=win)
afto.pack(anchor="n", pady=5)
root.mainloop()
