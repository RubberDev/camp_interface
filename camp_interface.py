# Import tkinter
import tkinter as tk
from tkinter import font

# Create window
root = tk.Tk()
root.title("Camp Kikakee™ Admissions Interface")
root.geometry("1280x720")

# Create a frame/container
content = tk.Frame(root).pack()

# Create font
header1 = font.Font(family = "Arial", size=30)

# Define a command
def testcommand():
    print("Test command pressed")

# Create a label
page_Name = tk.Label(content, text = "Camp Kikakee™ Admissions Interface", font = header1).pack()

# Create a button. (frame, text, command/function)
button = tk.Button(content, text = "Test", command=testcommand).pack()

# Constantly run window
root.mainloop()