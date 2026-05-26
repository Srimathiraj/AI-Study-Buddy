import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import datetime
from study_planner import StudyPlanner

class StudyBuddyUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Study Buddy")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Set color scheme
        self.bg_color = "#f0f5ff"
        self.button_color = "#4a6fa5"
        self.text_color = "#2c3e50"
        self.highlight_color = "#6b8cbc"
        
        self.root.configure(bg=self.bg_color)
        
        # Initialize planner
        self.planner = StudyPlanner()
        
        # Create UI elements
        self.create_widgets()
        self.update_display()
    
    def create_widgets(self):
        # Header frame
        header_frame = tk.Frame(self.root, bg=self.bg_color)
        header_frame.pack(pady=10, padx=20, fill="x")
        
        title_label = tk.Label(
            header_frame, 
            text="📚 AI Study Buddy", 
            font=("Arial", 24, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            header_frame,
            text="Your personalized study companion",
            font=("Arial", 12),
            bg=self.bg_color,
            fg="#555555"
        )
        subtitle_label.pack()
        
        # Main content frame
        content_frame = tk.Frame(self.root, bg=self.bg_color)
        content_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Recommendation section
        rec_frame = tk.LabelFrame(
            content_frame, 
            text="Today's Study Plan", 
            font=("Arial", 12, "bold"),
            bg=self.bg_color,
            fg=self.text_color,
            padx=15,
            pady=10
        )
        rec_frame.pack(fill="both", expand=True, pady=(0, 15))
        
        self.recommendation_text = tk.Text(
            rec_frame,
            height=8,
            wrap="word",
            font=("Arial", 11),
            bg="white",
            relief="flat",
            padx=10,
            pady=10
        )
        self.recommendation_text.pack(fill="both", expand=True)
        
        # Motivation section
        mot_frame = tk.LabelFrame(
            content_frame, 
            text="Daily Motivation", 
            font=("Arial", 12, "bold"),
            bg=self.bg_color,
            fg=self.text_color,
            padx=15,
            pady=10
        )
        mot_frame.pack(fill="x", pady=(0, 15))
        
        self.motivation_label = tk.Label(
            mot_frame,
            text="",
            font=("Arial", 11, "italic"),
            bg=self.bg_color,
            fg=self.text_color,
            wraplength=500,
            justify="center"
        )
        self.motivation_label.pack(pady=5)
        
        # Buttons frame
        button_frame = tk.Frame(content_frame, bg=self.bg_color)
        button_frame.pack(fill="x")
        
        # Action buttons
        self.complete_btn = tk.Button(
            button_frame,
            text="Mark Topic Completed",
            command=self.mark_completed,
            bg=self.button_color,
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=5
        )
        self.complete_btn.pack(side="left", padx=(0, 10))
        
        self.add_topic_btn = tk.Button(
            button_frame,
            text="Add New Topic",
            command=self.add_topic,
            bg=self.highlight_color,
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=5
        )
        self.add_topic_btn.pack(side="left", padx=(0, 10))
        
        self.set_exam_btn = tk.Button(
            button_frame,
            text="Set Exam Date",
            command=self.set_exam_date,
            bg=self.highlight_color,
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=5
        )
        self.set_exam_btn.pack(side="left", padx=(0, 10))
        
        self.refresh_btn = tk.Button(
            button_frame,
            text="Refresh Plan",
            command=self.update_display,
            bg="#5cb85c",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=5
        )
        self.refresh_btn.pack(side="right")
    
    def update_display(self):
        """Update the recommendation and motivation display"""
        # Get recommendation
        topic, recommendation = self.planner.get_daily_recommendation()
        self.recommendation_text.config(state="normal")
        self.recommendation_text.delete(1.0, tk.END)
        self.recommendation_text.insert(tk.END, recommendation)
        self.recommendation_text.config(state="disabled")
        
        # Get motivation
        motivation = self.planner.get_motivational_message()
        self.motivation_label.config(text=motivation)
        
        # Enable/disable complete button based on recommendation
        if topic is None:
            self.complete_btn.config(state="disabled")
        else:
            self.complete_btn.config(state="normal")
            self.current_topic = topic["name"]
    
    def mark_completed(self):
        """Mark the current topic as completed"""
        if hasattr(self, 'current_topic'):
            success = self.planner.mark_topic_completed(self.current_topic)
            if success:
                messagebox.showinfo("Success", f"'{self.current_topic}' marked as completed!")
                self.update_display()
            else:
                messagebox.showerror("Error", "Failed to mark topic as completed.")
    
    def add_topic(self):
        """Add a new topic to the syllabus"""
        # Create dialog window
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Topic")
        dialog.geometry("350x250")
        dialog.resizable(False, False)
        dialog.configure(bg=self.bg_color)
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Topic name
        tk.Label(dialog, text="Topic Name:", bg=self.bg_color).pack(pady=(15, 5))
        name_entry = tk.Entry(dialog, width=40)
        name_entry.pack()
        
        # Pages
        tk.Label(dialog, text="Number of Pages:", bg=self.bg_color).pack(pady=(10, 5))
        pages_entry = tk.Entry(dialog, width=40)
        pages_entry.pack()
        
        # Priority
        tk.Label(dialog, text="Priority:", bg=self.bg_color).pack(pady=(10, 5))
        priority_var = tk.StringVar(value="medium")
        priority_frame = tk.Frame(dialog, bg=self.bg_color)
        priority_frame.pack()
        tk.Radiobutton(priority_frame, text="High", variable=priority_var, value="high", bg=self.bg_color).pack(side="left")
        tk.Radiobutton(priority_frame, text="Medium", variable=priority_var, value="medium", bg=self.bg_color).pack(side="left")
        tk.Radiobutton(priority_frame, text="Low", variable=priority_var, value="low", bg=self.bg_color).pack(side="left")
        
        def save_topic():
            name = name_entry.get().strip()
            pages_str = pages_entry.get().strip()
            
            if not name:
                messagebox.showerror("Error", "Please enter a topic name.")
                return
            
            try:
                pages = int(pages_str)
                if pages <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number of pages (positive integer).")
                return
            
            self.planner.add_topic(name, pages, priority_var.get())
            messagebox.showinfo("Success", "Topic added successfully!")
            dialog.destroy()
            self.update_display()
        
        tk.Button(
            dialog,
            text="Add Topic",
            command=save_topic,
            bg=self.button_color,
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=5
        ).pack(pady=20)
    
    def set_exam_date(self):
        """Set the exam date"""
        current_date = datetime.datetime.strptime(self.planner.syllabus["exam_date"], "%Y-%m-%d")
        current_str = current_date.strftime("%Y-%m-%d")
        
        new_date = simpledialog.askstring(
            "Set Exam Date",
            "Enter exam date (YYYY-MM-DD):",
            initialvalue=current_str
        )
        
        if new_date:
            try:
                # Validate date format
                datetime.datetime.strptime(new_date, "%Y-%m-%d")
                self.planner.set_exam_date(new_date)
                messagebox.showinfo("Success", "Exam date updated!")
                self.update_display()
            except ValueError:
                messagebox.showerror("Error", "Invalid date format. Please use YYYY-MM-DD.")

if __name__ == "__main__":
    root = tk.Tk()
    app = StudyBuddyUI(root)
    root.mainloop()