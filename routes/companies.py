from flask_restful import Resource, reqparse
from models import Company, db

company_parser = reqparse.RequestParser()
company_parser.add_argument("name", required=True, type=str)
company_parser.add_argument("location", required=False, type=str)

class CompaniesResource(Resource):
    def get(self):
        companies = Company.query.all()
        return [company.to_dict() for company in companies], 200

    def post(self):
        data = company_parser.parse_args()

        # Prevent duplicates
        existing = Company.query.filter_by(name=data["name"]).first()
        if existing:
            return {"message": "Company already exists"}, 409

        company = Company(
            name=data["name"],
            location=data.get("location")
        )

        db.session.add(company)
        db.session.commit()

        return company.to_dict(), 201
