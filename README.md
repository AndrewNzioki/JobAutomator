# AI Job Application Assistant 🚀

An automated toolkit for generating highly tailored CVs, cover letters, and application form responses using AI, structured profile data, HTML templates, and PDF automation.

---

# Features

## Tailored CV & Cover Letter Generation

* Uses AI-powered content generation to create application-specific CVs and cover letters.
* Converts structured YAML profile data into professional documents using Jinja2 templates.
* Ensures consistency across applications while maintaining customization for each role.

## Automated PDF Export

* Renders HTML documents into high-quality A4 PDFs using Playwright and headless Chromium.
* Preserves formatting and styling exactly as designed.
* Produces recruiter-ready documents suitable for ATS systems and human reviewers.

## Clipboard Form Filler

* Streamlines application forms on platforms such as Workday, Greenhouse, and Lever.
* Reads application questions directly from your clipboard.
* Uses your profile information to generate tailored responses.
* Automatically copies generated answers back to your clipboard for quick pasting.

---

# Project Structure

```text
project/
│
├── master_profile.yaml                  # Your personal profile data (git-ignored)
├── master_profile.example.yaml          # Example profile template
├── cv_template.html                     # Your personal CV HTML template (git-ignored)
├── cv_template.example.html             # Example CV HTML template
├── cover_letter_template.html           # Your personal cover letter template (git-ignored)
├── cover_letter_template.example.html   # Example cover letter template
├── .env                                 # Environment variables (git-ignored)
├── .env.example                         # Environment variable template
├── system_prompt.txt                    # System prompt guidance for document personalization
│
├── agent.py                             # Main application agent pipeline
├── form_filler.py                       # Clipboard-based application assistant
├── test_auth.py                         # Verify Gemini API connection
│
├── Applications/                        # Generated application output (git-ignored)
└── requirements.txt                     # Python dependencies
```

---

# Setup Instructions

## 1. Install Dependencies

Ensure Python is installed on your machine.

Install project dependencies:

```bash
pip install -r requirements.txt
```

Install Chromium for Playwright:

```bash
python -m playwright install chromium
```

---

## 2. Configure Environment Variables

Create a copy of the example environment file:

```bash
cp .env.example .env
```

Add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_key_here
```

Verify that authentication works:

```bash
python test_auth.py
```

---

## 3. Create Your Profile

Create your personal profile file:

```bash
cp master_profile.example.yaml master_profile.yaml
```

Populate the file with your:

* Personal details
* Education history
* Work experience
* Leadership experience
* Technical skills
* Projects
* Certifications
* Awards and achievements

> **Note:** `master_profile.yaml` is included in `.gitignore` and should never be committed to source control.

---

## 4. Create Your Templates

Create your personal CV and cover letter templates from the examples provided:

```bash
cp cv_template.example.html cv_template.html
cp cover_letter_template.example.html cover_letter_template.html
```

Open `cv_template.html` and `cover_letter_template.html` and customize them:
* **Personal Info**: Replace header placeholders (like `[Your Name]`, `[Your Phone Number]`, etc.) with your actual details.
* **Layout & Style**: Feel free to adjust the HTML layout or the custom CSS rules inside the `<style>` tag to match your preferred typography and spacing.
* **Jinja Placeholders**: Do not remove the dynamic template variables (e.g., `{{ tailored_summary }}` or `{% for job in tailored_experience %}`) as the agent uses these placeholders to inject the customized, AI-tailored contents.

> **Note:** `cv_template.html` and `cover_letter_template.html` are added to `.gitignore` and will never be committed, keeping your personal layout and private contact information secure.

---

# Usage

## Generating CVs and Cover Letters

Update the application data in `agent.py` with details about the target role (or run it to start the automatic pipeline).

Run:

```bash
python agent.py
```

Generated files (HTML previews and PDFs) will be saved in:

```text
Applications/
```

Typical outputs include:

```text
Applications/<Company_Name>/
├── <Company_Name>_CV.html
├── <Company_Name>_CV.pdf
├── <Company_Name>_Cover_Letter.html
└── <Company_Name>_Cover_Letter.pdf
```

---

## Using the Clipboard Form Filler

Many application systems require written responses to questions such as:

> Why do you want to work for our company?

> Describe a challenging project you worked on.

Start the form filler:

```bash
python form_filler.py
```

### Workflow

1. Highlight a question in your browser.
2. Copy it using:

```text
Ctrl + C
```

3. Return to the terminal.
4. Press:

```text
ENTER
```

5. The assistant will:

   * Read the clipboard contents.
   * Analyze the question.
   * Generate a tailored response using your profile data.
   * Copy the answer back to your clipboard.

6. Paste the response into the application form:

```text
Ctrl + V
```

---

# Security & Privacy

* Personal data is stored locally in `master_profile.yaml`.
* API keys are stored in `.env`.
* Sensitive files are excluded from version control via `.gitignore`.
* No personal information is committed to Git repositories unless explicitly configured.

---

# Recommended Workflow

1. Maintain a comprehensive `master_profile.yaml`.
2. Update application-specific job details.
3. Generate tailored CV and cover letter PDFs.
4. Use the clipboard assistant to answer application questions.
5. Review all generated content before submission.
6. Submit polished, role-specific applications with minimal manual effort.

---

# Technology Stack

| Component              | Technology    |
| ---------------------- | ------------- |
| AI Content Generation  | Gemini API    |
| Templating Engine      | Jinja2        |
| PDF Rendering          | Playwright    |
| Browser Engine         | Chromium      |
| Configuration          | YAML          |
| Environment Management | python-dotenv |
| Automation Language    | Python        |

---

# Future Improvements

* Automated job description parsing
* ATS keyword optimization scoring
* Multi-template selection
* LinkedIn profile import
* Cover letter personalization strategies
* Bulk application workflows
* Recruiter feedback analysis
* Application tracking dashboard
* Interview preparation assistant

---

# License

This project is intended for personal job application automation and document generation. Ensure compliance with the terms of service of any job platform where it is used.
