import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import os

class Student:
    def __init__(self, code, name, coursework1, coursework2, coursework3, exam):
        self.code = int(code)
        self.name = name
        self.coursework1 = int(coursework1)
        self.coursework2 = int(coursework2)
        self.coursework3 = int(coursework3)
        self.exam = int(exam)
    
    def total_coursework(self):
        return self.coursework1 + self.coursework2 + self.coursework3
    
    def overall_percentage(self):
        total = self.total_coursework() + self.exam
        return (total / 160) * 100
    
    def grade(self):
        percentage = self.overall_percentage()
        if percentage >= 70:
            return 'A'
        elif percentage >= 60:
            return 'B'
        elif percentage >= 50:
            return 'C'
        elif percentage >= 40:
            return 'D'
        else:
            return 'F'
    
    def format_display(self):
        return (f"{'='*60}\n"
                f"Student Name: {self.name}\n"
                f"Student Number: {self.code}\n"
                f"Total Coursework Mark: {self.total_coursework()}/60\n"
                f"Exam Mark: {self.exam}/100\n"
                f"Overall Percentage: {self.overall_percentage():.2f}%\n"
                f"Grade: {self.grade()}\n"
                f"{'='*60}\n")

class StudentManager:
    def __init__(self, filename):
        self.filename = filename
        self.students = []
        self.load_students()
    
    def load_students(self):
        try:
            with open(self.filename, 'r') as file:
                num_students = int(file.readline().strip())
                for line in file:
                    data = line.strip().split(',')
                    if len(data) == 6:
                        student = Student(data[0], data[1], data[2], data[3], data[4], data[5])
                        self.students.append(student)
        except FileNotFoundError:
            messagebox.showerror("Error", f"{self.filename} not found!")
    
    def save_students(self):
        with open(self.filename, 'w') as file:
            file.write(f"{len(self.students)}\n")
            for student in self.students:
                file.write(f"{student.code},{student.name},{student.coursework1},"
                          f"{student.coursework2},{student.coursework3},{student.exam}\n")

class StudentManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("900x700")
        self.root.configure(bg='#2c3e50')
        
        self.manager = StudentManager('studentMarks.txt')
        
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self.root, bg='#34495e', pady=15)
        title_frame.pack(fill=tk.X)
        
        title_label = tk.Label(title_frame, text="STUDENT MANAGEMENT SYSTEM", 
                               font=('Arial', 20, 'bold'), bg='#34495e', fg='white')
        title_label.pack()
        
        # Button Frame
        button_frame = tk.Frame(self.root, bg='#2c3e50', pady=20)
        button_frame.pack()
        
        buttons = [
            ("View All Students", self.view_all_students),
            ("View Individual Student", self.view_individual_student),
            ("Show Highest Score", self.show_highest_student),
            ("Show Lowest Score", self.show_lowest_student),
            ("Sort Student Records", self.sort_students),
            ("Add Student", self.add_student),
            ("Delete Student", self.delete_student),
            ("Update Student", self.update_student),
        ]
        
        for i, (text, command) in enumerate(buttons):
            row = i // 2
            col = i % 2
            btn = tk.Button(button_frame, text=text, command=command,
                           font=('Arial', 11), bg='#3498db', fg='white',
                           width=22, height=2, relief=tk.RAISED, bd=3,
                           activebackground='#2980b9', cursor='hand2')
            btn.grid(row=row, column=col, padx=10, pady=8)
        
        # Display Frame
        display_frame = tk.Frame(self.root, bg='#2c3e50', pady=10)
        display_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tk.Label(display_frame, text="Output:", font=('Arial', 12, 'bold'),
                bg='#2c3e50', fg='white').pack(anchor=tk.W)
        
        self.display_text = scrolledtext.ScrolledText(display_frame, 
                                                      font=('Courier', 10),
                                                      bg='#ecf0f1', fg='#2c3e50',
                                                      wrap=tk.WORD, height=20)
        self.display_text.pack(fill=tk.BOTH, expand=True)
    
    def clear_display(self):
        self.display_text.delete(1.0, tk.END)
    
    def display_message(self, message):
        self.clear_display()
        self.display_text.insert(tk.END, message)
    
    def view_all_students(self):
        if not self.manager.students:
            self.display_message("No students in the system!")
            return
        
        output = "="*60 + "\n"
        output += "ALL STUDENT RECORDS".center(60) + "\n"
        output += "="*60 + "\n\n"
        
        for student in self.manager.students:
            output += student.format_display() + "\n"
        
        avg_percentage = sum(s.overall_percentage() for s in self.manager.students) / len(self.manager.students)
        output += f"{'='*60}\n"
        output += f"Total Students: {len(self.manager.students)}\n"
        output += f"Average Percentage: {avg_percentage:.2f}%\n"
        output += f"{'='*60}\n"
        
        self.display_message(output)
    
    def view_individual_student(self):
        if not self.manager.students:
            messagebox.showwarning("Warning", "No students in the system!")
            return
        
        # Create selection window
        select_window = tk.Toplevel(self.root)
        select_window.title("Select Student")
        select_window.geometry("400x500")
        select_window.configure(bg='#34495e')
        
        tk.Label(select_window, text="Select a Student:", 
                font=('Arial', 14, 'bold'), bg='#34495e', fg='white').pack(pady=10)
        
        listbox_frame = tk.Frame(select_window, bg='#34495e')
        listbox_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(listbox_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        listbox = tk.Listbox(listbox_frame, font=('Arial', 11),
                            yscrollcommand=scrollbar.set, bg='#ecf0f1')
        listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        
        for student in self.manager.students:
            listbox.insert(tk.END, f"{student.name} (Code: {student.code})")
        
        def show_selected():
            selection = listbox.curselection()
            if selection:
                student = self.manager.students[selection[0]]
                self.display_message(student.format_display())
                select_window.destroy()
            else:
                messagebox.showwarning("Warning", "Please select a student!")
        
        tk.Button(select_window, text="Show Details", command=show_selected,
                 font=('Arial', 11), bg='#3498db', fg='white',
                 width=15, height=2).pack(pady=10)
    
    def show_highest_student(self):
        if not self.manager.students:
            self.display_message("No students in the system!")
            return
        
        highest = max(self.manager.students, key=lambda s: s.overall_percentage())
        output = "="*60 + "\n"
        output += "STUDENT WITH HIGHEST OVERALL MARK".center(60) + "\n"
        output += "="*60 + "\n\n"
        output += highest.format_display()
        
        self.display_message(output)
    
    def show_lowest_student(self):
        if not self.manager.students:
            self.display_message("No students in the system!")
            return
        
        lowest = min(self.manager.students, key=lambda s: s.overall_percentage())
        output = "="*60 + "\n"
        output += "STUDENT WITH LOWEST OVERALL MARK".center(60) + "\n"
        output += "="*60 + "\n\n"
        output += lowest.format_display()
        
        self.display_message(output)
    
    def sort_students(self):
        # Create sort window
        sort_window = tk.Toplevel(self.root)
        sort_window.title("Sort Students")
        sort_window.geometry("350x200")
        sort_window.configure(bg='#34495e')
        
        tk.Label(sort_window, text="Select Sort Order:", 
                font=('Arial', 14, 'bold'), bg='#34495e', fg='white').pack(pady=20)
        
        def sort_ascending():
            self.manager.students.sort(key=lambda s: s.overall_percentage())
            messagebox.showinfo("Success", "Students sorted in ascending order!")
            sort_window.destroy()
            self.view_all_students()
        
        def sort_descending():
            self.manager.students.sort(key=lambda s: s.overall_percentage(), reverse=True)
            messagebox.showinfo("Success", "Students sorted in descending order!")
            sort_window.destroy()
            self.view_all_students()
        
        tk.Button(sort_window, text="Ascending (Lowest to Highest)", 
                 command=sort_ascending, font=('Arial', 11), 
                 bg='#3498db', fg='white', width=30, height=2).pack(pady=5)
        
        tk.Button(sort_window, text="Descending (Highest to Lowest)", 
                 command=sort_descending, font=('Arial', 11), 
                 bg='#3498db', fg='white', width=30, height=2).pack(pady=5)
    
    def add_student(self):
        # Create add student window
        add_window = tk.Toplevel(self.root)
        add_window.title("Add Student")
        add_window.geometry("400x450")
        add_window.configure(bg='#34495e')
        
        tk.Label(add_window, text="Add New Student", 
                font=('Arial', 16, 'bold'), bg='#34495e', fg='white').pack(pady=15)
        
        # Input frame
        input_frame = tk.Frame(add_window, bg='#34495e')
        input_frame.pack(pady=10)
        
        labels = ["Student Code (1000-9999):", "Student Name:", 
                 "Coursework 1 (out of 20):", "Coursework 2 (out of 20):",
                 "Coursework 3 (out of 20):", "Exam Mark (out of 100):"]
        entries = []
        
        for i, label in enumerate(labels):
            tk.Label(input_frame, text=label, font=('Arial', 10),
                    bg='#34495e', fg='white').grid(row=i, column=0, sticky=tk.W, padx=10, pady=5)
            entry = tk.Entry(input_frame, font=('Arial', 10), width=25)
            entry.grid(row=i, column=1, padx=10, pady=5)
            entries.append(entry)
        
        def save_student():
            try:
                code = int(entries[0].get())
                if code < 1000 or code > 9999:
                    messagebox.showerror("Error", "Student code must be between 1000 and 9999!")
                    return
                
                if any(s.code == code for s in self.manager.students):
                    messagebox.showerror("Error", "Student code already exists!")
                    return
                
                name = entries[1].get().strip()
                if not name:
                    messagebox.showerror("Error", "Student name cannot be empty!")
                    return
                
                cw1 = int(entries[2].get())
                cw2 = int(entries[3].get())
                cw3 = int(entries[4].get())
                exam = int(entries[5].get())
                
                if not (0 <= cw1 <= 20 and 0 <= cw2 <= 20 and 0 <= cw3 <= 20):
                    messagebox.showerror("Error", "Coursework marks must be between 0 and 20!")
                    return
                
                if not (0 <= exam <= 100):
                    messagebox.showerror("Error", "Exam mark must be between 0 and 100!")
                    return
                
                student = Student(code, name, cw1, cw2, cw3, exam)
                self.manager.students.append(student)
                self.manager.save_students()
                
                messagebox.showinfo("Success", "Student added successfully!")
                self.display_message(student.format_display())
                add_window.destroy()
                
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numeric values!")
        
        tk.Button(add_window, text="Save Student", command=save_student,
                 font=('Arial', 12), bg='#27ae60', fg='white',
                 width=15, height=2).pack(pady=15)
    
    def delete_student(self):
        if not self.manager.students:
            messagebox.showwarning("Warning", "No students in the system!")
            return
        
        # Create deletion window
        delete_window = tk.Toplevel(self.root)
        delete_window.title("Delete Student")
        delete_window.geometry("400x500")
        delete_window.configure(bg='#34495e')
        
        tk.Label(delete_window, text="Select Student to Delete:", 
                font=('Arial', 14, 'bold'), bg='#34495e', fg='white').pack(pady=10)
        
        listbox_frame = tk.Frame(delete_window, bg='#34495e')
        listbox_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(listbox_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        listbox = tk.Listbox(listbox_frame, font=('Arial', 11),
                            yscrollcommand=scrollbar.set, bg='#ecf0f1')
        listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        
        for student in self.manager.students:
            listbox.insert(tk.END, f"{student.name} (Code: {student.code})")
        
        def delete_selected():
            selection = listbox.curselection()
            if selection:
                student = self.manager.students[selection[0]]
                if messagebox.askyesno("Confirm", f"Are you sure you want to delete {student.name}?"):
                    self.manager.students.pop(selection[0])
                    self.manager.save_students()
                    messagebox.showinfo("Success", f"Student {student.name} deleted successfully!")
                    delete_window.destroy()
                    self.clear_display()
            else:
                messagebox.showwarning("Warning", "Please select a student!")
        
        tk.Button(delete_window, text="Delete Student", command=delete_selected,
                 font=('Arial', 11), bg='#e74c3c', fg='white',
                 width=15, height=2).pack(pady=10)
    
    def update_student(self):
        if not self.manager.students:
            messagebox.showwarning("Warning", "No students in the system!")
            return
        
        # Create selection window
        select_window = tk.Toplevel(self.root)
        select_window.title("Update Student")
        select_window.geometry("400x500")
        select_window.configure(bg='#34495e')
        
        tk.Label(select_window, text="Select Student to Update:", 
                font=('Arial', 14, 'bold'), bg='#34495e', fg='white').pack(pady=10)
        
        listbox_frame = tk.Frame(select_window, bg='#34495e')
        listbox_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(listbox_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        listbox = tk.Listbox(listbox_frame, font=('Arial', 11),
                            yscrollcommand=scrollbar.set, bg='#ecf0f1')
        listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        
        for student in self.manager.students:
            listbox.insert(tk.END, f"{student.name} (Code: {student.code})")
        
        def show_update_options():
            selection = listbox.curselection()
            if not selection:
                messagebox.showwarning("Warning", "Please select a student!")
                return
            
            student = self.manager.students[selection[0]]
            select_window.destroy()
            
            # Create update options window
            update_window = tk.Toplevel(self.root)
            update_window.title("Update Student Record")
            update_window.geometry("400x350")
            update_window.configure(bg='#34495e')
            
            tk.Label(update_window, text=f"Update: {student.name}", 
                    font=('Arial', 14, 'bold'), bg='#34495e', fg='white').pack(pady=15)
            
            options = [
                ("Name", lambda: self.update_field(student, "name", update_window)),
                ("Coursework 1", lambda: self.update_field(student, "coursework1", update_window)),
                ("Coursework 2", lambda: self.update_field(student, "coursework2", update_window)),
                ("Coursework 3", lambda: self.update_field(student, "coursework3", update_window)),
                ("Exam Mark", lambda: self.update_field(student, "exam", update_window))
            ]
            
            for text, command in options:
                tk.Button(update_window, text=text, command=command,
                         font=('Arial', 11), bg='#3498db', fg='white',
                         width=20, height=2).pack(pady=5)
        
        tk.Button(select_window, text="Continue", command=show_update_options,
                 font=('Arial', 11), bg='#3498db', fg='white',
                 width=15, height=2).pack(pady=10)
    
    def update_field(self, student, field, parent_window):
        parent_window.destroy()
        
        # Create input window
        input_window = tk.Toplevel(self.root)
        input_window.title(f"Update {field.capitalize()}")
        input_window.geometry("400x200")
        input_window.configure(bg='#34495e')
        
        current_value = getattr(student, field)
        
        tk.Label(input_window, text=f"Current {field}: {current_value}", 
                font=('Arial', 12), bg='#34495e', fg='white').pack(pady=15)
        
        tk.Label(input_window, text=f"Enter new {field}:", 
                font=('Arial', 11), bg='#34495e', fg='white').pack(pady=5)
        
        entry = tk.Entry(input_window, font=('Arial', 12), width=30)
        entry.pack(pady=10)
        entry.focus()
        
        def save_update():
            try:
                new_value = entry.get().strip()
                if not new_value:
                    messagebox.showerror("Error", "Value cannot be empty!")
                    return
                
                if field == "name":
                    setattr(student, field, new_value)
                else:
                    new_value = int(new_value)
                    if field in ["coursework1", "coursework2", "coursework3"]:
                        if not (0 <= new_value <= 20):
                            messagebox.showerror("Error", "Coursework marks must be between 0 and 20!")
                            return
                    elif field == "exam":
                        if not (0 <= new_value <= 100):
                            messagebox.showerror("Error", "Exam mark must be between 0 and 100!")
                            return
                    setattr(student, field, new_value)
                
                self.manager.save_students()
                messagebox.showinfo("Success", "Student record updated successfully!")
                self.display_message(student.format_display())
                input_window.destroy()
                
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid numeric value!")
        
        tk.Button(input_window, text="Save", command=save_update,
                 font=('Arial', 11), bg='#27ae60', fg='white',
                 width=15, height=2).pack(pady=10)

def main():
    root = tk.Tk()
    app = StudentManagerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()