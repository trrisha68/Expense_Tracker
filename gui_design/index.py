import customtkinter as ctk
from PIL import Image

# Theme
ctk.set_appearance_mode("light")

# Main Window
m = ctk.CTk()
m.title("Trizz Expense Tracker")
m.geometry("1200x750")
m.configure(fg_color="#F8F5EF")

# ==================================
# SIDEBAR
# ==================================

side_bar = ctk.CTkFrame(
    m,
    width=220,
    corner_radius=0,
    fg_color="#193D2B"
)

side_bar.pack(side="left", fill="y")
side_bar.pack_propagate(False)


# Leaf Image
icon1 = ctk.CTkImage(
    light_image=Image.open("leaf.png"),
    size=(85, 85)
)

label3 = ctk.CTkLabel(
    side_bar,
    text="",
    image=icon1
)

label3.pack(pady=15)


# Sidebar Buttons
menu_items = [
    "🏠  Home",
    "📑  Plans",
    "📈  Track",
    "🎯  Goal",
    "💰  Budget",
    "🍴  Meals",
    "🏢  Habits",
    "📖  Journal",
    "📝  Notes"
]

for item in menu_items:

    btn = ctk.CTkButton(
        side_bar,
        text=item,
        font=("Arial", 15, "bold"),
        text_color="white",
        fg_color="transparent",
        hover_color="#355C43",
        anchor="w",
        height=38,
        corner_radius=8
    )

    btn.pack(fill="x", padx=12, pady=3)


# Profile Image
icon2 = ctk.CTkImage(
    light_image=Image.open("logo.png"),
    size=(65, 65)
)

label4 = ctk.CTkLabel(
    side_bar,
    text="",
    image=icon2
)

label4.pack(pady=(15, 5))

label5 = ctk.CTkLabel(
    side_bar,
    text="Keep Going, you've got this!",
    font=("Arial", 12),
    text_color="#D5DED6"
)

label5.pack(pady=5)


# ==================================
# MAIN PAGE
# ==================================

main = ctk.CTkFrame(
    m,
    fg_color="#F8F5EF"
)

main.pack(side="left", fill="both", expand=True)


# ==================================
# HEADER
# ==================================

header = ctk.CTkFrame(
    main,
    fg_color="transparent"
)

header.pack(fill="x", padx=25, pady=20)


# Header Left
heading_frame = ctk.CTkFrame(
    header,
    fg_color="transparent"
)

heading_frame.pack(side="left")

ctk.CTkLabel(
    heading_frame,
    text="No Spend Challenge",
    font=("Georgia", 27, "bold"),
    text_color="#193D2B"
).pack(anchor="w")

ctk.CTkLabel(
    heading_frame,
    text="Spend Mindfully. Save Intentionally. See the Difference",
    font=("Arial", 12),
    text_color="gray"
).pack(anchor="w", pady=5)


# Header Right

right_frame = ctk.CTkFrame(
    header,
    fg_color="transparent"
)

right_frame.pack(side="right")


# Notification Icon
notification_icon = ctk.CTkImage(
    light_image=Image.open("notification.png"),
    size=(25, 25)
)

notification = ctk.CTkButton(
    right_frame,
    text="",
    image=notification_icon,
    width=40,
    height=35,
    fg_color="transparent",
    hover_color="#E5EBD9"
)

notification.pack(side="left", padx=8)


# Month Dropdown
period = ctk.CTkOptionMenu(
    right_frame,
    values=[
        "This Month",
        "Last Month",
        "This Week",
        "This Year"
    ],
    width=125,
    height=35,
    fg_color="#FFFFFF",
    button_color="#193D2B",
    button_hover_color="#355C43",
    text_color="#193D2B",
    dropdown_fg_color="#FFFFFF",
    dropdown_text_color="#193D2B"
)

period.set("This Month")
period.pack(side="left")


# ==================================
# CARDS CONTAINER
# ==================================

