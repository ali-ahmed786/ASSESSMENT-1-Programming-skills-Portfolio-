import tkinter as tk
from tkinter import font
import random

class AlexaJokeTeller:
    def __init__(self, root):
        self.root = root
        self.root.title("Alexa Joke Teller")
        self.root.geometry("500x400")
        self.root.configure(bg="#232F3E")
        
        self.jokes = self.load_jokes('randomJokes.txt')
        self.current_joke = None
        self.showing_punchline = False
        
        self.setup_ui()
    
    def load_jokes(self, filename):
        """Load jokes from file and parse them."""
        jokes = []
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
                lines = content.split('\n')
                
                for line in lines:
                    line = line.strip()
                    if line and '?' in line:
                        parts = line.split('?', 1)
                        if len(parts) == 2:
                            setup = parts[0].strip() + '?'
                            punchline = parts[1].strip()
                            jokes.append((setup, punchline))
            return jokes
        except FileNotFoundError:
            return []
    
    def setup_ui(self):
        """Create the user interface."""
        title_font = font.Font(family="Arial", size=20, weight="bold")
        joke_font = font.Font(family="Arial", size=14)
        button_font = font.Font(family="Arial", size=12, weight="bold")
        
        # Title
        title = tk.Label(self.root, text="🎤 Alexa Joke Teller", 
                        font=title_font, bg="#232F3E", fg="#00A8E1")
        title.pack(pady=20)
        
        # Joke display area
        self.joke_frame = tk.Frame(self.root, bg="#37475A", relief=tk.RAISED, bd=2)
        self.joke_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        self.joke_label = tk.Label(self.joke_frame, text="Say: 'Alexa, tell me a joke!'", 
                                   font=joke_font, bg="#37475A", fg="white", 
                                   wraplength=400, justify=tk.CENTER)
        self.joke_label.pack(expand=True, pady=30, padx=20)
        
        # Button frame
        button_frame = tk.Frame(self.root, bg="#232F3E")
        button_frame.pack(pady=10)
        
        # Tell joke button
        self.joke_button = tk.Button(button_frame, text="Alexa, tell me a Joke!", 
                                     font=button_font, bg="#FF9900", fg="black",
                                     command=self.tell_joke, width=20, height=2)
        self.joke_button.pack(side=tk.LEFT, padx=5)
        
        # Punchline button
        self.punchline_button = tk.Button(button_frame, text="Show Punchline", 
                                          font=button_font, bg="#00A8E1", fg="white",
                                          command=self.show_punchline, width=15, height=2,
                                          state=tk.DISABLED)
        self.punchline_button.pack(side=tk.LEFT, padx=5)
    
    def tell_joke(self):
        """Display a random joke setup."""
        if not self.jokes:
            self.joke_label.config(text="No jokes available!")
            return
        
        self.current_joke = random.choice(self.jokes)
        setup, _ = self.current_joke
        self.joke_label.config(text=setup, fg="#FFD700")
        self.showing_punchline = False
        self.punchline_button.config(state=tk.NORMAL)
    
    def show_punchline(self):
        """Display the punchline."""
        if self.current_joke and not self.showing_punchline:
            setup, punchline = self.current_joke
            self.joke_label.config(text=f"{setup}\n\n{punchline}", fg="#90EE90")
            self.showing_punchline = True
            self.punchline_button.config(state=tk.DISABLED)

def main():
    root = tk.Tk()
    app = AlexaJokeTeller(root)
    root.mainloop()

if __name__ == "__main__":
    main()