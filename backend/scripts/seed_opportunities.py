
from datetime import datetime

from app import create_app
from app.extensions import db
from app.models.opportunity import Opportunity


def seed_opportunities():
    app = create_app()

    with app.app_context():
        title = (
            "PM-USP Central Sector Scheme of Scholarship "
            "for College and University Students"
        )

        existing = Opportunity.query.filter_by(title=title).first()

        if existing:
            print("Opportunity already exists. Skipping.")
            return

        opportunity = Opportunity(
            title=title,
            organization="Department of Higher Education, Ministry of Education",
            description=(
                "Scholarship for meritorious students from families "
                "with limited income, based on Class 12 board examination "
                "performance. Applicants must meet the official percentile, "
                "regular degree course, institution recognition, income, "
                "and exclusion requirements. B.Tech students may receive "
                "different scholarship amounts depending on their year "
                "of study. Check the official scheme guidelines before applying."
            ),
            type="Scholarship",
            education_level="undergraduate",
            fields="all",
            states="all",
            max_income=450000,
            rural_eligible=False,
            first_generation_eligible=False,
            eligibility_criteria_verified=False,
            deadline=datetime(2026, 12, 31),
            application_url="https://scholarships.gov.in/",
            source_url=(
                "https://web.umang.gov.in/landing/scheme/detail/csss-cus.html"
            ),
        )

        try:
            db.session.add(opportunity)
            db.session.commit()
            print("PM-USP scholarship added successfully.")
        except Exception:
            db.session.rollback()
            raise


if __name__ == "__main__":
    seed_opportunities()
