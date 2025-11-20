CREATE TABLE Employees (
    employee_id INTEGER PRIMARY KEY, 
    name VARCHAR(255) NOT NULL,
    role VARCHAR(100),
    hourly_cost DECIMAL(10, 2) NOT NULL,
    availability_start_date DATE,
    availability_end_date DATE,
    skills TEXT[] 
);


CREATE TABLE Projects (
    project_id INTEGER PRIMARY KEY,
    project_name VARCHAR(255) NOT NULL,
    domain VARCHAR(100),
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    budget DECIMAL(12, 2),
    required_skills JSONB 
);


CREATE TABLE Assignments (
    assignment_id INTEGER PRIMARY KEY,
    employee_id INTEGER REFERENCES Employees(employee_id) ON DELETE CASCADE,
    project_id INTEGER REFERENCES Projects(project_id) ON DELETE CASCADE,
    start_date DATE,
    end_date DATE,
    role_on_project VARCHAR(100)
);