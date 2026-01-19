# Getting Your Free Google Gemini API Key

Google Gemini offers a **FREE tier** with generous quotas - perfect for RAG applications!

## Step-by-Step Instructions

### 1. Go to Google AI Studio
Visit: **[https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)**

### 2. Sign In
- Use your Google account (Gmail)
- No credit card required! 🎉

### 3. Create API Key
- Click **"Create API Key"**
- Select **"Create API key in new project"** or choose an existing project
- Your key will be generated instantly

### 4. Copy Your API Key
- Copy the API key (starts with `AIza...`)
- Keep it secure!

### 5. Add to Your Project
Open the `.env` file and paste your key:
```
GOOGLE_API_KEY=AIzaSy...your-actual-key-here
```

## Free Tier Limits

**Gemini Pro (Free Tier):**
- ✅ **60 requests per minute**
- ✅ **1,500 requests per day**
- ✅ **1 million tokens per day**
- ✅ **No credit card required**
- ✅ **Perfect for development and testing**

**Gemini Embeddings:**
- ✅ **1,500 requests per day**
- ✅ **100,000 tokens per day**
- ✅ **Completely FREE**

## What Changed in Your Project

I've updated your RAG system to use Google Gemini instead of OpenAI:

✅ Updated [config.py](config.py) - Now uses Google API
✅ Updated [src/embeddings.py](src/embeddings.py) - Uses Gemini embeddings  
✅ Updated [src/qa_chain.py](src/qa_chain.py) - Uses Gemini Pro LLM
✅ Updated [requirements.txt](requirements.txt) - Added Google packages
✅ Updated [.env](.env) - Configured for Gemini

## Next Steps

1. **Get your API key** from the link above
2. **Add it to `.env`** file
3. **Install new dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Process your documents:**
   ```bash
   python ingest.py
   ```
5. **Start using it:**
   ```bash
   streamlit run app.py
   ```

## Advantages of Gemini

- 🆓 **100% FREE** (no credit card needed)
- ⚡ **Fast responses**
- 🧠 **Smart and capable**
- 📚 **Great for RAG applications**
- 🌍 **Multimodal support** (future feature)

Enjoy your free AI-powered RAG system! 🚀
