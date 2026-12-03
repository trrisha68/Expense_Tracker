import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image
import customtkinter as ctk     #advance version of tkinter 

#code start
m=ctk.CTk()
m.title("Tryzz Expense Tracker")
m.geometry("1200x750")
m.configure(fg_color="#F8F5EF")

#sid-bar design
side_bar=ctk.CTkFrame(m,width=220,corner_radius=0,fg_color="#193D2B")
side_bar.pack(side="left",fill="y")
side_bar.pack_propagate(False)


#side bar buttons 
#leaf image

icon1 = ctk.CTkImage(
    light_image=Image.open("leaf.png"),
    size=(100, 100)
)
label3 = ctk.CTkLabel(side_bar,text="",image=icon1)
label3.pack(pady=25)

#buttons
#we can also use loop here
btn1=ctk.CTkButton(side_bar,text="🏠 Home",font=("Vintage",18,"bold"),text_color="#fff",fg_color="transparent",hover_color="#355C43",anchor="w")
btn2=ctk.CTkButton(side_bar,text="📑 Plans",font=("Vintage",18,"bold"),text_color="#fff", fg_color="transparent",hover_color="#355C43",anchor="w")
btn3=ctk.CTkButton(side_bar,text="📈 Track",font=("Vintage",18,"bold"),text_color="#fff", fg_color="transparent",hover_color="#355C43",anchor="w")
btn4=ctk.CTkButton(side_bar,text="🎯 Goal",font=("Vintage",18,"bold"),text_color="#fff", fg_color="transparent",hover_color="#355C43",anchor="w")
btn5=ctk.CTkButton(side_bar,text="💰 Budget",font=("Vintage",18,"bold"),text_color="#fff",fg_color="transparent",hover_color="#355C43",anchor="w")
btn6=ctk.CTkButton(side_bar,text="🍴 Meals",font=("Vintage",18,"bold"),text_color="#fff",fg_color="transparent",hover_color="#355C43",anchor="w")
btn7=ctk.CTkButton(side_bar,text="🏢 Habits",font=("Vintage",18,"bold"),text_color="#fff",fg_color="transparent",hover_color="#355C43",anchor="w")
btn8=ctk.CTkButton(side_bar,text="📖 Journal",font=("Vintage",18,"bold"),text_color="#fff",fg_color="transparent",hover_color="#355C43",anchor="w")
btn9=ctk.CTkButton(side_bar,text="📑 Notes",font=("Vintage",18,"bold"),text_color="#fff",fg_color="transparent",hover_color="#355C43",anchor="w")

btn1.pack(fill="x", padx=10, pady=4)
btn2.pack(fill="x", padx=10, pady=4)
btn3.pack(fill="x", padx=10, pady=4)
btn4.pack(fill="x", padx=10, pady=4)
btn5.pack(fill="x", padx=10, pady=4)
btn6.pack(fill="x", padx=10, pady=4)
btn7.pack(fill="x", padx=10, pady=4)
btn8.pack(fill="x", padx=10, pady=4)
btn9.pack(fill="x", padx=10, pady=4)

#profile picture in side-bar
icon2 = ctk.CTkImage(
    light_image=Image.open("logo.png"),
    size=(70, 70)
)
label4 = ctk.CTkLabel(side_bar,text="",image=icon2)
label4.pack(pady=10)
label5 = ctk.CTkLabel(side_bar,text="Keep Going, you've got this!",font=("vintage",15), text_color="gray")
label5.pack(pady=5)

# main page 
main = ctk.CTkFrame(
    m,
    fg_color="#F8F5EF"
)

main.pack(
    side="right",
    fill="both",
    expand=True
)
# fist text
label = ctk.CTkLabel(
    main,
    text="No Spend Challenge",
    font=("Georgia", 25, "bold"),
    text_color="#193D2B"
)

label.pack(pady=15)

# second text
label1 = ctk.CTkLabel(
    main,
    text="Spend Mindfully. Save Intentionally. See the Difference",
    font=("Georgia", 18),
    text_color="gray"
)

label1.pack(pady=15)

#notification icon
icon = ctk.CTkImage(
    light_image=Image.open("notification.png"),
    size=(25, 25)
)
label2 = ctk.CTkLabel(m,text="",image=icon)
label2.pack(pady=10)


# Cards Container
cards_frame = ctk.CTkFrame(
    main,
    fg_color="transparent"
)

cards_frame.pack(fill="x", padx=20, pady=20)


# Challenge Progress Card
progress_card = ctk.CTkFrame(
    cards_frame,
    width=300,
    height=150,
    fg_color="white",
    corner_radius=15
)

progress_card.pack(side="left", padx=10)
progress_card.pack_propagate(False)


ctk.CTkLabel(
    progress_card,
    text="CHALLENGE PROGRESS",
    font=("Arial", 12, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=15, pady=10)


ctk.CTkLabel(
    progress_card,
    text="Day 12 / 30",
    font=("Georgia", 25),
    text_color="#193D2B"
).pack(anchor="w", padx=15)

ctk.CTkLabel(
  progress_card,
  text="You're doing amazing!",
  font=("georgia",15),
  text_color="#193D2B"
).pack()

icon3 = ctk.CTkImage(
    light_image=Image.open("plant.jpg"),
    size=()
)
ctk.CTkLabel(progress_card,text="",image=icon3).pack(pady=10)



bar = ctk.CTkProgressBar(
    progress_card,
    width=250,
    progress_color="#355C43"
)

bar.pack(padx=15, pady=15)
bar.set(0.40)


# Days Remaining Card
days_card = ctk.CTkFrame(
    cards_frame,
    width=300,
    height=150,
    fg_color="white",
    corner_radius=15
)

days_card.pack(side="left", padx=10)
days_card.pack_propagate(False)


ctk.CTkLabel(
    days_card,
    text="DAYS REMAINING",
    font=("Arial", 12, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=15, pady=10)


ctk.CTkLabel(
    days_card,
    text="18",
    font=("Georgia", 32, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=15)


ctk.CTkLabel(
    days_card,
    text="Keep going!",
    text_color="gray"
).pack(anchor="w", padx=15)


m.mainloop()
