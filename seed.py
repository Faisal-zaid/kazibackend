from app import app  # make sure app imports db correctly
from models import db, User, Company, Job
from werkzeug.security import generate_password_hash

# 🔹 Run inside app context
with app.app_context():
    # ---------------------------
    # RESET DATABASE (optional)
    # ---------------------------
    db.drop_all()
    db.create_all()

    # ---------------------------
    # CREATE USERS
    # ---------------------------
    employer = User(
        name="Test Employer",
        email="employer@test.com",
        password=generate_password_hash("test123"),  # never plain text
        role="employer"
    )

    job_seeker = User(
        name="John Jobseeker",
        email="john@example.com",
        password=generate_password_hash("password123"),
        role="job_seeker"
    )

    db.session.add_all([employer, job_seeker])
    db.session.commit()

    # ---------------------------
    # CREATE COMPANIES
    # ---------------------------
    company1 = Company(name="Tech Corp", location="Nairobi")
    company2 = Company(name="Design Studio", location="Mombasa")

    db.session.add_all([company1, company2])
    db.session.commit()

    # ---------------------------
    # CREATE JOBS
    # ---------------------------
    job1 = Job(
        title="Frontend Developer",
        description="Build amazing web apps",
        job_type="remote",
        education="degree",
        salary_min=50000,
        salary_max=80000,
        location=None,
        company_id=company1.id,
        employer_id=employer.id
    )

    job2 = Job(
        title="Graphic Designer",
        description="Design stunning visuals",
        job_type="hybrid",
        education="diploma",
        salary_min=30000,
        salary_max=50000,
        location="Mombasa",
        company_id=company2.id,
        employer_id=employer.id
    )

    db.session.add_all([job1, job2])
    db.session.commit()

    print("✅ Database seeded successfully!")
