from dotenv import load_dotenv
load_dotenv()
from datetime import date
from typing import List, Dict
import os
# Make sure to import our new models and the updated reasoning engine function
from models import Employee, ProjectRequirements, SkillRequirement, RequiredRole
from scoring_engine import calculate_total_score
from reasoning_engine import generate_ai_team_recommendation # <-- Updated function name
from db_connector import CONN_STRING

import psycopg



def fetch_all_employees() -> List[Employee]:
    # This function remains the same
    employees = []
    try:
        with psycopg.connect(CONN_STRING) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT employee_id, name, role, hourly_cost, availability_start_date, availability_end_date, skills FROM Employees;")
                records = cur.fetchall()
                for rec in records:
                    employees.append(Employee(
                        employee_id=rec[0], name=rec[1], role=rec[2],
                        hourly_cost=float(rec[3]), availability_start_date=rec[4],
                        availability_end_date=rec[5], skills=rec[6]
                    ))
        print(f"✅ Successfully fetched {len(employees)} employees from the database.")
        return employees
    except Exception as e:
        print(f"❌ Database connection error: {e}")
        return []

def find_candidates_for_roles(project_reqs: ProjectRequirements, all_employees: List[Employee]) -> Dict[str, List[dict]]:
    """
    Finds the top candidates for each specific role required by the project.
    """
    candidates_by_role = {}
    for role in project_reqs.required_roles:
        print(f"🔎 Searching for candidates for role: {role.role_title}...")
        
        # Create a temporary project requirement object for scoring this specific role
        role_project_reqs = ProjectRequirements(
            domain=project_reqs.domain,
            start_date=project_reqs.start_date,
            end_date=project_reqs.end_date,
            required_skills=role.required_skills,
            required_roles=[] # Not needed for scoring
        )

        potential_candidates = []
        for emp in all_employees:
            # Simple role matching (can be made more sophisticated later)
            if role.role_title.lower() in emp.role.lower():
                score = calculate_total_score(emp, role_project_reqs)
                if score > 0:
                    potential_candidates.append({"employee": emp, "score": score})
        
        # Sort candidates for this role and take the top 3
        sorted_candidates = sorted(potential_candidates, key=lambda x: x['score'], reverse=True)
        candidates_by_role[role.role_title] = sorted_candidates[:3]

    return candidates_by_role

if __name__ == "__main__":
    # --- A more realistic project definition, based on roles ---
    project_phoenix = ProjectRequirements(
        domain="Fintech",
        start_date=date(2025, 11, 1),
        end_date=date(2026, 4, 30),
        budget=350000.00,
        required_roles=[
            RequiredRole(
                role_title="Senior Backend Developer",
                required_skills=[
                    SkillRequirement(skill="Python", is_mandatory=True),
                    SkillRequirement(skill="FastAPI", is_mandatory=True),
                    SkillRequirement(skill="PostgreSQL", is_mandatory=True)
                ]),
            RequiredRole(
                role_title="Senior Frontend Developer",
                required_skills=[
                    SkillRequirement(skill="React", is_mandatory=True),
                    SkillRequirement(skill="TypeScript", is_mandatory=False)
                ]),
            RequiredRole(
                role_title="Project Manager",
                required_skills=[
                    SkillRequirement(skill="Agile", is_mandatory=True),
                    SkillRequirement(skill="Jira", is_mandatory=True)
                ])
        ]
    )

    all_employees = fetch_all_employees()
    if all_employees:
        # 1. Get a shortlist of candidates for each role
        shortlist = find_candidates_for_roles(project_phoenix, all_employees)

        # 2. Display the shortlisted candidates (The "Science")
        for role, candidates in shortlist.items():
            print(f"\n--- Top Candidates for {role} ---")
            if candidates:
                for cand in candidates:
                    print(f"  - {cand['employee'].name} (Score: {cand['score']:.2f})")
            else:
                print(f"  - No suitable candidates found for this role.")

        # 3. Send the shortlist to Gemini to build the final team (The "Art")
        if any(shortlist.values()): # Check if we found anyone at all
            ai_recommendation = generate_ai_team_recommendation(project_phoenix, shortlist)
            print("\n" + "="*50)
            print("🤖 Gemini AI Final Team Recommendation")
            print("="*50)
            print(ai_recommendation)