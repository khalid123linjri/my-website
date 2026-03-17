import tkinter as tk
import random
import time
import matplotlib.pyplot as plt

class MentalMathPro:

    def __init__(self, root):
        self.root = root
        self.root.title("Mental Math PRO")
        self.root.geometry("500x400")

        self.score = 0
        self.total = 0
        self.history = []

        self.difficulty = 10
        self.time_left = 60
        self.running = False

        title = tk.Label(root,text="Mental Math PRO",font=("Arial",22))
        title.pack(pady=10)

        self.timer_label = tk.Label(root,text="Time: 60",font=("Arial",14))
        self.timer_label.pack()

        self.question = tk.Label(root,text="",font=("Arial",28))
        self.question.pack(pady=20)

        self.entry = tk.Entry(root,font=("Arial",20),justify="center")
        self.entry.pack()

        self.entry.bind("<Return>",self.check)

        check_btn = tk.Button(root,text="Check",command=self.check)
        check_btn.pack(pady=10)

        start_btn = tk.Button(root,text="Start Speed Challenge",command=self.start)
        start_btn.pack(pady=5)

        graph_btn = tk.Button(root,text="Show Progress Graph",command=self.graph)
        graph_btn.pack(pady=5)

        self.feedback = tk.Label(root,text="")
        self.feedback.pack()

        self.score_label = tk.Label(root,text="Score: 0")
        self.score_label.pack()

    def start(self):
        self.score = 0
        self.total = 0
        self.time_left = 60
        self.running = True
        self.difficulty = 10
        self.history.clear()

        self.next_question()
        self.timer()

    def timer(self):
        if self.running:
            self.timer_label.config(text=f"Time: {self.time_left}")
            self.time_left -= 1

            if self.time_left < 0:
                self.running = False
                self.feedback.config(text="Time Over!")
                return

            self.root.after(1000,self.timer)

    def next_question(self):

        self.num1 = random.randint(1,self.difficulty)
        self.num2 = random.randint(1,self.difficulty)

        self.op = random.choice(["+","-","*"])

        if self.op == "+":
            self.answer = self.num1 + self.num2
        elif self.op == "-":
            self.answer = self.num1 - self.num2
        else:
            self.answer = self.num1 * self.num2

        self.question.config(text=f"{self.num1} {self.op} {self.num2}")
        self.entry.delete(0,tk.END)

    def check(self,event=None):

        if not self.running:
            return

        try:
            user = int(self.entry.get())
        except:
            return

        self.total += 1

        if user == self.answer:
            self.score += 1
            self.feedback.config(text="Correct!",fg="green")
        else:
            self.feedback.config(text=f"Wrong ({self.answer})",fg="red")

        accuracy = self.score/max(1,self.total)
        self.history.append(accuracy)

        if accuracy > 0.8:
            self.difficulty += 5

        if accuracy < 0.4 and self.difficulty > 10:
            self.difficulty -= 3

        self.score_label.config(text=f"Score: {self.score}")

        self.next_question()

    def graph(self):

        if not self.history:
            return

        plt.plot(self.history)
        plt.title("Progress")
        plt.xlabel("Questions")
        plt.ylabel("Accuracy")
        plt.show()


root = tk.Tk()
app = MentalMathPro(root)
root.mainloop()
