"""
AI Study Buddy - Main Entry Point

This application helps students plan their study schedule based on:
- Syllabus topics
- Exam date
- Topic priorities
- Pages to read

Features:
- Daily study recommendations
- Progress tracking
- Motivational messages
- Simple UI for managing topics and exam date
"""

from ui import StudyBuddyUI
import tkinter as tk

def main():
    root = tk.Tk()
    app = StudyBuddyUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()