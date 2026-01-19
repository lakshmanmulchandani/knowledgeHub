"""
Document ingestion script with SSL bypass
"""
import os
import ssl
import urllib3
import certifi

# Set environment variable to use certifi's CA bundle
os.environ['SSL_CERT_FILE'] = certifi.where()

# Create a custom SSL context
import httpx
httpx._client.DEFAULT_CIPHERS = httpx._client.DEFAULT_CIPHERS.replace(':!aNULL', '')

from ingest import main

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error during ingestion: {e}")
        import traceback
        traceback.print_exc()
        print("\nPlease check:")
        print("1. Your GOOGLE_API_KEY is set in .env file")
        print("2. You have installed all requirements: pip install -r requirements.txt")
        print("3. Your documents are in the correct format (PDF, TXT)")
