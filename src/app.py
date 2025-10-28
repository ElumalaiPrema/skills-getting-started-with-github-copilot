"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    },
    "Art Club": {
        "description": "Explore your creativity through various art projects",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": []
    },
    "Science Club": {
        "description": "Conduct experiments and learn about scientific principles",
        "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Drama Club": {
        "description": "Participate in theater productions and improve acting skills",
        "schedule": "Tuesdays, 5:00 PM - 7:00 PM",
        "max_participants": 25,
        "participants": []
    },
    "Music Band": {
        "description": "Join the school band and learn to play musical instruments",
        "schedule": "Fridays, 3:00 PM - 5:00 PM",
        "max_participants": 20,
        "participants": []
    },
    "Dance Club": {
        "description": "Learn and perform various dance styles",
        "schedule": "Mondays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": []
    },
    "Photography Club": {
        "description": "Capture moments and learn photography skills",
        "schedule": "Thursdays, 5:00 PM - 7:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Culinary Club": {
        "description": "Explore the art of cooking and baking",
        "schedule": "Wednesdays, 5:00 PM - 7:00 PM",
        "max_participants": 12,
        "participants": []
    },
    "Robotics Club": {
        "description": "Build and program robots for competitions",
        "schedule": "Fridays, 3:00 PM - 5:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Debate Club": {
        "description": "Hone your public speaking and argumentation skills",
        "schedule": "Tuesdays, 7:00 PM - 9:00 PM",
        "max_participants": 20,
        "participants": []
    },
    "Environmental Club": {
        "description": "Promote sustainability and protect the environment",
        "schedule": "Mondays, 5:00 PM - 7:00 PM",
        "max_participants": 15,
        "participants": []
    },
    "Literary Club": {
        "description": "Appreciate and create literary art",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "History Club": {
        "description": "Explore historical events and figures",
        "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Geography Club": {
        "description": "Learn about the world’s landscapes, peoples, and cultures",
        "schedule": "Mondays, 3:30 PM - 5:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Math Club": {
        "description": "Engage in mathematical discussions and problem-solving",
        "schedule": "Tuesdays, 3:30 PM - 5:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Language Club": {
        "description": "Practice and learn new languages",
        "schedule": "Thursdays, 5:00 PM - 7:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Film Club": {
        "description": "Watch and discuss classic and contemporary films",
        "schedule": "Fridays, 7:00 PM - 9:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Anime Club": {
        "description": "Watch and discuss anime series and films",
        "schedule": "Saturdays, 3:00 PM - 5:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Manga Club": {
        "description": "Read and discuss manga, and create your own manga stories",
        "schedule": "Saturdays, 5:00 PM - 7:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "K-Pop Club": {
        "description": "Appreciate and perform K-Pop music and dance",
        "schedule": "Sundays, 3:00 PM - 5:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Baking Club": {
        "description": "Learn and share baking skills and recipes",
        "schedule": "Sundays, 5:00 PM - 7:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Podcast Club": {
        "description": "Create and share podcasts on various topics",
        "schedule": "Mondays, 7:00 PM - 9:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Fashion Club": {
        "description": "Explore fashion design and trends",
        "schedule": "Tuesdays, 7:00 PM - 9:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Volunteer Club": {
        "description": "Engage in community service and volunteer work",
        "schedule": "Wednesdays, 7:00 PM - 9:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Travel Club": {
        "description": "Share and plan trips to interesting destinations",
        "schedule": "Thursdays, 7:00 PM - 9:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Investment Club": {
        "description": "Learn about investing and manage a mock portfolio",
        "schedule": "Fridays, 7:00 PM - 9:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Coding Club": {
        "description": "Improve coding skills and work on projects",
        "schedule": "Saturdays, 7:00 PM - 9:00 PM",
        "max_participants": 10,
        "participants": []
    },
    "Robotics Team": {
        "description": "Compete in robotics competitions and improve engineering skills",
        "schedule": "Sundays, 7:00 PM - 9:00 PM",
        "max_participants": 10,
        "participants": []
    }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}
