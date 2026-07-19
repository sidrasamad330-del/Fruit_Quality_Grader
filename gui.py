import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from datetime import datetime
import joblib
import csv
import os

# ==========================
# Load Decision Tree Model
# ==========================
model = joblib.load("model.pkl")

# ==========================
# Main Window
# ==========================
root = tk.Tk()
root.title("Fruit Quality Grader")
root.state("zoomed")
root.geometry("1200x750")
root.configure(bg="#EAF7F0")
root.resizable(True, True)

# ==========================
# Live Date & Time
# ==========================
def update_time():
    current = datetime.now().strftime("%d %B %Y   %I:%M:%S %p")
    time_label.config(text=current)
    root.after(1000, update_time)

# ==========================
# Header
# ==========================
header = tk.Frame(root, bg="#2E8B57", height=90)
header.pack(fill="x")

title = tk.Label(
    header,
    text="🍎 Fruit Quality Grader",
    font=("Arial", 30, "bold"),
    bg="#2E8B57",
    fg="white"
)
title.pack(pady=5)


time_label = tk.Label(
    root,
    font=("Arial", 11, "bold"),
    bg="#EAF7F0",
    fg="#2E8B57"
)
time_label.pack(pady=8)

update_time()

# ==========================
# Fruit Image
# ==========================
try:
    image = Image.open("fruit.png")
    image = image.resize((120,120))
    fruit_img = ImageTk.PhotoImage(image)

    image_label = tk.Label(
        root,
        image=fruit_img,
        bg="#EAF7F0"
    )
    image_label.pack()
except:
    pass

# ==========================
# Information Panel
# ==========================
info_frame = tk.Frame(
    root,
    bg="white",
    bd=2,
    relief="ridge"
)
info_frame.pack(pady=10, padx=20)

tk.Label(
    info_frame,
    text="Algorithm : Decision Tree",
    font=("Arial",12,"bold"),
    bg="white",
    fg="#00695C"
).grid(row=0,column=0,padx=30,pady=8)

tk.Label(
    info_frame,
    text="Dataset : 200 Records",
    font=("Arial",12,"bold"),
    bg="white",
    fg="#00695C"
).grid(row=0,column=1,padx=30)

tk.Label(
    info_frame,
    text="Accuracy : 100%",
    font=("Arial",12,"bold"),
    bg="white",
    fg="#00695C"
).grid(row=0,column=2,padx=30)

# ==========================
# Input Frame
# ==========================
form = tk.Frame(
    root,
    bg="white",
    bd=2,
    relief="groove"
)
form.pack(padx=20, pady=5, ipady=20)
heading = tk.Label(
    form,
    text="Enter Fruit Details",
    font=("Arial", 15, "bold"),
    bg="white",
    fg="#2E8B57"
)
heading.grid(row=0, column=0, columnspan=4, pady=8)

font = ("Arial",11, "bold")

tk.Label(form,text="Weight (g)",bg="white",font=font).grid(
    row=1,
    column=0,
    padx=10,
    pady=10,
    sticky="w"
)

weight_entry = tk.Entry(form, font=font, width=20)

weight_entry.grid(
    row=1,
    column=1,
    padx=10,
    pady=8,
    ipady=3
)
tk.Label(form,text="Diameter (cm)",bg="white",font=font).grid(row=2,column=0,padx=10,pady=10,sticky="w")
diameter_entry = tk.Entry(form,font=font,width=20)
diameter_entry.grid(row=2,column=1,padx=10,pady=8,ipady=3)


tk.Label(form,text="Color Score",bg="white",font=font).grid(row=3,column=0,padx=10,pady=10,sticky="w")
color_entry = tk.Entry(form,font=font,width=20)
color_entry.grid(row=3,column=1,padx=10,pady=8,ipady=3)


tk.Label(form,text="Sweetness",bg="white",font=font).grid(row=1,column=2,padx=10,pady=10,sticky="w")
sweetness_entry = tk.Entry(form,font=font,width=20)
sweetness_entry.grid(row=1,column=3,padx=10,pady=8,ipady=3)


tk.Label(form,text="Firmness",bg="white",font=font).grid(row=2,column=2,padx=10,pady=10,sticky="w")
firmness_entry = tk.Entry(form,font=font,width=20)
firmness_entry.grid(row=2,column=3,padx=10,pady=8,ipady=3)

tk.Label(form,text="Ripeness",bg="white",font=font).grid(row=3,column=2,padx=10,pady=10,sticky="w")
ripeness_combo = ttk.Combobox(
    form,
    values=["Ripe","Unripe"],
    state="readonly",
    width=18
)
ripeness_combo.grid(row=3,column=3)
# ==========================
# Prediction Result
# ==========================

result_label = tk.Label(
    root,
    text="Prediction Result Will Appear Here",
    font=("Arial",16,"bold"),
    bg="#EAF7F0",
    fg="#1B5E20"
)
result_label.pack(pady=15)

# ==========================
# Prediction Function
# ==========================

history = []

