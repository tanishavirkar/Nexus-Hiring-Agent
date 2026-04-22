import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import FileReadTool


load_dotenv()


gemini_llm = LLM(
    model="gemini/gemini-2.5-flash",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.1 
)


resume_path = 'resumes/sample_resume.pdf'
file_tool = FileReadTool(file_path=resume_path)


screener = Agent(
    role='Technical Recruitment Specialist',
    goal=f'Use your tools to read {resume_path} and summarize the candidate.',
    backstory=(
        "You are an elite headhunter. You have been provided with a specific tool "
        "called 'Read a file's content'. You MUST use this tool to actually see "
        "what is inside the resume. Do not guess or say you cannot read it."
    ),
    llm=gemini_llm,
    tools=[file_tool],
    verbose=True,
    allow_delegation=False
)


screening_task = Task(
    description=(
        f"CRITICAL: Use the 'Read a file's content' tool on '{resume_path}'.\n"
        "Once you have the text, extract the following:\n"
        "1. Full Name and Contact Info (if available)\n"
        "2. Educational Background (Degree and College)\n"
        "3. List of Technical Skills (Python, Docker, AI, etc.)\n"
        "4. A 3-sentence summary of their professional experience."
    ),
    expected_output="A clean, professional recruitment report in Markdown format.",
    agent=screener
)

talent_flow_crew = Crew(
    agents=[screener],
    tasks=[screening_task],
    process=Process.sequential,
    verbose=True,
    max_rpm=2 
)

if __name__ == "__main__":
    print("\n--- Talent-Flow AI: Screening Initialized ---\n")
    try:
        result = talent_flow_crew.kickoff()
        print("\n\n" + "★"*40)
        print("   OFFICIAL CANDIDATE REPORT")
        print("★"*40 + "\n")
        print(result)
    except Exception as e:
        print(f"Deployment Error: {e}")