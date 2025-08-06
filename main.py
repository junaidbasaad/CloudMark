import tkinter as tk
from tkinter import ttk
import customtkinter
import random

customtkinter.set_appearance_mode("dark")

root = customtkinter.CTk()
root.geometry("1350x700+0+0")
root.title("Attendance Tracker")

logo_photo = tk.PhotoImage(file="C:\CloudMark\cloudmark-high-resolution-logo.png")
logo_photo = logo_photo.subsample(2, 2)  # Reduces size by half (both width & height)
root.logo_photo = logo_photo  

title_label = tk.Label(
    root,
    text="Cloud Mark",
    font=("Times new roman", 25),
    border=0,
    relief=tk.GROOVE,
    background="gray10",
    foreground="white"
)
title_label.pack(side=tk.TOP, fill=tk.X)

def show_page(frame):
    """Hide all frames and show the passed frame"""
    for widget in root.winfo_children():
        widget.pack_forget()
        widget.place_forget()
    frame.pack(expand=True, fill=tk.BOTH)

def show_dashboard():
    show_page(dashboard_frame)

def show_courses_page():
    show_page(courses_frame)

def show_attendance_page():
    show_page(attendance_frame)

def show_timetable_page():
    show_page(timetable_frame)

def show_feedback_page():
    show_page(feedback_frame)

def login():
    """Login validation for System ID and Password"""
    if sysid_ent.get() == "2022458909" and password_ent.get() == "password":
        show_dashboard()
    else:
        error_label.config(text="Invalid System ID or Password", fg="red")

detail_frame = tk.LabelFrame(
    root,
    text="Enter Details",
    font=("Times new roman", 25),
    border=0,
    background="gray10",
    fg="white",
    relief=tk.GROOVE
)
detail_frame.place(x=20, y=90, width=420, height=900)

login_button = customtkinter.CTkButton(
    master=root,
    text='Log In',
    font=("Times new roman", 17),
    command=login
)
login_button.place(relx=0.125, rely=0.4, anchor="center")

data_frame = tk.LabelFrame(
    root,
    font=("Times new roman", 25),
    bd=0,
    background="gray10",
    foreground="white",
    relief=tk.GROOVE
)
data_frame.place(x=475, y=90, width=1400, height=900)

logo_label = tk.Label(data_frame, image=logo_photo, bg="gray10")
logo_label.pack(pady=20)

text_label = tk.Label(
    data_frame,
    text="Powering Cloud-based Online Attendance Tracking",
    font=("Times new roman", 25),
    bg="gray10",
    fg="white"
)
text_label.pack(pady=10)

sysid_lbl = tk.Label(
    detail_frame,
    text="System ID",
    font=('Times new roman', 17),
    bg="gray10",
    fg="white"
)
sysid_lbl.grid(row=0, column=0, padx=2, pady=2)

sysid_ent = tk.Entry(detail_frame, bd=2, font=("Times New Roman", 17))
sysid_ent.grid(row=0, column=1, padx=2, pady=2)

password_lbl = tk.Label(
    detail_frame,
    text="Password",
    font=('Times new roman', 17),
    bg="gray10",
    fg="white"
)
password_lbl.grid(row=1, column=0, padx=2, pady=2)

password_ent = tk.Entry(detail_frame, bd=2, font=("Times New Roman", 17), show='*')
password_ent.grid(row=1, column=1, padx=2, pady=2)

student_var = tk.IntVar()
teacher_var = tk.IntVar()

student_chk = tk.Checkbutton(
    detail_frame,
    text="Student",
    font=('Times new roman', 17),
    bg="gray10",
    fg="white",
    variable=student_var,
    onvalue=1,
    offvalue=0
)
student_chk.grid(row=2, column=0, padx=2, pady=2)   

teacher_chk = tk.Checkbutton(
    detail_frame,
    text="Teacher",
    font=('Times new roman', 17),
    bg="gray10",
    fg="white",
    variable=teacher_var,
    onvalue=1,
    offvalue=0
)
teacher_chk.grid(row=2, column=1, padx=2, pady=2)

error_label = tk.Label(
    root,
    text="",
    font=('Times new roman', 17),
    bg="gray10",
    fg="white"
)
error_label.place(relx=0.125, rely=0.5, anchor="center")

# Dashboard frame
dashboard_frame = tk.Frame(root, bg="gray10")

