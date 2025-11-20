from models import Employee, ProjectRequirements
from datetime import date, timedelta

def calculate_total_score(employee: Employee, project: ProjectRequirements) -> float:
    """Calculates a final weighted score for an employee."""
    # Weights can be tuned to prioritize what's most important
    weights = {
        'availability': 0.4,
        'skills': 0.4,
        'cost': 0.2
        # We will add an 'experience' score later!
    }

    scores = {
        'availability': score_availability(employee, project),
        'skills': score_skills(employee, project),
        'cost': score_cost(employee, project)
    }

    # If any mandatory requirement fails (returns 0), the employee is disqualified.
    if scores['availability'] == 0 or scores['skills'] == 0:
        return 0.0

    # Calculate the final weighted score
    total_score = sum(weights[key] * scores[key] for key in scores)
    return round(total_score * 100, 2) # Return a score out of 100

def score_availability(employee: Employee, project: ProjectRequirements) -> float:
    """Scores 1.0 if available for the full duration, 0.0 otherwise."""
    # Check if the employee's availability window fully contains the project's window
    if (employee.availability_start_date <= project.start_date and
        employee.availability_end_date >= project.end_date):
        return 1.0
    return 0.0

def score_skills(employee: Employee, project: ProjectRequirements) -> float:
    """Scores based on matching skills, with penalties for missing mandatory skills."""
    score = 0
    max_score = len(project.required_roles)
    
    for req in project.required_roles:
        if req.skill in employee.skills:
            score += 1
        elif req.is_mandatory:
            # If a mandatory skill is missing, this candidate is not viable
            return 0.0
            
    return score / max_score if max_score > 0 else 1.0

def score_cost(employee: Employee, project: ProjectRequirements) -> float:
    """Scores based on cost. Returns a score from 0.0 to 1.0."""
    # This is a simple example. A more complex version could compare against the budget.
    # For now, let's assume a "reasonable" max cost for scoring purposes.
    # A lower cost should result in a higher score.
    max_reasonable_cost = 150.0  # An example hourly rate cap
    
    if employee.hourly_cost > max_reasonable_cost:
        return 0.0
    
    # Inversely relate cost to score
    return 1.0 - (employee.hourly_cost / max_reasonable_cost)