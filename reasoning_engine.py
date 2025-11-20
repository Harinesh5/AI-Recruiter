import os
import google.generativeai as genai
from models import ProjectRequirements
from typing import Dict, List

# Configuration remains the same
try:
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
except Exception as e:
    print(f"Error configuring Gemini API: {e}")

def generate_ai_team_recommendation(project: ProjectRequirements, candidates_by_role: Dict[str, List[dict]]) -> str:
    """
    Uses Gemini AI to analyze a shortlist of candidates for each role and assemble a team.
    """
    prompt_context = "### Project Context\n"
    prompt_context += f"- **Domain:** {project.domain}\n"
    prompt_context += f"- **Duration:** {project.start_date.strftime('%Y-%m-%d')} to {project.end_date.strftime('%Y-%m-%d')}\n"
    prompt_context += f"- **Budget:** ${project.budget:,.2f}\n"

    prompt_candidates = "### Candidate Shortlist by Role\n"
    for role, candidates in candidates_by_role.items():
        prompt_candidates += f"\n**Candidates for {role}:**\n"
        prompt_candidates += "| Name | Score | Cost/hr | Key Skills |\n|---|---|---|---|\n"
        for c in candidates:
            emp = c['employee']
            skills_str = ", ".join(emp.skills[:5])
            prompt_candidates += f"| {emp.name} | {c['score']:.2f} | ${emp.hourly_cost:.2f} | {skills_str} |\n"

    prompt = f"""
    **Role and Goal:** You are an expert CTO building a high-performance team. Your goal is to assemble the best possible team from a shortlist of pre-qualified candidates for specific roles.

    {prompt_context}
    {prompt_candidates}

    **Your Task:**
    1.  **Assemble the Optimal Team:** For each role listed, select the single best candidate from the provided options.
    2.  **Justify Each Selection:** After you list the final team members, create a "Justification" section. For each person you chose, provide a concise, bullet-point reason for your decision, referencing their score, skills, and cost.
    3.  **Provide a Team Summary:** Conclude with an "Overall Team Analysis" that summarizes the team's strengths and the total estimated hourly cost for the entire team.

    **Output Format:** Please provide your response in clear, professional Markdown. Start with the final recommended team, followed by the justifications and the summary.
    """

    try:
        print("\n🤖 Calling Gemini for expert team composition analysis...")
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"❌ An error occurred while calling the Gemini API: {e}"