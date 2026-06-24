import os
from google import genai

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("[ERROR] GEMINI_API_KEY environment variable is not set.")
        print("Please check that your .env file exists and contains the key, or that the environment variable is exported.")
        return

    print("[INFO] Testing Gemini API connection...")
    try:
        client = genai.Client()
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents='Hello! Please reply with "API connection successful!".'
        )
        print(f"[SUCCESS] Response from Gemini: {response.text.strip()}")
    except Exception as e:
        print(f"[ERROR] Gemini API connection failed: {e}")

if __name__ == "__main__":
    main()