buttons_frame = tk.Frame(dashboard_frame, bg="gray10")
buttons_frame.place(relx=0.5, rely=0.4, anchor="center")

welcome_label = tk.Label(
    buttons_frame,
    text="Welcome to Cloud Mark",
    font=("Times new roman", 45),
    bg="gray10",
    fg="white"
)
welcome_label.grid(row=0, column=0, columnspan=3, pady=30)

courses_button = customtkinter.CTkButton(
    master=buttons_frame,
    text='Enrolled Courses',
    font=("Times new roman", 25),
    width=250,
    height=150,
    command=show_courses_page
)
courses_button.grid(row=1, column=0, padx=30, pady=30)

attendance_button = customtkinter.CTkButton(
    master=buttons_frame,
    text='Student Attendance',
    font=("Times new roman", 25),
    width=250,
    height=150,
    command=show_attendance_page
)
attendance_button.grid(row=1, column=1, padx=30, pady=30)

timetable_button = customtkinter.CTkButton(
    master=buttons_frame,
    text='Student Timetable',
    font=("Times new roman", 25),
    width=250,
    height=150,
    command=show_timetable_page
)
timetable_button.grid(row=1, column=2, padx=30, pady=30)

feedback_button = customtkinter.CTkButton(
    master=buttons_frame,
    text='Faculty Feedback',
    font=("Times new roman", 25),
    width=250,
    height=150,
    command=show_feedback_page
)
feedback_button.grid(row=2, column=1, padx=30, pady=30)

logout_button = customtkinter.CTkButton(
    master=dashboard_frame,
    text='Log Out',
    font=("Times new roman", 22),
    width=200,
    height=50,
    command=root.quit
)
logout_button.place(relx=0.5, rely=0.8, anchor="center")

courses_frame = tk.Frame(root, bg="gray10")

courses_label = tk.Label(
    courses_frame,
    text="Enrolled Courses",
    font=("Times new roman", 30),
    bg="gray10",
    fg="white"
)
courses_label.pack(pady=20)

treeview_frame = tk.Frame(courses_frame, bg="gray10")
treeview_frame.pack(pady=(0, 20))

columns = ("Course Name", "Course Code")

header_font = ('Times New Roman', 18, 'bold')
row_font = ('Times New Roman', 16)

style = ttk.Style()
style.configure("Treeview", font=row_font, rowheight=30)
style.configure("Treeview.Heading", font=header_font)

tree = ttk.Treeview(treeview_frame, columns=columns, show='headings', height=10)

for col in columns:
    tree.heading(col, text=col, anchor='center')
    tree.column(col, width=500, anchor='center')

course_data = [
    ("Design and Analysis of Algorithms", "CS101"),
    ("Software Development and Testing", "CS102"),
    ("Research Methodology", "CS103"),
    ("Project Based Learning - 3", "CS104"),
    ("Design and Analysis of Algorithms Lab", "CS105"),
    ("Software Development and Testing Lab", "CS106"),
    ("Cloud Computing", "CS107"),
]

for course in course_data:
    tree.insert('', tk.END, values=course)

vsb = ttk.Scrollbar(treeview_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=vsb.set)

tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
vsb.pack(side='right', fill='y')

back_button_courses = customtkinter.CTkButton(
    master=courses_frame,
    text='Back',
    font=("Times new roman", 22),
    width=200,
    height=50,
    command=show_dashboard
)
back_button_courses.pack(pady=10)

# Attendance Frame
attendance_frame = tk.Frame(root, bg="gray10")

attendance_label = tk.Label(
    attendance_frame,
    text="Student Attendance",
    font=("Times new roman", 25),
    bg="gray10",
    fg="white"
)
attendance_label.pack(pady=50)

attendance_treeview_frame = tk.Frame(attendance_frame, bg="gray10")
attendance_treeview_frame.pack(pady=(0, 20))

attendance_columns = ("Course Name", "Attendance Percentage")

attendance_style = ttk.Style()
attendance_style.configure("Treeview", font=row_font, rowheight=30)
attendance_style.configure("Treeview.Heading", font=header_font)

attendance_tree = ttk.Treeview(attendance_treeview_frame, columns=attendance_columns, show='headings', height=10)

for col in attendance_columns:
    attendance_tree.heading(col, text=col, anchor='center')
    attendance_tree.column(col, width=500, anchor='center')

attendance_data = [
    (course[0], f"{random.randint(70, 100)}%") for course in course_data  # Random attendance percentage between 70% and 100%
]

