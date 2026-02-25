import telebot
from telebot import types
import os
from dotenv import load_dotenv
import db_helpers as db

load_dotenv()

BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
ADMIN_CHAT_ID = os.getenv('ADMIN_TELEGRAM_ID')

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start', 'menu', 'hi'])
def start_message(message):
    chat_id = message.chat.id
    db.clear_session(str(chat_id))
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton('📱 Book a Service'))
    markup.add(types.KeyboardButton('👷 Provide a Service'))
    
    # Show admin button only to admin
    if str(chat_id) == ADMIN_CHAT_ID:
        markup.add(types.KeyboardButton('⚙️ Admin Panel'))
    
    bot.send_message(chat_id, "Welcome! 👋\n\nWhat would you like to do?", reply_markup=markup)
    db.save_session(str(chat_id), 'MAIN_MENU', {})

@bot.message_handler(commands=['admin'])
def admin_panel(message):
    chat_id = str(message.chat.id)
    
    if chat_id != ADMIN_CHAT_ID:
        bot.send_message(chat_id, "❌ You don't have admin access.")
        return
    
    pending = db.get_pending_services()
    
    if not pending:
        bot.send_message(chat_id, "✅ No pending service approvals.")
        return
    
    for service in pending:
        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton('✅ Approve', callback_data=f'approve_{service["id"]}'),
            types.InlineKeyboardButton('❌ Reject', callback_data=f'reject_{service["id"]}')
        )
        bot.send_message(chat_id, f"📋 New Service Request:\n\n**{service['name']}**\n\nApprove or reject?", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    chat_id = str(call.message.chat.id)
    
    if chat_id != ADMIN_CHAT_ID:
        bot.answer_callback_query(call.id, "❌ Unauthorized")
        return
    
    action, service_id = call.data.split('_')
    service_id = int(service_id)
    
    if action == 'approve':
        db.approve_service(service_id)
        bot.edit_message_text("✅ Service approved!", chat_id, call.message.message_id)
        bot.answer_callback_query(call.id, "Service approved!")
    elif action == 'reject':
        db.delete_service(service_id)
        bot.edit_message_text("❌ Service rejected!", chat_id, call.message.message_id)
        bot.answer_callback_query(call.id, "Service rejected!")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    chat_id = str(message.chat.id)
    text = message.text.strip()
    
    session = db.get_session(chat_id)
    
    if not session:
        start_message(message)
        return
    
    state = session['state']
    data = session['data']
    
    if state == 'MAIN_MENU':
        if text == '⚙️ Admin Panel':
            admin_panel(message)
            return
        
        if text == '📱 Book a Service':
            services = db.get_approved_services()
            if not services:
                bot.send_message(chat_id, "No services available yet.")
                return
            
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            for s in services:
                markup.add(types.KeyboardButton(s['name']))
            markup.add(types.KeyboardButton('🔙 Back to Menu'))
            
            bot.send_message(chat_id, "Choose a service:", reply_markup=markup)
            db.save_session(chat_id, 'SELECT_SERVICE_BOOK', {'services': services})
        
        elif text == '👷 Provide a Service':
            services = db.get_approved_services()
            
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            for s in services:
                markup.add(types.KeyboardButton(s['name']))
            markup.add(types.KeyboardButton('➕ Create New Service'))
            markup.add(types.KeyboardButton('🔙 Back to Menu'))
            
            bot.send_message(chat_id, "Choose a service to register:", reply_markup=markup)
            db.save_session(chat_id, 'SELECT_SERVICE_PROVIDE', {'services': services})
    
    elif state == 'SELECT_SERVICE_BOOK':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        services = data['services']
        service = next((s for s in services if s['name'] == text), None)
        
        if not service:
            bot.send_message(chat_id, "Invalid choice. Try again.")
            return
        
        countries = db.get_countries()
        if not countries:
            bot.send_message(chat_id, "No providers available yet.")
            start_message(message)
            return
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        for c in countries:
            markup.add(types.KeyboardButton(c))
        markup.add(types.KeyboardButton('🔙 Back to Menu'))
        
        bot.send_message(chat_id, "Select Country:", reply_markup=markup)
        data['selected_service'] = service
        data['countries'] = countries
        db.save_session(chat_id, 'SELECT_COUNTRY', data)
    
    elif state == 'SELECT_COUNTRY':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        states = db.get_states(text)
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        for s in states:
            markup.add(types.KeyboardButton(s))
        markup.add(types.KeyboardButton('🔙 Back to Menu'))
        
        bot.send_message(chat_id, "Select State:", reply_markup=markup)
        data['selected_country'] = text
        data['states'] = states
        db.save_session(chat_id, 'SELECT_STATE', data)
    
    elif state == 'SELECT_STATE':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        cities = db.get_cities(data['selected_country'], text)
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        for c in cities:
            markup.add(types.KeyboardButton(c))
        markup.add(types.KeyboardButton('🔙 Back to Menu'))
        
        bot.send_message(chat_id, "Select City:", reply_markup=markup)
        data['selected_state'] = text
        data['cities'] = cities
        db.save_session(chat_id, 'SELECT_CITY', data)
    
    elif state == 'SELECT_CITY':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        providers = db.get_providers(data['selected_service']['id'], data['selected_country'], 
                                    data['selected_state'], text)
        
        if not providers:
            bot.send_message(chat_id, f"No {data['selected_service']['name']} found in {text}.")
            start_message(message)
            return
        
        response = f"📋 {data['selected_service']['name']} in {text}:\n\n"
        for p in providers:
            response += f"👤 {p['name']}\n📞 {p['phone']}\n\n"
        
        bot.send_message(chat_id, response)
        start_message(message)
    
    elif state == 'SELECT_SERVICE_PROVIDE':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        if text == '➕ Create New Service':
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(types.KeyboardButton('🔙 Back to Menu'))
            bot.send_message(chat_id, "Enter the name of the new service:", reply_markup=markup)
            db.save_session(chat_id, 'CREATE_SERVICE', data)
            return
        
        services = data['services']
        service = next((s for s in services if s['name'] == text), None)
        
        if not service:
            bot.send_message(chat_id, "Invalid choice. Try again.")
            return
        
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton('🔙 Back to Menu'))
        
        bot.send_message(chat_id, "Enter your name:", reply_markup=markup)
        data['selected_service'] = service
        db.save_session(chat_id, 'ENTER_NAME', data)
    
    elif state == 'CREATE_SERVICE':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        db.add_service(text)
        bot.send_message(chat_id, f"Service '{text}' submitted for admin approval. You'll be notified once approved.")
        
        if ADMIN_CHAT_ID:
            bot.send_message(ADMIN_CHAT_ID, f"🔔 New service request: '{text}'\nUse /admin to manage.")
        
        start_message(message)
    
    elif state == 'ENTER_NAME':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        data['provider_name'] = text
        bot.send_message(chat_id, "Enter your phone number:")
        db.save_session(chat_id, 'ENTER_PHONE', data)
    
    elif state == 'ENTER_PHONE':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        data['provider_phone'] = text
        bot.send_message(chat_id, "Enter your country:")
        db.save_session(chat_id, 'ENTER_COUNTRY', data)
    
    elif state == 'ENTER_COUNTRY':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        data['provider_country'] = text
        bot.send_message(chat_id, "Enter your state:")
        db.save_session(chat_id, 'ENTER_STATE', data)
    
    elif state == 'ENTER_STATE':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        data['provider_state'] = text
        bot.send_message(chat_id, "Enter your city:")
        db.save_session(chat_id, 'ENTER_CITY', data)
    
    elif state == 'ENTER_CITY':
        if text == '🔙 Back to Menu':
            start_message(message)
            return
        
        data['provider_city'] = text
        db.add_provider(data['selected_service']['id'], data['provider_name'], data['provider_phone'],
                       data['provider_country'], data['provider_state'], data['provider_city'])
        
        bot.send_message(chat_id, f"✅ Registration successful!\n\nYou're now listed as a {data['selected_service']['name']} in {data['provider_city']}.")
        start_message(message)

print("🤖 Telegram Bot is running...")
bot.infinity_polling()
