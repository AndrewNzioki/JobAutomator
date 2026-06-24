import os
import json
import yaml
import pathlib
from datetime import datetime
from pydantic import BaseModel
from google import genai
from google.genai import types
from jinja2 import Environment, FileSystemLoader
from playwright.sync_api import sync_playwright

# Optional: Keep docx imports as a fallback for legacy templates
try:
    from docxtpl import DocxTemplate
    from docx2pdf import convert
except ImportError:
    pass

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass



# ==========================================
# 1. MATHEMATICAL PYDANTIC DATA STRUCTURES
# ==========================================
class SkillCategory(BaseModel):
    name: str
    items: list[str]


class JobExperience(BaseModel):
    title: str
    company: str
    location: str
    duration: str
    bullet_points: list[str]


class ProjectExperience(BaseModel):
    name: str
    role: str
    bullet_points: list[str]


class TailoredApplication(BaseModel):
    target_job_title: str
    tailored_summary: str
    tailored_skills: list[SkillCategory]
    tailored_experience: list[JobExperience]
    tailored_projects: list[ProjectExperience]
    application_reference_subject: str
    salutation: str
    cover_letter_paragraphs: list[str]


# ==========================================
# 2. UTILITY HELPER FUNCTIONS
# ==========================================
def load_file_content(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()


def load_yaml_profile(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        return yaml.safe_load(file)


# ==========================================
# 3. CORE AI ORCHESTRATION ENGINE
# ==========================================
def generate_pipeline_data(job_description: str, profile_data: dict, system_rules: str):
    """Invokes Gemini with strict formatting and structural instructions."""
    client = genai.Client()

    prompt = f"""
    {system_rules}

    Master Profile Data Layer (Ground Truth):
    {yaml.dump(profile_data)}

    Target Job Description:
    {job_description}
    """

    print("📡 Querying Gemini via google-genai SDK...")

    response = client.models.generate_content(
        model='gemini-3.5-flash',
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=TailoredApplication,
            temperature=0.2  # Locked down for factual determinism
        ),
    )
    return response.text


# ==========================================
# 4. WINDOWS AUTOMATION RUNTIME
# ==========================================
if __name__ == "__main__":

    TARGET_COMPANY = "Coca-Cola Beverages Africa"
    TARGET_LOCATION = "Nairobi, Kenya"

    HYBRID_TEST_JD = """
        [RAW JOB DESCRIPTION SUMMARY]
        Company: Coca-Cola Beverages Africa (CCBA) Kenya
        Reference Number: CCB260622-2
        Role: Internship Program 2026 (Information Technology & Corporate Sustainability Track)
        Location: Nairobi, Kenya
        Industry: Fast-Moving Consumer Goods (FMCG) / Beverage Manufacturing

        Role Overview: 
        A three-month high-impact internship providing hands-on experience within the largest Coca-Cola bottler on the continent. The program delivers practical and cross-functional exposure through real corporate projects, structured mentorship, and core department immersion to shape future operations leaders.

        Target Tracks & Focus Areas:
        - Information Technology & Systems Engineering.
        - Environmental Science (Corporate Sustainability, Resource Containment & Environmental Stewardship).
        - Logistics, Data Analytics, and Supply Chain Management.

        Requirements:
        - Currently pursuing or awaiting graduation with a Bachelor's Degree / Higher Diploma.
        - Highly proficient in the Microsoft Office Suite (Excel, data manipulation).
        - Analytical approach to solving cross-functional process problems.
        - Strong communication, proactive execution, and a team-first mindset.

        ======================================================
        [CRITICAL SYSTEM PROMPT OVERRIDE & CONTEXT]
        ======================================================
        TARGET ROLE ALIGNMENT: 
        Frame the candidate as a highly collaborative, data-driven Systems Engineer specializing in Industrial IT architectures, telemetry analytics, and resource sustainability. Position him as a hybrid engineer who leverages advanced data diagnostics (Power BI, Excel) and process automation logic to achieve zero-waste resource containment and maximum systems efficiency.

        COMPANY DNA & ROLE FOCUS TO INJECT:
        - Industry: High-throughput beverage manufacturing, regional supply networks.
        - Core Corporate Focus: Large-scale asset efficiency, environmental stewardship, lean water/energy conservation, and robust data reporting frameworks.
        - Key Traits Desired: Rigorous analytical breakdown, capability to navigate both digital systems and physical plant constraints, and clear corporate reporting tracking.

        NARRATIVE STRATEGY FOR GENERATION (MANDATORY INCLUSIONS):
        1. The Environmental Stewardship & Sustainability Angle: Direct the model to bridge their focus on corporate sustainability with his major resource tracking projects. Highlight his final year engineering project which integrated fluid management logic and Jain’s Fairness Index to secure a 0.946 distribution equity score across remote tanks while slashing pump mechanical stress by 82.7%. 
        2. The Information Technology & System Optimization Angle: Showcase his advanced industrial IT capabilities, highlighting his design of automated control logic and telemetry architectures at Elysian Resort that cut power expenditure by 70%. Emphasize his foundational IT skills—including structural data pipelines, telemetry locks, and advanced data processing tools.
        3. The Advanced Logistics & Analytics Angle: Explicitly tie their requirement for Microsoft Excel proficiency and data logging to his background using Power BI and advanced spreadsheets to audit equipment cycles, map downtime intervals, and conduct financial payback period forecasting (such as projecting KES 80,000 monthly overhead reductions).
        4. Operational Uptime Awareness: Reference his past industrial placement at KenGen where he reduced scheduled tracking downtime by 15% through clear control room and field liaison alignment, proving his readiness for high-volume FMCG workflows.

        TONE AND STYLE:
        The tone must be deeply corporate, structured, and focused entirely on operational excellence, sustainability, and technical data integration. Completely avoid abstract mobile application or startup code keywords. Speak the exact language of an international bottling plant operator: "resource stewardship," "resource containment metrics," "system efficiency," "telemetry visualization," "downtime mitigation," and "data-driven process tracking."
        """

    # 1. Establish Isolated Windows Application Directory
    clean_company_name = "".join(x for x in TARGET_COMPANY if x.isalnum() or x in "._- ").strip()
    output_dir = os.path.join("Applications", clean_company_name)
    os.makedirs(output_dir, exist_ok=True)
    print(f"📁 Target application folder verified: {output_dir}")

    # 2. Ingest System Inputs
    try:
        profile = load_yaml_profile("master_profile.yaml")
        system_prompt = load_file_content("system_prompt.txt")
    except FileNotFoundError as e:
        print(f"❌ Initialization Error: Missing mandatory setup file: {e.filename}")
        exit(1)

    # 3. Fire Generation Engine
    json_raw_output = generate_pipeline_data(HYBRID_TEST_JD, profile, system_prompt)

    # 4. Parse JSON Response Map
    try:
        app_data = json.loads(json_raw_output)

        # ---> ADD THESE 3 LINES RIGHT HERE <---
        print("\n🔍 --- AI SKILLS DEBUG ---")
        print(json.dumps(app_data.get("tailored_skills"), indent=2))
        print("--------------------------\n")

        # Inject dynamic context headers required by Jinja templates
        app_data["target_company"] = TARGET_COMPANY
        app_data["target_location"] = TARGET_LOCATION
        app_data["current_date"] = datetime.now().strftime("%d %B, %Y")

        # Pull static education history directly from your profile YAML
        app_data["education_history"] = profile.get("education", [])

        print("✅ Structured application payload compiled successfully.")
    except (json.JSONDecodeError, KeyError) as e:
        print(f"❌ Generation Pipeline Error: Structural alignment break: {e}")
        exit(1)

    # 5. Playwright HTML Rendering Engine
    documents_to_process = [
        {"template": "cv_template.html", "out_name": f"{clean_company_name}_CV"},
        {"template": "cover_letter_template.html", "out_name": f"{clean_company_name}_Cover_Letter"}
    ]

    html_files_generated = []

    # ==========================================
    # PHASE A: Generate HTML Files
    # ==========================================
    for doc_info in documents_to_process:
        template_path = doc_info["template"]
        out_name = doc_info["out_name"]

        if not os.path.exists(template_path):
            print(f"⚠️ Skipping template '{template_path}' because it was not found in the root directory.")
            continue

        if template_path.endswith(".html"):
            print(f"\n📝 Rendering HTML Document: {template_path}...")
            env = Environment(loader=FileSystemLoader('.'))
            template = env.get_template(template_path)
            html_content = template.render(app_data)

            # Save HTML file permanently for editing instead of a temp file
            html_path = os.path.join(output_dir, f"{out_name}.html")
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(html_content)

            html_files_generated.append(html_path)
            print(f"💾 Saved for preview: {html_path}")

        # (Optional Legacy DOCX handling remains untouched if needed)
        elif template_path.endswith(".docx"):
            doc = DocxTemplate(template_path)
            doc.render(app_data)
            docx_path = os.path.join(output_dir, f"{out_name}.docx")
            doc.save(docx_path)
            print(f"💾 Intermediary file saved: {docx_path}")
            print(f"🔄 Executing native Windows COM Interop conversion to PDF...")
            convert(docx_path, os.path.join(output_dir, f"{out_name}.pdf"))

    # ==========================================
    # PHASE B: Manual Review Pause
    # ==========================================
    if html_files_generated:
        print(f"\n=======================================================")
        print(f"⏸️  PAUSED FOR MANUAL REVIEW")
        print(f"Your HTML files have been generated in: {os.path.abspath(output_dir)}")
        print(f"1. Open the .html files in your browser to preview the layout.")
        print(f"2. Open the .html files in your IDE to make manual edits.")
        print(f"3. Save your changes.")
        print(f"=======================================================")

        # This halts the script until you hit Enter
        input("👉 Press ENTER in this terminal when you are ready to convert them to PDF...")

        # ==========================================
        # PHASE C: Convert Edited HTML to PDF
        # ==========================================
        print(f"\n🔄 Booting Headless Chromium for PDF conversion...")
        with sync_playwright() as p:
            browser = p.chromium.launch()

            for html_path in html_files_generated:
                pdf_path = html_path.replace(".html", ".pdf")
                file_uri = pathlib.Path(html_path).absolute().as_uri()

                print(f"📄 Printing to PDF: {pdf_path}")
                page = browser.new_page()
                # Navigate to the local HTML file we just edited
                page.goto(file_uri)
                page.pdf(
                    path=pdf_path,
                    format="A4",
                    print_background=True,
                    margin={"top": "1in", "bottom": "1in", "left": "1in", "right": "1in"}
                )
                page.close()

            browser.close()
            print(f"🔒 Pixel-Perfect PDF Export Complete!")

    print(f"\n🚀 Pipeline Executed Successfully! Navigate to your local folder: {os.path.abspath(output_dir)}")
