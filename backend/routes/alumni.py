from flask import Blueprint, request, render_template, redirect, url_for, Response
from werkzeug.utils import secure_filename
import os
import csv
from models import Alumni
from extensions import db
from flask import current_app

bp = Blueprint('alumni', __name__, url_prefix='/alumni')

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        full_name = request.form['full_name']
        email = request.form['email']
        graduation_year = request.form['graduation_year']
        current_job = request.form['current_job']
        linkedin_url = request.form['linkedin_url']
        github_url = request.form['github_url']
        job_status = request.form['job_status']
        interests = request.form['interests']
        bio = request.form['bio']
        resume = request.files['resume']

        filename = secure_filename(resume.filename)
        resume_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        resume.save(resume_path)

        new_alumni = Alumni(
            full_name=full_name,
            email=email,
            graduation_year=graduation_year,
            current_job=current_job,
            linkedin_url=linkedin_url,
            github_url=github_url,
            resume_path=os.path.relpath(resume_path, start=os.path.dirname(__file__) + '/../'),
            status='pending',
            job_status=job_status,
            interests=interests,
            bio=bio
        )
        db.session.add(new_alumni)
        db.session.commit()

        return redirect(url_for('alumni.register'))

    return render_template('register.html')

@bp.route('/view')
def view_alumni():
    status_filter = request.args.get('status')
    year_filter = request.args.get('year')

    query = Alumni.query
    if status_filter:
        query = query.filter_by(status=status_filter)
    if year_filter:
        query = query.filter_by(graduation_year=year_filter)

    alumni_list = query.all()
    return render_template('view_alumni.html', alumni_list=alumni_list, status_filter=status_filter, year_filter=year_filter)

@bp.route('/verify/<int:alumni_id>', methods=['POST'])
def verify_alumni(alumni_id):
    alumni = Alumni.query.get_or_404(alumni_id)
    alumni.status = 'verified'
    db.session.commit()
    return redirect(url_for('alumni.view_alumni'))

@bp.route('/delete/<int:alumni_id>', methods=['POST'])
def delete_alumni(alumni_id):
    alumni = Alumni.query.get_or_404(alumni_id)
    db.session.delete(alumni)
    db.session.commit()
    return redirect(url_for('alumni.view_alumni'))

@bp.route('/export')
def export_csv():
    alumni_list = Alumni.query.all()

    def generate():
        yield 'Full Name,Email,Graduation Year,Current Job,LinkedIn,GitHub,Resume,Status,Job Status,Interests,Bio\n'
        for alumni in alumni_list:
            row = [
                alumni.full_name,
                alumni.email,
                str(alumni.graduation_year),
                alumni.current_job,
                alumni.linkedin_url,
                alumni.github_url,
                alumni.resume_path,
                alumni.status,
                alumni.job_status or '',
                alumni.interests or '',
                alumni.bio.replace('\n', ' ') if alumni.bio else ''
            ]
            yield ','.join(row) + '\n'

    return Response(generate(), mimetype='text/csv',
                    headers={"Content-Disposition": "attachment;filename=alumni_data.csv"})

@bp.route('/directory')
def alumni_directory():
    verified_alumni = Alumni.query.filter_by(status='verified').all()
    return render_template('directory.html', alumni_list=verified_alumni)
