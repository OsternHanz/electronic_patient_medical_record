from tkinter import *
import tkinter.ttk as ttk

def fun():
    pass

def change():
    prt=part.get()
    frm=form.get()
    parts=dict_part.get(prt)
    color=dict_color.get(frm)
    dict_partcolor[parts]=color
    canvas.delete("all")
    canvas.create_oval(200, 10, 300, 110, outline="white", fill=f'{dict_partcolor.get("head")}', width=1)#head
    canvas.create_rectangle(235, 105, 265, 120, outline="white", fill=f'{dict_partcolor.get("neck")}', width=1)#neck
    canvas.create_rectangle(200, 120, 300, 195, outline="white", fill=f'{dict_partcolor.get("chest")}', width=1)#chest
    canvas.create_rectangle(200, 195, 300, 270, outline="white", fill=f'{dict_partcolor.get("stomach")}', width=1)#stomach
    canvas.create_rectangle(170, 120, 200, 195, outline="white", fill=f'{dict_partcolor.get("r_shoulder")}', width=1)#r_shoulder
    canvas.create_rectangle(170, 195, 200, 270, outline="white", fill=f'{dict_partcolor.get("r_wrist")}', width=1)#r_wrist
    canvas.create_rectangle(170, 270, 200, 300, outline="white", fill=f'{dict_partcolor.get("r_hand")}', width=1)#r_hand
    canvas.create_rectangle(300, 120, 330, 195, outline="white", fill=f'{dict_partcolor.get("l_shoulder")}', width=1)#l_shoulder
    canvas.create_rectangle(300, 195, 330, 270, outline="white", fill=f'{dict_partcolor.get("l_wrist")}', width=1)#l_wrist
    canvas.create_rectangle(300, 270, 330, 300, outline="white", fill=f'{dict_partcolor.get("l_hand")}', width=1)#l_hand
    canvas.create_rectangle(200, 270, 300, 300, outline="white", fill=f'{dict_partcolor.get("pelvis")}', width=1)#pelvis
    canvas.create_rectangle(200, 300, 250, 375, outline="white", fill=f'{dict_partcolor.get("r_hip")}', width=1)#r_hip
    canvas.create_rectangle(200, 375, 250, 450, outline="white", fill=f'{dict_partcolor.get("r_shin")}', width=1)#r_shin
    canvas.create_rectangle(200, 450, 250, 480, outline="white", fill=f'{dict_partcolor.get("r_foot")}', width=1)#r_foot
    canvas.create_rectangle(250, 300, 300, 375, outline="white", fill=f'{dict_partcolor.get("l_hip")}', width=1)#l_hip
    canvas.create_rectangle(250, 375, 300, 450, outline="white", fill=f'{dict_partcolor.get("l_shin")}', width=1)#l_shin
    canvas.create_rectangle(250, 450, 300, 480, outline="white", fill=f'{dict_partcolor.get("l_foot")}', width=1)#l_foot
    print(dict_partcolor)
    
root=Tk()
canvas=Canvas(bg="white", width=500, height=500)
canvas.pack(anchor="center", expand="1")
canvas.create_oval(200, 10, 300, 110, outline="white", fill="black", width=1)#head
canvas.create_rectangle(235, 105, 265, 120, outline="white", fill="black", width=1)#neck
canvas.create_rectangle(200, 120, 300, 195, outline="white", fill="black", width=1)#chest
canvas.create_rectangle(200, 195, 300, 270, outline="white", fill="black", width=1)#stomach
canvas.create_rectangle(170, 120, 200, 195, outline="white", fill="black", width=1)#r_shoulder
canvas.create_rectangle(170, 195, 200, 270, outline="white", fill="black", width=1)#r_wrist
canvas.create_rectangle(170, 270, 200, 300, outline="white", fill="black", width=1)#r_hand
canvas.create_rectangle(300, 120, 330, 195, outline="white", fill="black", width=1)#l_shoulder
canvas.create_rectangle(300, 195, 330, 270, outline="white", fill="black", width=1)#l_wrist
canvas.create_rectangle(300, 270, 330, 300, outline="white", fill="black", width=1)#l_hand
canvas.create_rectangle(200, 270, 300, 300, outline="white", fill="black", width=1)#pelvis
canvas.create_rectangle(200, 300, 250, 375, outline="white", fill="black", width=1)#r_hip
canvas.create_rectangle(200, 375, 250, 450, outline="white", fill="black", width=1)#r_shin
canvas.create_rectangle(200, 450, 250, 480, outline="white", fill="black", width=1)#r_foot
canvas.create_rectangle(250, 300, 300, 375, outline="white", fill="black", width=1)#l_hip
canvas.create_rectangle(250, 375, 300, 450, outline="white", fill="black", width=1)#l_shin
canvas.create_rectangle(250, 450, 300, 480, outline="white", fill="black", width=1)#l_foot
dict_partcolor={
    "head":"green", "neck":"green", "chest":"green", "stomach":"green", "r_shoulder":"green",
    "r_wrist":"green", "r_hand":"green", "l_shoulder":"green", "l_wrist":"green", "l_hand":"green",
    "pelvis":"green", "r_hip":"green", "r_shin":"green", "r_foot":"green", "l_hip":"green",
    "l_shin":"green", "l_foot":"green",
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
part=ttk.Combobox()
part['values']=parts
part['state']='readonly'
part.pack(anchor='nw', pady=5)
forms=("нормальная форма", "легкая форма", "средняя форма", "тяжелая/неизлечимая форма", "хроническая форма", "отсутствие частей/мертвые части")
form=ttk.Combobox()
form['values']=forms
form['state']='readonly'
form.pack(anchor='nw', pady=5)
btn=ttk.Button(text="Применить", command=change)
btn.pack(anchor='nw', pady=5)
root.mainloop()