def predict_quality():

    try:

        weight = float(weight_entry.get())
        diameter = float(diameter_entry.get())
        color = float(color_entry.get())
        sweetness = float(sweetness_entry.get())
        firmness = float(firmness_entry.get())

        if ripeness_combo.get() == "Ripe":
            ripeness = 1
        else:
            ripeness = 0

        prediction = model.predict([[
            weight,
            diameter,
            color,
            sweetness,
            firmness,
            ripeness
        ]])

        quality = prediction[0]

        if quality == "Excellent":
            color_result = "#2E7D32"

        elif quality == "Good":
            color_result = "#1976D2"

        elif quality == "Average":
            color_result = "#F9A825"

        else:
            color_result = "#C62828"

        result_label.config(
            text="Predicted Quality : " + quality,
            fg=color_result
        )

        current_time = datetime.now().strftime("%I:%M:%S %p")

        history.append([
            weight,
            diameter,
            quality,
            current_time
        ])
        refresh_table()

        status_label.config(
            text="Prediction Successful ✔"
        )

    except:

        messagebox.showerror(
            "Error",
            "Please enter valid values."
        )

# ==========================
# Clear Function
# ==========================

def clear_fields():

    weight_entry.delete(0,tk.END)
    diameter_entry.delete(0,tk.END)
    color_entry.delete(0,tk.END)
    sweetness_entry.delete(0,tk.END)
    firmness_entry.delete(0,tk.END)

    ripeness_combo.set("")

    result_label.config(
        text="Prediction Result Will Appear Here",
        fg="#1B5E20"
    )

    status_label.config(
        text="Ready ✔"
    )

# ==========================
# About Project
# ==========================

def about():

    messagebox.showinfo(

        "About",

        "Fruit Quality Grader\n\n"

        "Algorithm : Decision Tree\n"

        "Language : Python\n"

        "GUI : Tkinter\n"

        "Dataset : 200 Records\n\n"

        "Developed By\n"

        "Sidra Khan"

    )

# ==========================
# Save History
# ==========================

def save_history():

    if len(history)==0:

        messagebox.showwarning(
            "No Data",
            "No predictions available."
        )

        return

    with open(
        "prediction_history.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Weight",
            "Diameter",
            "Prediction",
            "Time"
        ])

        writer.writerows(history)

    messagebox.showinfo(
        "Saved",
        "Prediction history saved successfully."
    )

# ==========================
# Buttons
# ==========================

button_frame = tk.Frame(
    root,
    bg="#EAF7F0"
)

button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="Predict",
    width=14,
    bg="#2E8B57",
    fg="white",
    font=("Arial",11,"bold"),
    command=predict_quality
).grid(row=0,column=0,padx=8)

tk.Button(
    button_frame,
    text="Clear",
    width=14,
    bg="#FB8C00",
    fg="white",
    font=("Arial",11,"bold"),
    command=clear_fields
).grid(row=0,column=1,padx=8)

tk.Button(
    button_frame,
    text="Save History",
    width=14,
    bg="#1565C0",
    fg="white",
    font=("Arial",11,"bold"),
    command=save_history
).grid(row=0,column=2,padx=8)

tk.Button(
    button_frame,
    text="About",
    width=14,
    bg="#6A1B9A",
    fg="white",
    font=("Arial",11,"bold"),
    command=about
).grid(row=0,column=3,padx=8)

tk.Button(
    button_frame,
    text="Exit",
    width=14,
    bg="#C62828",
    fg="white",
    font=("Arial",11,"bold"),
    command=root.destroy
).grid(row=0,column=4,padx=8)
# ==========================
# Prediction History Table
# ==========================

table_frame = tk.Frame(root, bg="#EAF7F0")
table_frame.pack(pady=10)

columns = ("Weight", "Diameter", "Quality", "Time")

history_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=6
)

for col in columns:
    history_table.heading(col, text=col)
    history_table.column(col, width=150, anchor="center")

history_table.pack()

# ==========================
# Update History Table
# ==========================

def refresh_table():

    for row in history_table.get_children():
        history_table.delete(row)

    for item in history:
        history_table.insert("", tk.END, values=item)

# Replace the last line inside predict_quality():
# history.append([...])
# status_label.config(...)
#
# with:

# history.append([weight, diameter, quality, current_time])
# refresh_table()
# status_label.config(text="Prediction Successful ✔")

# ==========================
# Footer
# ==========================

footer = tk.Label(
    root,
    text="Developed by Sidra Khan | BS Artificial Intelligence | Fruit Quality Grader",
    font=("Arial", 10, "bold"),
    bg="#2E8B57",
    fg="white",
    pady=6
)
footer.pack(side="bottom", fill="x")

# ==========================
# Status Bar
# ==========================

status_label = tk.Label(
    root,
    text="Ready ✔",
    bd=1,
    relief="sunken",
    anchor="w",
    bg="#F5F5F5",
    font=("Arial", 10)
)
status_label.pack(side="bottom", fill="x")

# ==========================
# Start Application
# ==========================

root.mainloop()