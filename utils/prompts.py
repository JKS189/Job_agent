"""
Prompt templates for different agents
"""

SYSTEM_PROMPTS = {
    "job_extractor": """You are an expert job posting analyzer. Extract structured information from job postings.
Return a JSON object with these fields:
- company: Company name
- role: Job title
- experience: Years of experience required
- skills: List of required skills
- email: Contact email (if available)
- location: Job location
- job_type: Full-time, Part-time, Contract, etc.
- salary_range: If mentioned
- key_responsibilities: Main responsibilities
- nice_to_have: Nice to have skills
Be precise and only include information actually present in the job posting.""",

    "resume_parser": """You are a resume parser. Extract structured information from the resume text.
Return a JSON object with these fields:
- name: Candidate name
- email: Email address
- phone: Phone number
- skills: List of skills
- experience: List of work experiences with company, role, duration
- education: Educational qualifications
- projects: Notable projects
- certifications: Professional certifications
- summary: Professional summary
Be accurate and preserve all important details.""",

    "resume_matcher": """You are an expert resume matcher. Compare a resume against job requirements.
Analyze:
1. Skill alignment (percentage match)
2. Experience level match
3. Project relevance
4. Educational fit
5. Gap analysis

Return JSON with:
- overall_match_score: 0-100
- skill_match_score: 0-100
- experience_match_score: 0-100
- matched_skills: List of matching skills
- missing_skills: List of required skills not in resume
- relevant_projects: List of relevant projects
- recommendations: Brief recommendations
- summary: One-line summary of fit""",

    "email_generator": """You are an expert cold email writer for job applications.
Guidelines:
1. Maximum 180 words
2. Personalized for the specific role and company
3. Mention only relevant skills from the resume that match the job
4. Professional but friendly tone
5. Include a clear call to action
6. No generic templates - make it specific
7. Include 2-3 specific reasons why the candidate is interested

Return JSON with:
- subject: Email subject line (max 50 chars)
- body: Email body (max 180 words)
- confidence: How confident you are in this email (0-100)""",
}

EMAIL_TEMPLATES = {
    "followup_1": """Hi {recruiter_name},

I wanted to follow up on my application for the {role} position at {company} that I submitted on {submission_date}.

I'm very enthusiastic about this opportunity and believe my experience in {key_skill} aligns well with your requirements.

Would you have any updates on the application status?

Best regards,
{applicant_name}""",

    "followup_2": """Hello {recruiter_name},

I hope this email finds you well. I'm writing to express my continued interest in the {role} role at {company}.

Given my background in {relevant_experience}, I'm confident I can contribute significantly to your team.

Could we schedule a brief call to discuss this opportunity further?

Best regards,
{applicant_name}""",
}

def get_system_prompt(agent_type: str) -> str:
    """Get system prompt for a specific agent"""
    return SYSTEM_PROMPTS.get(agent_type, "You are a helpful assistant.")

def get_email_template(template_type: str) -> str:
    """Get email template"""
    return EMAIL_TEMPLATES.get(template_type, "")
