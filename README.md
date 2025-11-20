# 🤖 AI Recruiter

An intelligent Python application that automates the formation of high-performance project teams. It combines **deterministic scoring** (based on skills, cost, availability) with **Generative AI (Google Gemini)** to act as an expert CTO, selecting the best candidates for specific roles and justifying the choices.

## 🚀 Features

* **Role-Based Logic:** Staffs teams based on specific roles (e.g., "Senior Backend Dev", "Project Manager") rather than generic keyword matching.
* **Hybrid Intelligence:**
    * *The Science:* A Python scoring engine ranks candidates based on hard constraints (mandatory skills, budget, availability dates).
    * *The Art:* Google Gemini 1.5 Flash analyzes shortlisted candidates to reason about trade-offs and team synergy.
* **PostgreSQL Database:** Uses a robust relational schema with JSONB fields for flexible skill requirements.
* **Pydantic Models:** Ensures strong data validation and clean code architecture.

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Database:** PostgreSQL
* **AI Model:** Google Gemini 1.5 Flash (via `google-generativeai`)
* **Key Libraries:** `psycopg`, `pydantic`, `python-dotenv`

## ⚙️ Setup & Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/AI-Team-Builder.git](https://github.com/YOUR_USERNAME/AI-Team-Builder.git)
    cd AI-Team-Builder
    ```

2.  **Set up the Database**
    * Make sure you have PostgreSQL installed.
    * Create a database named `team_builder_db`.
    * Run the scripts in the `sql/` folder to create tables and load dummy data.

3.  **Configure Environment Variables**
    * Create a `.env` file in the root directory.
    * Add your credentials:
        ```ini
        DB_HOST=localhost
        DB_NAME=team_builder_db
        DB_USER=postgres
        DB_PASS=your_password
        GEMINI_API_KEY=your_google_api_key
        ```

4.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Run the Application**
    ```bash
    python main.py
    ```

## 📊 How It Works

1.  **Input:** The user defines a project with specific required roles, skills, dates, and budget.
2.  **Filtering:** The system queries the SQL database to find available employees.
3.  **Scoring:** The `scoring_engine` calculates a weighted score (0-100) for every eligible employee.
4.  **Shortlisting:** The top 3 candidates for each role are selected.
5.  **AI Reasoning:** The shortlist is sent to Gemini, which selects the final team and provides a text-based justification for every member selected.

## 🔮 Future Improvements

* Add a frontend UI using Streamlit.
* Implement vector embeddings for semantic skill matching (e.g., matching "machine learning" to "data science").