cards_frame = ctk.CTkFrame(
    main,
    fg_color="transparent"
)

cards_frame.pack(fill="both", expand=True, padx=15, pady=10)

cards_frame.grid_columnconfigure(0, weight=1)
cards_frame.grid_columnconfigure(1, weight=1)


# ==================================
# CARD 1 - CHALLENGE PROGRESS
# ==================================

progress_card = ctk.CTkFrame(
    cards_frame,
    fg_color="white",
    corner_radius=15,
    height=180
)

progress_card.grid(
    row=0,
    column=0,
    padx=10,
    pady=10,
    sticky="nsew"
)

progress_card.grid_propagate(False)


ctk.CTkLabel(
    progress_card,
    text="CHALLENGE PROGRESS",
    font=("Arial", 12, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=18, pady=(18, 10))


ctk.CTkLabel(
    progress_card,
    text="Day 12 / 30",
    font=("Georgia", 27),
    text_color="#193D2B"
).pack(anchor="w", padx=18)


ctk.CTkLabel(
    progress_card,
    text="You're doing amazing!",
    font=("Arial", 12),
    text_color="gray"
).pack(anchor="w", padx=18, pady=5)


bar = ctk.CTkProgressBar(
    progress_card,
    width=260,
    height=10,
    progress_color="#355C43",
    fg_color="#E5EBD9"
)

bar.pack(anchor="w", padx=18, pady=12)
bar.set(0.40)


# ==================================
# CARD 2 - DAYS REMAINING
# ==================================

days_card = ctk.CTkFrame(
    cards_frame,
    fg_color="white",
    corner_radius=15,
    height=180
)

days_card.grid(
    row=0,
    column=1,
    padx=10,
    pady=10,
    sticky="nsew"
)

days_card.grid_propagate(False)


ctk.CTkLabel(
    days_card,
    text="DAYS REMAINING",
    font=("Arial", 12, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=18, pady=(18, 10))


ctk.CTkLabel(
    days_card,
    text="18",
    font=("Georgia", 35, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=18)


ctk.CTkLabel(
    days_card,
    text="Keep going!",
    font=("Arial", 12),
    text_color="gray"
).pack(anchor="w", padx=18, pady=5)


# ==================================
# CARD 3 - CURRENT STREAK
# ==================================

streak_card = ctk.CTkFrame(
    cards_frame,
    fg_color="white",
    corner_radius=15,
    height=160
)

streak_card.grid(
    row=1,
    column=0,
    padx=10,
    pady=10,
    sticky="nsew"
)

streak_card.grid_propagate(False)


ctk.CTkLabel(
    streak_card,
    text="🔥  CURRENT STREAK",
    font=("Arial", 12, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=18, pady=15)


ctk.CTkLabel(
    streak_card,
    text="12 Days",
    font=("Georgia", 28, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=18)


ctk.CTkLabel(
    streak_card,
    text="Best streak so far!",
    font=("Arial", 12),
    text_color="gray"
).pack(anchor="w", padx=18, pady=5)


# ==================================
# CARD 4 - MONEY SAVED
# ==================================

saved_card = ctk.CTkFrame(
    cards_frame,
    fg_color="white",
    corner_radius=15,
    height=160
)

saved_card.grid(
    row=1,
    column=1,
    padx=10,
    pady=10,
    sticky="nsew"
)

saved_card.grid_propagate(False)


ctk.CTkLabel(
    saved_card,
    text="MONEY SAVED",
    font=("Arial", 12, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=18, pady=15)


ctk.CTkLabel(
    saved_card,
    text="₹5,600",
    font=("Georgia", 28, "bold"),
    text_color="#193D2B"
).pack(anchor="w", padx=18)


ctk.CTkLabel(
    saved_card,
    text="Compared to your average spending",
    font=("Arial", 11),
    text_color="gray"
).pack(anchor="w", padx=18, pady=5)


# ==================================
# MAIN LOOP
# ==================================

m.mainloop()
#Homepage dashboard is completed
