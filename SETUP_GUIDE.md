# WhatsApp Service Bot - Complete Setup Guide

## 📋 What You'll Build
A WhatsApp chatbot that:
- Helps customers find service providers (electricians, plumbers, etc.) by location
- Allows service providers to register themselves
- Has an admin dashboard to manage services and providers

---

## 🚀 STEP-BY-STEP SETUP

### STEP 1: Install Python Dependencies
Open Command Prompt in your project folder and run:
```
pip install -r requirements.txt
```

### STEP 2: Initialize Database
Run this command to create the database:
```
python database.py
```
You should see: "Database initialized successfully!"

### STEP 3: Setup Twilio Account (WhatsApp Integration)

1. **Create Twilio Account**
   - Go to: https://www.twilio.com/try-twilio
   - Sign up for a FREE account
   - Verify your email and phone number

2. **Get WhatsApp Sandbox**
   - In Twilio Console, go to: Messaging > Try it out > Send a WhatsApp message
   - You'll see a WhatsApp number (like: +1 415 523 8886)
   - Follow instructions to connect your WhatsApp to the sandbox
   - Send the code they provide (like "join <code>") to their WhatsApp number

3. **Get Your Credentials**
   - In Twilio Console, find your:
     - Account SID (starts with AC...)
     - Auth Token (click to reveal)

4. **Update .env File**
   Open `.env` file and replace:
   ```
   TWILIO_ACCOUNT_SID=your_actual_account_sid
   TWILIO_AUTH_TOKEN=your_actual_auth_token
   TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
   ADMIN_PHONE_NUMBER=whatsapp:+919876543210  (your WhatsApp number with country code)
   FLASK_SECRET_KEY=any_random_string_here
   ```

### STEP 4: Setup Ngrok (Make Your Bot Accessible)

1. **Download Ngrok**
   - Go to: https://ngrok.com/download
   - Download and extract ngrok.exe

2. **Create Ngrok Account**
   - Sign up at: https://dashboard.ngrok.com/signup
   - Copy your authtoken from: https://dashboard.ngrok.com/get-started/your-authtoken

3. **Setup Ngrok**
   Open Command Prompt where ngrok.exe is located:
   ```
   ngrok authtoken YOUR_AUTH_TOKEN
   ```

### STEP 5: Start Your Bot

1. **Start Flask App**
   Open Command Prompt in project folder:
   ```
   python app.py
   ```
   You should see: "Running on http://127.0.0.1:5000"

2. **Start Ngrok** (in a NEW Command Prompt window)
   ```
   ngrok http 5000
   ```
   You'll see a URL like: https://abc123.ngrok.io
   COPY THIS URL!

3. **Configure Twilio Webhook**
   - Go to Twilio Console > Messaging > Settings > WhatsApp sandbox settings
   - In "WHEN A MESSAGE COMES IN" field, paste:
     ```
     https://your-ngrok-url.ngrok.io/webhook
     ```
     (Replace with your actual ngrok URL)
   - Click Save

### STEP 6: Start Admin Dashboard (Optional)

Open a NEW Command Prompt:
```
python admin.py
```
Open browser and go to: http://localhost:5001

---

## 🧪 TESTING YOUR BOT

### Test as Customer (Book Service):
1. Open WhatsApp
2. Send "hi" to the Twilio WhatsApp number
3. Reply "1" (Book a Service)
4. Follow the prompts

### Test as Service Provider:
1. Send "hi" to the bot
2. Reply "2" (Provide a Service)
3. Follow the prompts to register

### Test Admin Dashboard:
1. Open http://localhost:5001 in browser
2. Approve/reject services
3. View all providers
4. Add new services

---

## 📱 HOW THE BOT WORKS

### Customer Flow:
```
Customer: hi
Bot: 1️⃣ Book a Service  2️⃣ Provide a Service

Customer: 1
Bot: Choose a service:
     1️⃣ Electrician
     2️⃣ Plumber
     3️⃣ Carpenter
     ...

Customer: 1
Bot: Select Country:
     1️⃣ USA
     2️⃣ India
     ...

Customer: 2
Bot: Select State:
     1️⃣ Maharashtra
     2️⃣ Karnataka
     ...

Customer: 1
Bot: Select City:
     1️⃣ Mumbai
     2️⃣ Pune
     ...

Customer: 1
Bot: 📋 Electrician in Mumbai:
     👤 John Doe
     📞 +919876543210
     
     👤 Jane Smith
     📞 +919876543211
```

### Provider Registration Flow:
```
Customer: hi
Bot: 1️⃣ Book a Service  2️⃣ Provide a Service

Customer: 2
Bot: Choose a service to register:
     1️⃣ Electrician
     2️⃣ Plumber
     ...
     7️⃣ Create New Service

Customer: 1
Bot: Enter your name:

Customer: John Doe
Bot: Enter your phone number:

Customer: +919876543210
Bot: Enter your country:

Customer: India
Bot: Enter your state:

Customer: Maharashtra
Bot: Enter your city:

Customer: Mumbai
Bot: ✅ Registration successful!
```

---

## 🛠️ TROUBLESHOOTING

### Bot not responding?
- Check if app.py is running
- Check if ngrok is running
- Verify webhook URL in Twilio is correct
- Check Twilio credentials in .env file

### Database errors?
- Run: `python database.py` again
- Delete chatbot.db and recreate

### Ngrok URL expired?
- Free ngrok URLs expire when you close it
- Restart ngrok and update Twilio webhook URL

---

## 🎯 NEXT STEPS

1. Add more default services in database.py
2. Add sample providers for testing
3. Customize messages in app.py
4. Add more fields for providers (email, address, etc.)
5. Deploy to a cloud server for 24/7 operation

---

## 📂 PROJECT STRUCTURE

```
qoxbot/
├── app.py              # Main WhatsApp bot
├── admin.py            # Admin dashboard
├── database.py         # Database setup
├── db_helpers.py       # Database functions
├── requirements.txt    # Dependencies
├── .env               # Configuration
├── chatbot.db         # SQLite database (created after setup)
└── templates/
    └── dashboard.html # Admin UI
```

---

## 🚀 PRODUCTION DEPLOYMENT (Later)

For 24/7 operation, deploy to:
- Heroku (Free tier available)
- AWS EC2
- DigitalOcean
- PythonAnywhere

You'll need to:
1. Use production Twilio number (not sandbox)
2. Replace ngrok with permanent domain
3. Use PostgreSQL instead of SQLite

---

## 💡 TIPS

- Test with multiple WhatsApp numbers
- Add sample data for testing
- Keep ngrok and app.py running together
- Check Twilio logs for debugging
- Admin dashboard helps manage everything

---

## ✅ YOU'RE DONE!

Your WhatsApp Service Bot is ready! Start testing and customize as needed.

For questions, check:
- Twilio Docs: https://www.twilio.com/docs/whatsapp
- Flask Docs: https://flask.palletsprojects.com/
```
