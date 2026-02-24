import sqlite3
import json
from datetime import datetime

def get_db():
    conn = sqlite3.connect('chatbot.db')
    conn.row_factory = sqlite3.Row
    return conn

def get_approved_services():
    conn = get_db()
    services = conn.execute('SELECT * FROM services WHERE status = "approved" ORDER BY name').fetchall()
    conn.close()
    return [dict(s) for s in services]

def get_pending_services():
    conn = get_db()
    services = conn.execute('SELECT * FROM services WHERE status = "pending" ORDER BY created_at DESC').fetchall()
    conn.close()
    return [dict(s) for s in services]

def approve_service(service_id):
    conn = get_db()
    conn.execute('UPDATE services SET status = "approved" WHERE id = ?', (service_id,))
    conn.commit()
    conn.close()

def delete_service(service_id):
    conn = get_db()
    conn.execute('DELETE FROM services WHERE id = ?', (service_id,))
    conn.commit()
    conn.close()

def add_service(name):
    conn = get_db()
    cursor = conn.execute('INSERT INTO services (name, status) VALUES (?, "pending")', (name,))
    service_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return service_id

def add_provider(service_id, name, phone, country, state, city):
    conn = get_db()
    conn.execute('INSERT INTO providers (service_id, name, phone, country, state, city) VALUES (?, ?, ?, ?, ?, ?)', 
                 (service_id, name, phone, country, state, city))
    conn.commit()
    conn.close()

def get_providers(service_id, country, state, city):
    conn = get_db()
    providers = conn.execute('SELECT * FROM providers WHERE service_id = ? AND country = ? AND state = ? AND city = ? ORDER BY name', 
                            (service_id, country, state, city)).fetchall()
    conn.close()
    return [dict(p) for p in providers]

def get_countries():
    conn = get_db()
    countries = conn.execute('SELECT DISTINCT country FROM providers ORDER BY country').fetchall()
    conn.close()
    return [c['country'] for c in countries]

def get_states(country):
    conn = get_db()
    states = conn.execute('SELECT DISTINCT state FROM providers WHERE country = ? ORDER BY state', (country,)).fetchall()
    conn.close()
    return [s['state'] for s in states]

def get_cities(country, state):
    conn = get_db()
    cities = conn.execute('SELECT DISTINCT city FROM providers WHERE country = ? AND state = ? ORDER BY city', 
                         (country, state)).fetchall()
    conn.close()
    return [c['city'] for c in cities]

def save_session(phone, state, data):
    conn = get_db()
    conn.execute('INSERT OR REPLACE INTO sessions (phone, state, data, updated_at) VALUES (?, ?, ?, ?)', 
                 (phone, state, json.dumps(data), datetime.now()))
    conn.commit()
    conn.close()

def get_session(phone):
    conn = get_db()
    session = conn.execute('SELECT * FROM sessions WHERE phone = ?', (phone,)).fetchone()
    conn.close()
    if session:
        return {'state': session['state'], 'data': json.loads(session['data'])}
    return None

def clear_session(phone):
    conn = get_db()
    conn.execute('DELETE FROM sessions WHERE phone = ?', (phone,))
    conn.commit()
    conn.close()

def get_all_providers():
    conn = get_db()
    providers = conn.execute('''
        SELECT p.*, s.name as service_name 
        FROM providers p 
        JOIN services s ON p.service_id = s.id 
        ORDER BY p.created_at DESC
    ''').fetchall()
    conn.close()
    return [dict(p) for p in providers]

def delete_provider(provider_id):
    conn = get_db()
    conn.execute('DELETE FROM providers WHERE id = ?', (provider_id,))
    conn.commit()
    conn.close()
