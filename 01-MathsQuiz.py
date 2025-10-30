import random
import tkinter as tk
from tkinter import messagebox

class MathQuizGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Math Quiz")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        self.difficulty = 0
        self.score = 0
        self.question_num = 0
        self.attempts = 0
        self.current_num1 = 0
        self.current_num2 = 0
        self.current_operation = ''
        self.correct_answer = 0
        
        self.displayMenu()
    
    def displayMenu(self):
        """Display the difficulty level menu."""
        self.clearWindow()
        
        # Title
        title = tk.Label(self.root, text="MATHS QUIZ", font=("Arial", 24, "bold"), fg="#2c3e50")
        title.pack(pady=30)
        
        # Instructions
        info = tk.Label(self.root, text="Select a difficulty level to begin:", 
                       font=("Arial", 12))
        info.pack(pady=10)
        
        # Difficulty buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="Easy\n(1-9)", width=15, height=3,
                 font=("Arial", 12), bg="#27ae60", fg="white",
                 command=lambda: self.startQuiz(1)).pack(pady=5)
        
        tk.Button(btn_frame, text="Moderate\n(10-99)", width=15, height=3,
                 font=("Arial", 12), bg="#f39c12", fg="white",
                 command=lambda: self.startQuiz(2)).pack(pady=5)
        
        tk.Button(btn_frame, text="Advanced\n(1000-9999)", width=15, height=3,
                 font=("Arial", 12), bg="#e74c3c", fg="white",
                 command=lambda: self.startQuiz(3)).pack(pady=5)
    
    def startQuiz(self, difficulty):
        """Initialize quiz with selected difficulty."""
        self.difficulty = difficulty
        self.score = 0
        self.question_num = 0
        self.nextQuestion()
    
    def randomInt(self):
        """Generate a random integer based on difficulty level."""
        if self.difficulty == 1:
            return random.randint(1, 9)
        elif self.difficulty == 2:
            return random.randint(10, 99)
        else:
            return random.randint(1000, 9999)
    
    def decideOperation(self):
        """Randomly decide whether to use addition or subtraction."""
        return random.choice(['+', '-'])
    
    def nextQuestion(self):
        """Generate and display the next question."""
        if self.question_num >= 10:
            self.displayResults()
            return
        
        self.question_num += 1
        self.attempts = 0
        self.current_num1 = self.randomInt()
        self.current_num2 = self.randomInt()
        self.current_operation = self.decideOperation()
        
        if self.current_operation == '+':
            self.correct_answer = self.current_num1 + self.current_num2
        else:
            self.correct_answer = self.current_num1 - self.current_num2
        
        self.displayProblem()
    
    def displayProblem(self):
        """Display the current problem."""
        self.clearWindow()
        
        # Score display
        score_label = tk.Label(self.root, text=f"Score: {self.score}/100", 
                              font=("Arial", 12, "bold"), fg="#2c3e50")
        score_label.pack(anchor="ne", padx=20, pady=10)
        
        # Question number
        question_label = tk.Label(self.root, 
                                 text=f"Question {self.question_num} of 10",
                                 font=("Arial", 14))
        question_label.pack(pady=20)
        
        # Attempt indicator
        if self.attempts == 1:
            attempt_label = tk.Label(self.root, text="Second Attempt!", 
                                    font=("Arial", 11), fg="#e74c3c")
            attempt_label.pack()
        
        # Problem display
        problem_frame = tk.Frame(self.root)
        problem_frame.pack(pady=30)
        
        problem_text = f"{self.current_num1} {self.current_operation} {self.current_num2} ="
        problem_label = tk.Label(problem_frame, text=problem_text, 
                                font=("Arial", 20, "bold"))
        problem_label.pack()
        
        # Answer entry
        self.answer_entry = tk.Entry(self.root, font=("Arial", 16), width=15, 
                                    justify="center")
        self.answer_entry.pack(pady=20)
        self.answer_entry.focus()
        self.answer_entry.bind('<Return>', lambda e: self.checkAnswer())
        
        # Submit button
        tk.Button(self.root, text="Submit Answer", font=("Arial", 12),
                 bg="#3498db", fg="white", width=15, height=2,
                 command=self.checkAnswer).pack(pady=10)
        
        # Feedback label (initially empty)
        self.feedback_label = tk.Label(self.root, text="", font=("Arial", 11))
        self.feedback_label.pack(pady=10)
    
    def checkAnswer(self):
        """Check if the user's answer is correct."""
        try:
            user_answer = int(self.answer_entry.get())
        except ValueError:
            self.feedback_label.config(text="Please enter a valid number!", fg="#e74c3c")
            return
        
        if self.isCorrect(user_answer):
            if self.attempts == 0:
                self.score += 10
                self.feedback_label.config(text="✓ Correct! +10 points", fg="#27ae60")
            else:
                self.score += 5
                self.feedback_label.config(text="✓ Correct! +5 points", fg="#27ae60")
            
            self.root.after(1500, self.nextQuestion)
        else:
            self.attempts += 1
            if self.attempts < 2:
                self.feedback_label.config(text="✗ Incorrect. Try again!", fg="#e74c3c")
                self.answer_entry.delete(0, tk.END)
            else:
                self.feedback_label.config(
                    text=f"✗ Incorrect. The answer was {self.correct_answer}", 
                    fg="#e74c3c")
                self.root.after(2000, self.nextQuestion)
    
    def isCorrect(self, user_answer):
        """Check if the user's answer matches the correct answer."""
        return user_answer == self.correct_answer
    
    def displayResults(self):
        """Display the final score and grade."""
        self.clearWindow()
        
        # Title
        title = tk.Label(self.root, text="QUIZ COMPLETE!", 
                        font=("Arial", 24, "bold"), fg="#2c3e50")
        title.pack(pady=30)
        
        # Score
        score_label = tk.Label(self.root, text=f"Your Score: {self.score}/100",
                              font=("Arial", 18, "bold"))
        score_label.pack(pady=10)
        
        # Grade
        grade, message, color = self.getGrade()
        grade_label = tk.Label(self.root, text=f"Grade: {grade}",
                              font=("Arial", 20, "bold"), fg=color)
        grade_label.pack(pady=5)
        
        message_label = tk.Label(self.root, text=message, font=("Arial", 14))
        message_label.pack(pady=5)
        
        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=30)
        
        tk.Button(btn_frame, text="Play Again", font=("Arial", 12),
                 bg="#27ae60", fg="white", width=12, height=2,
                 command=self.displayMenu).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Exit", font=("Arial", 12),
                 bg="#e74c3c", fg="white", width=12, height=2,
                 command=self.root.quit).pack(side=tk.LEFT, padx=5)
    
    def getGrade(self):
        """Return grade, message, and color based on score."""
        if self.score >= 90:
            return "A+", "Outstanding!", "#27ae60"
        elif self.score >= 80:
            return "A", "Excellent work!", "#2ecc71"
        elif self.score >= 70:
            return "B", "Good job!", "#3498db"
        elif self.score >= 60:
            return "C", "Fair performance.", "#f39c12"
        elif self.score >= 50:
            return "D", "Needs improvement.", "#e67e22"
        else:
            return "F", "Keep practicing!", "#e74c3c"
    
    def clearWindow(self):
        """Clear all widgets from the window."""
        for widget in self.root.winfo_children():
            widget.destroy()

def main():
    root = tk.Tk()
    app = MathQuizGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()