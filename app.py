from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///job.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(100))
    role = db.Column(db.String(100))
    status = db.Column(db.String(20))

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    search_query = request.args.get("q")
    status_filter = request.args.get("status")
    query = Job.query
    if search_query:
        query = query.filter(
            Job.company.contains(search_query) |
            Job.role.contains(search_query)
        )
    if status_filter and status_filter != "All":
        query = query.filter_by(status=status_filter)
    jobs = query.order_by(Job.id.desc()).all()
    return render_template("index.html", jobs=jobs, search_query=search_query, status_filter=status_filter)


@app.route("/add", methods=["GET", "POST"])
def add_job():
    if request.method == "POST":
        company = request.form.get("company")
        role = request.form.get("role")
        status = request.form.get("status")

        new_job = Job(company=company, role=role, status=status)
        db.session.add(new_job)
        db.session.commit()
        return redirect(url_for("home"))

    return render_template("add_job.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_job(id):
    job = Job.query.get_or_404(id)

    if request.method == "POST":
        job.company = request.form.get("company")
        job.role = request.form.get("role")
        job.status = request.form.get("status")
        db.session.commit()
        return redirect(url_for("home"))

    return render_template("edit_job.html", job=job)

@app.route("/delete/<int:id>")
def delete_job(id):
    job = Job.query.get_or_404(id)
    db.session.delete(job)
    db.session.commit()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
