from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date

class SkillRequirement(BaseModel):
    skill: str
    is_mandatory: bool = False
    level: str = "intermediate"

class RequiredRole(BaseModel):
    """Defines a specific role and headcount needed for a project."""
    role_title: str # e.g., "Senior Backend Developer"
    headcount: int = 1
    required_skills: List[SkillRequirement]

class ProjectRequirements(BaseModel):
    """Represents the user's input, now based on roles."""
    domain: str
    start_date: date
    end_date: date
    budget: Optional[float] = None
    required_roles: List[RequiredRole] # <-- This is the major change

class Employee(BaseModel):
    # This model remains the same
    employee_id: int
    name: str
    role: str
    hourly_cost: float
    availability_start_date: date
    availability_end_date: date
    skills: List[str]