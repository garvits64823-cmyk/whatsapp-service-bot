from flask import Flask, request, send_file
from twilio.twiml.messaging_response import MessagingResponse
from twilio.rest import Client
import os
from dotenv import load_dotenv
import db_helpers as db

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY')

twilio_client = Client(os.getenv('TWILIO_ACCOUNT_SID'), os.getenv('TWILIO_AUTH_TOKEN'))
ADMIN_PHONE = os.getenv('ADMIN_PHONE_NUMBER')
TWILIO_WHATSAPP = os.getenv('TWILIO_WHATSAPP_NUMBER')

def send_whatsapp_message(to, body):
    twilio_client.messages.create(from_=TWILIO_WHATSAPP, body=body, to=to)

def send_whatsapp_media(to, body, media_url):
    twilio_client.messages.create(from_=TWILIO_WHATSAPP, body=body, media_url=[media_url], to=to)

@app.route('/webhook', methods=['POST'])
def webhook():
    incoming_msg = request.values.get('Body', '').strip()
    from_number = request.values.get('From', '')
    
    resp = MessagingResponse()
    msg = resp.message()
    
    session = db.get_session(from_number)
    
    if not session or incoming_msg.lower() in ['hi', 'hello', 'start', 'menu']:
        db.clear_session(from_number)
        msg.body("Welcome! 👋\n\n1️⃣ Book a Service\n2️⃣ Provide a Service\n\nReply with 1 or 2")
        db.save_session(from_number, 'MAIN_MENU', {})
        return str(resp)
    
    state = session['state']
    data = session['data']
    
    # BOOK SERVICE FLOW
    if state == 'MAIN_MENU':
        if incoming_msg == '1':
            services = db.get_approved_services()
            if not services:
                msg.body("No services available yet.")
                return str(resp)
            text = "Choose a service:\n\n"
            for i, s in enumerate(services, 1):
                text += f"{i}️⃣ {s['name']}\n"
            msg.body(text)
            db.save_session(from_number, 'SELECT_SERVICE_BOOK', {'services': services})
        elif incoming_msg == '2':
            services = db.get_approved_services()
            text = "Choose a service to register:\n\n"
            for i, s in enumerate(services, 1):
                text += f"{i}️⃣ {s['name']}\n"
            text += f"{len(services)+1}️⃣ Create New Service"
            msg.body(text)
            db.save_session(from_number, 'SELECT_SERVICE_PROVIDE', {'services': services})
        else:
            msg.body("Invalid option. Reply 1 or 2")
    
    elif state == 'SELECT_SERVICE_BOOK':
        try:
            choice = int(incoming_msg) - 1
            service = data['services'][choice]
            countries = db.get_countries()
            if not countries:
                msg.body("No providers available yet. Type 'menu' to go back.")
                db.clear_session(from_number)
                return str(resp)
            text = "Select Country:\n\n"
            for i, c in enumerate(countries, 1):
                text += f"{i}️⃣ {c}\n"
            msg.body(text)
            data['selected_service'] = service
            data['countries'] = countries
            db.save_session(from_number, 'SELECT_COUNTRY', data)
        except:
            msg.body("Invalid choice. Try again.")
    
    elif state == 'SELECT_COUNTRY':
        try:
            choice = int(incoming_msg) - 1
            country = data['countries'][choice]
            states = db.get_states(country)
            text = "Select State:\n\n"
            for i, s in enumerate(states, 1):
                text += f"{i}️⃣ {s}\n"
            msg.body(text)
            data['selected_country'] = country
            data['states'] = states
            db.save_session(from_number, 'SELECT_STATE', data)
        except:
            msg.body("Invalid choice. Try again.")
    
    elif state == 'SELECT_STATE':
        try:
            choice = int(incoming_msg) - 1
            state_name = data['states'][choice]
            cities = db.get_cities(data['selected_country'], state_name)
            text = "Select City:\n\n"
            for i, c in enumerate(cities, 1):
                text += f"{i}️⃣ {c}\n"
            msg.body(text)
            data['selected_state'] = state_name
            data['cities'] = cities
            db.save_session(from_number, 'SELECT_CITY', data)
        except:
            msg.body("Invalid choice. Try again.")
    
    elif state == 'SELECT_CITY':
        try:
            choice = int(incoming_msg) - 1
            city = data['cities'][choice]
            providers = db.get_providers(data['selected_service']['id'], data['selected_country'], 
                                        data['selected_state'], city)
            
            if not providers:
                msg.body(f"No {data['selected_service']['name']} found in {city}. Type 'menu' to start over.")
                db.clear_session(from_number)
                return str(resp)
            
            text = f"📋 {data['selected_service']['name']} in {city}:\n\n"
            for p in providers:
                text += f"👤 {p['name']}\n📞 {p['phone']}\n\n"
            
            msg.body(text + "Type 'menu' for main menu")
            db.clear_session(from_number)
        except:
            msg.body("Invalid choice. Try again.")
    
    # PROVIDE SERVICE FLOW
    elif state == 'SELECT_SERVICE_PROVIDE':
        try:
            choice = int(incoming_msg) - 1
            if choice == len(data['services']):
                msg.body("Enter the name of the new service:")
                db.save_session(from_number, 'CREATE_SERVICE', data)
            else:
                service = data['services'][choice]
                msg.body("Enter your name:")
                data['selected_service'] = service
                db.save_session(from_number, 'ENTER_NAME', data)
        except:
            msg.body("Invalid choice. Try again.")
    
    elif state == 'CREATE_SERVICE':
        service_name = incoming_msg
        db.add_service(service_name)
        msg.body(f"Service '{service_name}' submitted for admin approval. You'll be notified once approved.")
        send_whatsapp_message(ADMIN_PHONE, f"New service request: '{service_name}'\nGo to admin panel to approve.")
        db.clear_session(from_number)
    
    elif state == 'ENTER_NAME':
        data['provider_name'] = incoming_msg
        msg.body("Enter your phone number:")
        db.save_session(from_number, 'ENTER_PHONE', data)
    
    elif state == 'ENTER_PHONE':
        data['provider_phone'] = incoming_msg
        msg.body("Enter your country:")
        db.save_session(from_number, 'ENTER_COUNTRY', data)
    
    elif state == 'ENTER_COUNTRY':
        data['provider_country'] = incoming_msg
        msg.body("Enter your state:")
        db.save_session(from_number, 'ENTER_STATE', data)
    
    elif state == 'ENTER_STATE':
        data['provider_state'] = incoming_msg
        msg.body("Enter your city:")
        db.save_session(from_number, 'ENTER_CITY', data)
    
    elif state == 'ENTER_CITY':
        data['provider_city'] = incoming_msg
        db.add_provider(data['selected_service']['id'], data['provider_name'], data['provider_phone'],
                       data['provider_country'], data['provider_state'], data['provider_city'])
        msg.body(f"✅ Registration successful!\n\nYou're now listed as a {data['selected_service']['name']} in {data['provider_city']}.\n\nType 'menu' for main menu")
        db.clear_session(from_number)
    
    return str(resp)

@app.route('/')
def home():
    return "WhatsApp Chatbot is running!"

if __name__ == '__main__':
    app.run(debug=True, port=5000)
