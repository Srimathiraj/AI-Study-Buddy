import json
import datetime
from datetime import timedelta
import random
import os

class StudyPlanner:
    def __init__(self, syllabus_file="data/syllabus.json", motivation_file="data/motivation.txt"):
        self.syllabus_file = syllabus_file
        self.motivation_file = motivation_file
        self.load_syllabus()
        self.load_motivational_messages()
        
    def load_syllabus(self):
        """Load syllabus data from JSON file"""
        try:
            with open(self.syllabus_file, 'r') as f:
                self.syllabus = json.load(f)
        except FileNotFoundError:
            # Create default syllabus if file doesn't exist
            self.syllabus = {
                "course": "New Course",
                "exam_date": (datetime.date.today() + timedelta(days=90)).strftime("%Y-%m-%d"),
                "topics": []
            }
            self.save_syllabus()
    
    def save_syllabus(self):
        """Save syllabus data to JSON file"""
        with open(self.syllabus_file, 'w') as f:
            json.dump(self.syllabus, f, indent=2)
    
    def load_motivational_messages(self):
        """Load motivational messages from text file"""
        try:
            with open(self.motivation_file, 'r') as f:
                self.motivational_messages = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            self.motivational_messages = [
                "You've got this! Every expert was once a beginner.",
                "Success doesn't come from what you do occasionally, it comes from what you do consistently."
            ]
    
    def get_days_until_exam(self):
        """Calculate days remaining until exam"""
        exam_date = datetime.datetime.strptime(self.syllabus["exam_date"], "%Y-%m-%d").date()
        today = datetime.date.today()
        return (exam_date - today).days
    
    def get_daily_recommendation(self):
        """Get recommended topic to study today using simple ML-inspired algorithm"""
        # Filter out completed topics
        incomplete_topics = [t for t in self.syllabus["topics"] if not t["completed"]]
        
        if not incomplete_topics:
            return None, "All topics completed! Great job!"
        
        days_left = self.get_days_until_exam()
        if days_left <= 0:
            return None, "Exam day! Good luck!"
        
        # Calculate total pages to read
        total_pages = sum(topic["pages"] for topic in incomplete_topics)
        
        # Calculate pages per day needed
        pages_per_day = total_pages / max(days_left, 1)
        
        # Priority weights: high=1.5, medium=1.0, low=0.7
        priority_weights = {"high": 1.5, "medium": 1.0, "low": 0.7}
        
        # Score each topic based on priority and pages
        topic_scores = []
        for topic in incomplete_topics:
            weight = priority_weights.get(topic["priority"], 1.0)
            # Higher score for high priority and smaller topics (easier to complete)
            score = weight * (100 / topic["pages"])
            topic_scores.append((topic, score))
        
        # Sort by score (highest first)
        topic_scores.sort(key=lambda x: x[1], reverse=True)
        
        # Select top topic that fits in today's schedule
        recommended_topic = None
        for topic, score in topic_scores:
            if topic["pages"] <= pages_per_day * 1.5:  # Allow some flexibility
                recommended_topic = topic
                break
        
        # If no topic fits, recommend the highest priority topic
        if recommended_topic is None:
            recommended_topic = topic_scores[0][0]
        
        # Format recommendation message
        days_msg = f"Exam in {days_left} days!" if days_left > 1 else "Exam tomorrow!"
        progress = (len(self.syllabus["topics"]) - len(incomplete_topics)) / len(self.syllabus["topics"]) * 100
        progress_msg = f"Progress: {progress:.1f}% complete"
        
        recommendation = (
            f"📚 Today's Recommendation:\n"
            f"Study '{recommended_topic['name']}' ({recommended_topic['pages']} pages)\n\n"
            f"{days_msg}\n"
            f"{progress_msg}\n\n"
            f"Priority: {recommended_topic['priority'].title()}"
        )
        
        return recommended_topic, recommendation
    
    def get_motivational_message(self):
        """Get a random motivational message"""
        return random.choice(self.motivational_messages)
    
    def mark_topic_completed(self, topic_name):
        """Mark a topic as completed"""
        for topic in self.syllabus["topics"]:
            if topic["name"] == topic_name:
                topic["completed"] = True
                self.save_syllabus()
                return True
        return False
    
    def add_topic(self, name, pages, priority):
        """Add a new topic to the syllabus"""
        self.syllabus["topics"].append({
            "name": name,
            "pages": pages,
            "priority": priority,
            "completed": False
        })
        self.save_syllabus()
    
    def set_exam_date(self, exam_date):
        """Set the exam date"""
        self.syllabus["exam_date"] = exam_date
        self.save_syllabus()