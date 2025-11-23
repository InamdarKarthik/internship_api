from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample internship data
INTERNSHIPS = [
    {
        "id": 1,
        "company": "TechNova",
        "role": "Python Developer Intern",
        "location": "Remote",
        "experience_level": "Fresher",
        "stipend": "15000",
        "duration_months": 3,
        "skills_required": ["Python", "Flask", "Git"]
    },
    {
        "id": 2,
        "company": "DataWave Labs",
        "role": "Data Science Intern",
        "location": "Bangalore",
        "experience_level": "Fresher",
        "stipend": "20000",
        "duration_months": 6,
        "skills_required": ["Python", "Pandas", "Machine Learning"]
    },
    {
        "id": 3,
        "company": "EmbedX Systems",
        "role": "Embedded Systems Intern",
        "location": "Pune",
        "experience_level": "Junior",
        "stipend": "18000",
        "duration_months": 4,
        "skills_required": ["C", "ARM Cortex", "RTOS"]
    },
    {
        "id": 4,
        "company": "CloudForge",
        "role": "DevOps Intern",
        "location": "Remote",
        "experience_level": "Fresher",
        "stipend": "17000",
        "duration_months": 3,
        "skills_required": ["Linux", "Docker", "CI/CD"]
    },
    {
        "id": 5,
        "company": "CyberShield",
        "role": "Cybersecurity Intern",
        "location": "Hyderabad",
        "experience_level": "Junior",
        "stipend": "22000",
        "duration_months": 6,
        "skills_required": ["Networking", "Python", "Linux"]
    }
]


@app.route("/")
def home():
    return jsonify({
        "message": "Internship API is running",
        "endpoints": [
            "/internships",
            "/internships?location=Remote",
            "/internships?experience_level=Fresher",
            "/internships/1"
        ]
    })


@app.route("/internships", methods=["GET"])
def get_internships():
    """
    GET /internships
    Optional query params:
      - location
      - role
      - experience_level
    Example:
      /internships?location=Remote&experience_level=Fresher
    """
    location = request.args.get("location", default=None, type=str)
    role = request.args.get("role", default=None, type=str)
    experience_level = request.args.get("experience_level", default=None, type=str)

    filtered = INTERNSHIPS

    if location:
        filtered = [job for job in filtered if job["location"].lower() == location.lower()]

    if role:
        filtered = [job for job in filtered if job["role"].lower() == role.lower()]

    if experience_level:
        filtered = [
            job for job in filtered
            if job["experience_level"].lower() == experience_level.lower()
        ]

    return jsonify({
        "count": len(filtered),
        "results": filtered
    })


@app.route("/internships/<int:job_id>", methods=["GET"])
def get_internship_by_id(job_id):
    """
    GET /internships/<id>
    Example:
      /internships/1
    """
    job = next((job for job in INTERNSHIPS if job["id"] == job_id), None)
    if job is None:
        return jsonify({"error": "Internship not found"}), 404

    return jsonify(job)


if __name__ == "__main__":
    app.run(debug=True)