for attendance in attendance_data:
    attendance_tree.insert('', tk.END, values=attendance)

attendance_vsb = ttk.Scrollbar(attendance_treeview_frame, orient="vertical", command=attendance_tree.yview)
attendance_tree.configure(yscrollcommand=attendance_vsb.set)

attendance_tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
attendance_vsb.pack(side='right', fill='y')

back_button_attendance = customtkinter.CTkButton(
    master=attendance_frame,
    text='Back',
    font=("Times new roman", 22),
    width=200,
    height=50,
    command=show_dashboard
)
back_button_attendance.pack(pady=10)


# Timetable frame
timetable_frame = tk.Frame(root, bg="gray10")

timetable_label = tk.Label(
    timetable_frame,
    text="Weekly Timetable",
    font=("Times new roman", 30),
    bg="gray10",
    fg="white"
)
timetable_label.pack(pady=20)

timetable_columns = ("Day", "9AM-10AM", "10AM-11AM", "11AM-12PM", "1PM-2PM", "2PM-3PM", "3PM-4PM")

timetable_treeview_frame = tk.Frame(timetable_frame, bg="gray10")
timetable_treeview_frame.pack(pady=(0, 20))

timetable_tree = ttk.Treeview(timetable_treeview_frame, columns=timetable_columns, show='headings', height=7)

course_data = [
    ("DAA", "CS101"),
    ("Soft. Dev", "CS102"),
    ("BRM", "CS103"),
    ("Project Based Learning - 3", "CS104"),
    ("DAA Lab", "CS105"),
    ("Soft. Dev Lab", "CS106"),
    ("Cloud Computing", "CS107"),
]


for col in timetable_columns:
    timetable_tree.heading(col, text=col, anchor='center')
    timetable_tree.column(col, width=150, anchor='center')

# Days of the week
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# Randomly generate timetable for each day
course_names = [course[0] for course in course_data]
for day in days:
    row = [day] + [random.choice(course_names) for _ in range(6)]
    timetable_tree.insert('', tk.END, values=row)

timetable_vsb = ttk.Scrollbar(timetable_treeview_frame, orient="vertical", command=timetable_tree.yview)
timetable_tree.configure(yscrollcommand=timetable_vsb.set)

timetable_tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
timetable_vsb.pack(side='right', fill='y')

back_button_timetable = customtkinter.CTkButton(
    master=timetable_frame,
    text='Back',
    font=("Times new roman", 22),
    width=200,
    height=50,
    command=show_dashboard
)
back_button_timetable.pack(pady=10)

# Feedback frame
feedback_frame = tk.Frame(root, bg="gray10")

feedback_label = tk.Label(
    feedback_frame,
    text="Faculty Feedback",
    font=("Times new roman", 30),
    bg="gray10",
    fg="white"
)
feedback_label.pack(pady=20)

feedback_instructions = tk.Label(
    feedback_frame,
    text="Please provide your feedback below:",
    font=("Times new roman", 20),
    bg="gray10",
    fg="white"
)
feedback_instructions.pack(pady=10)

feedback_text = tk.Text(
    feedback_frame,
    width=70,
    height=10,
    font=("Times new roman", 16),
    bg="white",
    fg="black",
    wrap=tk.WORD
)
feedback_text.pack(pady=20, padx=20)

def submit_feedback():
    feedback = feedback_text.get("1.0", tk.END).strip()  # Retrieve the feedback text
    if feedback:
        feedback_status.config(text="Thank you for your feedback!", fg="green")
        feedback_text.delete("1.0", tk.END)  # Clear the text field after submission
    else:
        feedback_status.config(text="Feedback cannot be empty.", fg="red")

submit_button = customtkinter.CTkButton(
    master=feedback_frame,
    text='Submit Feedback',
    font=("Times new roman", 22),
    width=200,
    height=50,
    command=submit_feedback
)
submit_button.pack(pady=10)

feedback_status = tk.Label(
    feedback_frame,
    text="",
    font=('Times new roman', 17),
    bg="gray10",
    fg="white"
)
feedback_status.pack(pady=10)

back_button_feedback = customtkinter.CTkButton(
    master=feedback_frame,
    text='Back',
    font=("Times new roman", 22),
    width=200,
    height=50,
    command=show_dashboard
)
back_button_feedback.pack(pady=10)

def show_feedback_page():
    show_page(feedback_frame)

root.mainloop()
