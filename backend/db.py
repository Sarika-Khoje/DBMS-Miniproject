from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["college_attendance"]

students_collection = db["students"]
attendance_collection = db["attendance"]