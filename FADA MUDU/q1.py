
import csv
import json
import requests

# Function to calculate grade
def get_grade(total):
    if total >= 90:
        return "A"
    elif total >= 75:
        return "B"
    elif total >= 60:
        return "C"
    elif total >= 40:
        return "D"
    else:
        return "F"

# Function to read CSV and calculate results
def read_students():
    students = []

    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total = int(row["Maths"]) + int(row["Science"]) + int(row["English"])

            student = {
                "Name": row["Name"],
                "Total": total,
                "Grade": get_grade(total / 3)
            }

            students.append(student)

    return students

# Fetch data from API
def get_api_data():
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    return response.json()

# Main program
students = read_students()
api_data = get_api_data()

result = {
    "Students": students,
    "API_Data": api_data
}

# Save combined data into JSON
with open("result.json", "w") as file:
    json.dump(result, file, indent=4)

print("Student results saved successfully!")
