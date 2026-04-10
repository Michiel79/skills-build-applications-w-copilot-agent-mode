from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from djongo import models
from pymongo import MongoClient

# Define models for teams, activities, leaderboard, and workouts
from django.conf import settings

User = get_user_model()

# Sample data
USERS = [
    {"username": "ironman", "email": "ironman@marvel.com", "first_name": "Tony", "last_name": "Stark", "team": "marvel"},
    {"username": "spiderman", "email": "spiderman@marvel.com", "first_name": "Peter", "last_name": "Parker", "team": "marvel"},
    {"username": "superman", "email": "superman@dc.com", "first_name": "Clark", "last_name": "Kent", "team": "dc"},
    {"username": "batman", "email": "batman@dc.com", "first_name": "Bruce", "last_name": "Wayne", "team": "dc"},
]

TEAMS = [
    {"name": "marvel", "members": ["ironman", "spiderman"]},
    {"name": "dc", "members": ["superman", "batman"]},
]

ACTIVITIES = [
    {"user": "ironman", "activity": "run", "distance": 5},
    {"user": "spiderman", "activity": "cycle", "distance": 10},
    {"user": "superman", "activity": "swim", "distance": 8},
    {"user": "batman", "activity": "walk", "distance": 3},
]

LEADERBOARD = [
    {"user": "ironman", "points": 100},
    {"user": "spiderman", "points": 90},
    {"user": "superman", "points": 110},
    {"user": "batman", "points": 80},
]

WORKOUTS = [
    {"name": "Pushups", "description": "Do 20 pushups"},
    {"name": "Situps", "description": "Do 30 situps"},
]

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        client = MongoClient(settings.DATABASES['default']['CLIENT']['host'])
        db = client[settings.DATABASES['default']['NAME']]

        # Drop collections if they exist
        db.users.drop()
        db.teams.drop()
        db.activities.drop()
        db.leaderboard.drop()
        db.workouts.drop()

        # Insert users
        db.users.insert_many(USERS)
        db.users.create_index([('email', 1)], unique=True)
        self.stdout.write(self.style.SUCCESS('Inserted users'))

        # Insert teams
        db.teams.insert_many(TEAMS)
        self.stdout.write(self.style.SUCCESS('Inserted teams'))

        # Insert activities
        db.activities.insert_many(ACTIVITIES)
        self.stdout.write(self.style.SUCCESS('Inserted activities'))

        # Insert leaderboard
        db.leaderboard.insert_many(LEADERBOARD)
        self.stdout.write(self.style.SUCCESS('Inserted leaderboard'))

        # Insert workouts
        db.workouts.insert_many(WORKOUTS)
        self.stdout.write(self.style.SUCCESS('Inserted workouts'))

        self.stdout.write(self.style.SUCCESS('Database populated successfully!'))
