import tkinter as tk
from tkinter import *

root = Tk()
root.title("تسجيل بيانات الطالب")
root.geometry("420x520")
root.config(bg="#e6f4ff")  


title_lbl = Label(root, text="تسجيل بيانات الطالب", font=("Arial", 18, "bold"),
                  bg="#e6f4ff", fg="#005a9e")
title_lbl.pack(pady=10)


form_frame = Frame(root, bg="#e6f4ff")
form_frame.pack(pady=10)


name_lbl = Label(form_frame, text="اسم الطالب:", font=("Arial", 12),
                 bg="#e6f4ff", fg="#003d73")
name_lbl.grid(row=0, column=0, sticky="w", padx=10, pady=5)

name_entry = Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, pady=5)


seat_lbl = Label(form_frame, text="رقم الجلوس:", font=("Arial", 12),
                 bg="#e6f4ff", fg="#003d73")
seat_lbl.grid(row=1, column=0, sticky="w", padx=10, pady=5)

seat_entry = Entry(form_frame, width=30)
seat_entry.grid(row=1, column=1, pady=5)


gender_lbl = Label(form_frame, text="النوع:", font=("Arial", 12),
                   bg="#e6f4ff", fg="#003d73")
gender_lbl.grid(row=2, column=0, sticky="w", padx=10, pady=5)

gender_var = StringVar()

male_rb = Radiobutton(form_frame, text="ذكـر", variable=gender_var, value="ذكر",
                      bg="#e6f4ff")
female_rb = Radiobutton(form_frame, text="أنثى", variable=gender_var, value="أنثى",
                        bg="#e6f4ff")

male_rb.grid(row=2, column=1, sticky="w")
female_rb.grid(row=2, column=1, sticky="e")


sub_lbl = Label(form_frame, text="المــواد:", font=("Arial", 12),
                bg="#e6f4ff", fg="#003d73")
sub_lbl.grid(row=3, column=0, sticky="nw", padx=10, pady=5)

sub_list = Listbox(form_frame, height=5, width=27, selectmode="multiple")
sub_list.grid(row=3, column=1, pady=5)

subjects = ["رياضيات", "فيزياء", "كيمياء", "أحياء", "إنجليزي"]
for s in subjects:
    sub_list.insert(END, s)


hobby_lbl = Label(form_frame, text="الهوايات:", font=("Arial", 12),
                  bg="#e6f4ff", fg="#003d73")
hobby_lbl.grid(row=4, column=0, sticky="nw", padx=10, pady=5)

read_var = IntVar()
sport_var = IntVar()
music_var = IntVar()

read_cb = Checkbutton(form_frame, text="القراءة", variable=read_var, bg="#e6f4ff")
sport_cb = Checkbutton(form_frame, text="الرياضة", variable=sport_var, bg="#e6f4ff")
music_cb = Checkbutton(form_frame, text="الموسيقى", variable=music_var, bg="#e6f4ff")

read_cb.grid(row=4, column=1, sticky="w")
sport_cb.grid(row=4, column=1)
music_cb.grid(row=4, column=1, sticky="e")


notes_lbl = Label(form_frame, text="ملاحظات:", font=("Arial", 12),
                  bg="#e6f4ff", fg="#003d73")
notes_lbl.grid(row=5, column=0, sticky="nw", padx=10, pady=5)

notes_text = Text(form_frame, width=28, height=5)
notes_text.grid(row=5, column=1, pady=5)

def submit_data():
    name = name_entry.get()
    seat = seat_entry.get()
    gender = gender_var.get()

    selected_subs = [sub_list.get(i) for i in sub_list.curselection()]

    hobbies = []
    if read_var.get(): hobbies.append("القراءة")
    if sport_var.get(): hobbies.append("الرياضة")
    if music_var.get(): hobbies.append("الموسيقى")

    notes = notes_text.get("1.0", END).strip()

    print("\n-بيانات الطالب -")
    print("اسم الطالب:", name)
    print("رقم الجلوس:", seat)
    print("النوع:", gender)
    print("المواد:", selected_subs)
    print("الهوايات:", hobbies)
    print("ملاحظات:", notes)
    print("\n")


submit_btn = Button(root, text="تسجيل البيانات", fg="white", bg="#0078d4",
                    font=("Arial", 12, "bold"), command=submit_data,
                    width=15, height=1)
submit_btn.pack(pady=15)


root.mainloop()
