# How to Get OpenAI API Key - Step by Step

## Step 1: Create an OpenAI Account
1. Go to https://platform.openai.com/
2. Click "Sign Up" 
3. You can sign up with:
   - Google account
   - Microsoft account
   - Email address

## Step 2: Verify Your Email
- Check your email inbox
- Click the verification link sent by OpenAI

## Step 3: Get Your API Key
1. After login, go to: https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Give it a name (e.g., "TravelAI")
4. Copy the key (it starts with `sk-...`)
5. **Important**: Copy it immediately - you won't see it again!

## Step 4: Add API Key to TravelAI
1. Open `app.py` in your project
2. Find this line:
   
```
python
   OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "your-api-key-here")
   
```
3. Replace `"your-api-key-here"` with your actual key:
   
```
python
   OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxx")
   
```

## Step 5: Restart the Server
1. Stop the running server (Ctrl+C)
2. Run: `python app.py`
3. Test the AI chat at http://localhost:8000/chat

---

## 💰 Cost Information
- OpenAI API is **pay-per-use**
- GPT-3.5 is very affordable (~$0.002 per 1K tokens)
- You get $5 free credits when you sign up
- Check your usage at: https://platform.openai.com/usage

---

## 🔧 Alternative: Set as Environment Variable (Recommended)
Instead of editing app.py, you can set an environment variable:

**Windows:**
```
cmd
set OPENAI_API_KEY=sk-your-key-here
python app.py
```

**Or create a .env file:**
```
OPENAI_API_KEY=sk-your-key-here
```

---

## ✅ Testing Your Setup
After adding the API key:
1. Go to http://localhost:8000/chat
2. Type: "Suggest romantic places in Rajasthan"
3. You should get AI-powered responses!

---

## Troubleshooting
- **Invalid API key error**: Check that you copied the key correctly
- **Rate limit**: Wait a few minutes, then try again
- **No response**: Check the terminal for error messages
