@echo off
echo ========================================
echo WhatsApp Service Bot - Quick Setup
echo ========================================
echo.

echo Step 1: Installing dependencies...
pip install -r requirements.txt
echo.

echo Step 2: Initializing database...
python database.py
echo.

echo Step 3: Adding sample data...
python add_sample_data.py
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next Steps:
echo 1. Update .env file with your Twilio credentials
echo 2. Run: python app.py
echo 3. In another terminal, run: ngrok http 5000
echo 4. Configure Twilio webhook with ngrok URL
echo.
echo For detailed instructions, read SETUP_GUIDE.md
echo.
pause
