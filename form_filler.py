import sys

import pyperclip
import yaml
from google import genai

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass



def load_profile(filepath):
    """Loads your ground truth data from YAML."""
    with open(filepath, 'r') as file:
        return yaml.safe_load(file)


def answer_form_question(question: str, profile_data: dict):
    """Sends a single form question to Gemini and returns a tailored answer."""
    client = genai.Client()

    # We use gemini-2.5-flash or gemini-2.5-pro for quick, precise generation
    prompt = f"""
    You are a professional technical recruiter assisting an engineer with an application form.
    Answer the following question directly, concisely, and compellingly, using ONLY the facts and experiences provided in the Master Profile.

    Strict Rules:
    1. Do not invent any projects or metrics. Rely strictly on the Master Profile.
    2. Maintain a professional, confident, and authentic tone. 
    3. Do not include conversational filler like "Here is your answer:" or quotes. Output ONLY the response text.
    4. Keep it under 200 words unless the question explicitly asks for a long essay.

    Master Profile:
    {yaml.dump(profile_data)}

    Form Question:
    {question}
    """

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return response.text.strip()
    except Exception as e:
        return f"Error contacting API: {e}"


def main():
    profile_path = "master_profile.yaml"
    print("=== CLIPBOARD FORM FILLER ACTIVE ===")
    print(f"Loaded engineering profile: {profile_path}")
    print("--------------------------------------------------")
    print("Instructions:")
    print("1. Highlight and Copy (Ctrl+C) any question from an application form.")
    print("2. Press ENTER in this terminal.")
    print("3. The script will generate an answer and copy it to your clipboard.")
    print("4. Paste (Ctrl+V) directly into the form.")
    print("--------------------------------------------------")
    print("Press Ctrl+C inside this terminal to exit.\n")

    my_profile = load_profile(profile_path)

    while True:
        try:
            # Wait for user to tap Enter in the terminal window
            input("👉 Press [ENTER] to process the question currently on your clipboard...")

            # Read what the user copied from the browser
            copied_text = pyperclip.paste().strip()

            if not copied_text:
                print("❌ Your clipboard is empty! Copy a question first.\n")
                continue

            print(f'\nReading question: "{copied_text[:60]}..."')
            print("Generating tailored response...")

            # Get the answer from the model
            answer = answer_form_question(copied_text, my_profile)

            # Inject the answer back into the Windows clipboard
            pyperclip.copy(answer)

            print("✅ Success! Response copied to clipboard.")
            print("--- Preview ---")
            print(f"{answer}\n")
            print("--------------------------------------------------\n")

        except KeyboardInterrupt:
            print("\nExiting Clipboard Utility. Good luck with the applications!")
            sys.exit(0)


if __name__ == "__main__":
    main()