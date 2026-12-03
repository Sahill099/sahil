"""
Personal website in Flask. Pages live in the templates/ folder.  Run:  pip install flask  &&  python app.py
Then open http://127.0.0.1:5000
Edit the PROFILE dict below to make it yours.
"""
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "change-me-before-deploying"

# ----------------------------------------------------------------- YOUR DATA
PROFILE = {
    "name": "Sahil Arora",
    "initials": "SA",
    "title": "Aspiring Cloud & DevOps Engineer",
    "tagline": "BCA graduate learning to build, ship and run reliable software in the cloud.",
    "location": "India",
    "email": "Sahilarora3584@gmail.com",
    "bio": [
        "I'm Sahil, a Bachelor of Computer Applications graduate working towards a career "
        "in cloud computing and DevOps. I enjoy the point where code meets infrastructure: "
        "automating deployments, containerising apps and making systems easier to run.",
        "I'm learning by building. My projects cover Linux, Git, Docker, CI/CD pipelines and "
        "infrastructure as code on AWS. I'm looking for an internship or entry-level role "
        "where I can learn from an engineering team and contribute from day one.",
    ],
    "stats": [("BCA", "degree"), ("Cloud + DevOps", "focus area"), ("Open", "to internships")],
    "skills": [("Linux & Shell", 75), ("Git & GitHub", 80), ("Python", 70),
               ("AWS (EC2, S3, IAM, VPC)", 60), ("Docker", 65), ("CI/CD (GitHub Actions)", 60),
               ("Terraform", 45), ("Kubernetes", 40)],
    "experience": [
        ("Now", "Cloud & DevOps learning path", "Self-study and hands-on labs",
         "Building projects on AWS, Docker and CI/CD, and preparing for cloud certification."),
        ("Graduated", "Bachelor of Computer Applications (BCA)", "Chandigarh University",
         "Studied programming, databases, operating systems, networking and software engineering."),
    ],
    "projects": [
        {"title": "CI/CD Pipeline for a Flask App", "kind": "DevOps",
         "desc": "GitHub Actions pipeline that tests, builds a Docker image and deploys on every push.",
         "tags": ["GitHub Actions", "Docker", "Python"]},
        {"title": "Dockerised Web Stack", "kind": "DevOps",
         "desc": "A web app, database and reverse proxy running together with Docker Compose.",
         "tags": ["Docker", "Nginx", "PostgreSQL"]},
        {"title": "AWS Static Site Hosting", "kind": "Cloud",
         "desc": "Website hosted on S3 with CloudFront, HTTPS and a custom domain.",
         "tags": ["AWS S3", "CloudFront", "Route 53"]},
        {"title": "Infrastructure as Code with Terraform", "kind": "Cloud",
         "desc": "Terraform scripts that create a VPC, subnets and an EC2 server in one command.",
         "tags": ["Terraform", "AWS", "VPC"]},
        {"title": "Server Monitoring Dashboard", "kind": "DevOps",
         "desc": "Prometheus and Grafana dashboard tracking CPU, memory and uptime with alerts.",
         "tags": ["Prometheus", "Grafana", "Linux"]},
        {"title": "Backup Automation Scripts", "kind": "Automation",
         "desc": "Shell and Python scripts that back up files to cloud storage on a schedule.",
         "tags": ["Bash", "Python", "Cron"]},
    ],
    "roles": ["cloud computing", "DevOps automation", "CI/CD pipelines",
              "infrastructure as code", "Docker and containers"],
    "tools": ["Linux", "Git", "Docker", "AWS", "Terraform", "GitHub Actions", "Kubernetes",
              "Python", "Nginx", "Prometheus", "Grafana", "Bash"],
    "roadmap": [("In progress", "AWS Cloud Practitioner exam prep"),
                ("In progress", "Docker, Compose and GitHub Actions projects"),
                ("Planned", "Terraform on AWS"),
                ("Planned", "Kubernetes fundamentals (CKA path)"),
                ("Planned", "AWS Solutions Architect Associate")],
    "testimonials": [],
    "links": [("GitHub", "https://github.com/Sahill099"), ("LinkedIn", "https://linkedin.com/")],
}

NAV = [("home", "Home"), ("about", "About"), ("projects", "Projects"), ("contact", "Contact")]

# ----------------------------------------------------------------- ROUTES
@app.context_processor
def inject():
    return {"p": PROFILE, "nav": NAV}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/projects")
def projects():
    kinds = sorted({x["kind"] for x in PROFILE["projects"]})
    return render_template("projects.html", kinds=kinds)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if not (name and "@" in email and message):
            flash("Please fill in your name, a valid email, and a message.", "error")
        else:
            # Replace with real email sending or database storage.
            print(f"New message from {name} <{email}>: {message}")
            flash(f"Thanks {name}, your message is sent. I'll reply within two days.", "ok")
            return redirect(url_for("contact"))
    return render_template("contact.html")


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
