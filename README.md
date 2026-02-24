# 🤖 WhatsApp Service Provider Bot

A complete WhatsApp chatbot that connects customers with local service providers (electricians, plumbers, carpenters, etc.).

## ✨ Features

- 📱 **Customer Side**: Find service providers by location (Country → State → City)
- 👷 **Provider Side**: Register as a service provider
- 🛠️ **Admin Dashboard**: Approve services, manage providers
- 💬 **Interactive Chat**: Simple number-based menu system
- 🗄️ **Database**: SQLite for easy setup

## 🚀 Quick Start

### Option 1: Automated Setup (Windows)
```bash
setup.bat
```

### Option 2: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Initialize database
python database.py

# Add sample data (optional)
python add_sample_data.py

# Start the bot
python app.py

# Start admin dashboard (in new terminal)
python admin.py
```

## 📖 Full Setup Guide

Read **SETUP_GUIDE.md** for complete step-by-step instructions including:
- Twilio account setup
- WhatsApp sandbox configuration
- Ngrok setup for webhooks
- Testing instructions
- Troubleshooting tips

## 🎯 How It Works

### Customer Flow
1. Customer sends "hi" to bot
2. Selects "Book a Service"
3. Chooses service type (Electrician, Plumber, etc.)
4. Selects Country → State → City
5. Receives list of providers with phone numbers

### Provider Flow
1. Provider sends "hi" to bot
2. Selects "Provide a Service"
3. Chooses service type or creates new one
4. Enters details (name, phone, location)
5. Gets registered in the system

### Admin Flow
1. Opens admin dashboard (http://localhost:5001)
2. Approves/rejects new service requests
3. Manages existing services and providers
4. Views all registered providers

## 📁 Project Structure

```
qoxbot/
├── app.py                 # Main WhatsApp bot
├── admin.py              # Admin dashboard
├── database.py           # Database initialization
├── db_helpers.py         # Database operations
├── add_sample_data.py    # Sample data script
├── requirements.txt      # Python dependencies
├── .env                  # Configuration (you need to update this)
├── setup.bat            # Automated setup script
├── SETUP_GUIDE.md       # Detailed setup instructions
└── templates/
    └── dashboard.html   # Admin UI template
```

## 🔧 Configuration

Update `.env` file with your credentials:
```
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
ADMIN_PHONE_NUMBER=whatsapp:+your_number
FLASK_SECRET_KEY=any_random_string
```

## 🧪 Testing

1. **Start the bot**: `python app.py`
2. **Start ngrok**: `ngrok http 5000`
3. **Configure Twilio webhook** with ngrok URL
4. **Send "hi"** to Twilio WhatsApp number
5. **Test both flows**: Customer and Provider

## 📊 Default Services

- Electrician
- Plumber
- Carpenter
- Painter
- Mechanic
- Cleaner

Add more via admin dashboard or database.py

## 🌐 Deployment

For production (24/7 operation):
- Deploy to Heroku, AWS, or DigitalOcean
- Use production Twilio number
- Replace SQLite with PostgreSQL
- Use permanent domain instead of ngrok

## 💡 Tips

- Keep both app.py and ngrok running
- Use admin dashboard to manage everything
- Add sample data for testing
- Check Twilio logs for debugging

## 🆘 Support

- **Twilio Docs**: https://www.twilio.com/docs/whatsapp
- **Flask Docs**: https://flask.palletsprojects.com/
- **Ngrok Docs**: https://ngrok.com/docs

## 📝 License

Free to use and modify for your projects!

---

**Built with ❤️ using Flask, Twilio, and SQLite**
