from flask import Flask, render_template, request, redirect, url_for, flash
import db_helpers as db
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY')

@app.route('/')
def dashboard():
    services = db.get_approved_services()
    pending = db.get_pending_services()
    providers = db.get_all_providers()
    return render_template('dashboard.html', services=services, pending=pending, providers=providers)

@app.route('/approve/<int:service_id>')
def approve(service_id):
    db.approve_service(service_id)
    flash('Service approved successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/reject/<int:service_id>')
def reject(service_id):
    db.delete_service(service_id)
    flash('Service rejected!', 'warning')
    return redirect(url_for('dashboard'))

@app.route('/delete_service/<int:service_id>')
def delete_service(service_id):
    db.delete_service(service_id)
    flash('Service deleted!', 'danger')
    return redirect(url_for('dashboard'))

@app.route('/delete_provider/<int:provider_id>')
def delete_provider(provider_id):
    db.delete_provider(provider_id)
    flash('Provider deleted!', 'danger')
    return redirect(url_for('dashboard'))

@app.route('/add_service', methods=['POST'])
def add_service():
    name = request.form.get('name')
    if name:
        db.add_service(name)
        db.approve_service(db.get_db().execute('SELECT last_insert_rowid()').fetchone()[0])
        flash('Service added successfully!', 'success')
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)
