from extensions import db

class Scheme(db.Model):

    id = db.Column(db.Integer,
                   primary_key=True)

    scheme_name = db.Column(db.String(200))

    description = db.Column(db.Text)

    eligibility = db.Column(db.Text)