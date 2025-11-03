from extensions import db

class Alumni(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    graduation_year = db.Column(db.Integer)
    current_job = db.Column(db.String(100))
    linkedin_url = db.Column(db.String(255))
    github_url = db.Column(db.String(255))
    resume_path = db.Column(db.String(255))
    status = db.Column(db.Enum('pending', 'verified'), default='pending')
    job_status = db.Column(db.String(50))     # NEW
    interests = db.Column(db.String(255))     # NEW
    bio = db.Column(db.Text)                  # NEW
