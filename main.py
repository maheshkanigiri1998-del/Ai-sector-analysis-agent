import os
import sys
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool, ScrapeWebsiteTool

# ---------------------------------------------------------
# 1. SETUP WITH STRICT VALIDATION
# ---------------------------------------------------------
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
serper_key = os.getenv("SERPER_API_KEY")

if not api_key:
    print("❌ CRITICAL ERROR: GEMINI_API_KEY not found in .env file.")
    sys.exit(1)

if not serper_key:
    print("⚠️ CRITICAL ERROR: SERPER_API_KEY not found. Agent cannot search.")
    print("   Get your free tier key instantly at: https://serper.dev")
    sys.exit(1)

# Ensure keys are in the environment for the tools to access
os.environ["GEMINI_API_KEY"] = api_key
os.environ["SERPER_API_KEY"] = serper_key

# ---------------------------------------------------------
# 2. THE FIX: CREWAI NATIVE LLM CONFIGURATION
# ---------------------------------------------------------
# WHY: Langchain wrappers cause Pydantic Validation errors in the newest CrewAI. 
# We MUST use CrewAI's native LLM class with the "gemini/" prefix.
# USING: The absolute latest Gemini 3.1 Pro Preview model.

research_llm = LLM(
    model="gemini/gemini-2.5-flash",
    temperature=0.1,
    api_key=api_key
)

writing_llm = LLM(
    model="gemini/gemini-2.5-flash",
    temperature=0.4,
    api_key=api_key
)

# ---------------------------------------------------------
# 3. TOOLS (LIVE INTERNET CAPABILITY)
# ---------------------------------------------------------
search_tool = SerperDevTool()
scrape_tool = ScrapeWebsiteTool()

# ---------------------------------------------------------
# 4. THE VIRTUAL SQUAD
# ---------------------------------------------------------
researcher = Agent(
    role='Senior Market Researcher',
    goal='Extract hard, quantitative data on the Indian EV market.',
    backstory=(
        "You are a veteran equity researcher at a top-tier Mumbai hedge fund. "
        "You only cite verifiable sources and demand hard numbers (CAGR, subsidy limits, market share). "
        "You ignore corporate fluff."
    ),
    verbose=True,
    allow_delegation=False,
    llm=research_llm,
    tools=[search_tool, scrape_tool]
)

analyst = Agent(
    role='Chief Investment Strategist',
    goal='Convert raw data into a ruthless, executive-ready investment brief.',
    backstory=(
        "You are a Portfolio Manager at a major Indian asset management firm. "
        "You know Managing Directors want the thesis in 3 sentences, the math, and the risks. "
        "No jargon. Just clarity and action."
    ),
    verbose=True,
    allow_delegation=False,
    llm=writing_llm,
    tools=[] 
)

# ---------------------------------------------------------
# 5. TASKS WITH SURGICAL CONSTRAINTS
# ---------------------------------------------------------
task1 = Task(
    description=(
        "Research the Indian EV sector for the upcoming fiscal year. Extract:\n\n"
        "GROWTH CATALYSTS (Top 3)\n"
        "- Quantify: FAME/EMPS subsidies, unit sales CAGR, charging infrastructure targets.\n"
        "DOWNSIDE RISKS (Top 2)\n"
        "- Quantify: Subsidy expirations, battery supply chain costs, Chinese competitor pricing.\n\n"
        "FORMAT: Bullet points with hard numbers. Cite specific sources."
    ),
    expected_output="Bulleted report: 3 catalysts (quantified), 2 risks (quantified). 300-500 words.",
    agent=researcher
)

task2 = Task(
    description=(
        "Using the researcher's data, write a 3-paragraph investment brief.\n\n"
        "PARAGRAPH 1: Thesis (Opportunity, size, timing).\n"
        "PARAGRAPH 2: The Math (Market size, CAGR, margin profiles).\n"
        "PARAGRAPH 3: The Action (BUY/HOLD/AVOID and trigger points).\n\n"
        "TONE: Direct, confident, formatted for a Managing Director."
    ),
    expected_output="Clean 3-paragraph brief (250-350 words) with clear headings and a final recommendation.",
    agent=analyst
)

# ---------------------------------------------------------
# 6. CREW ASSEMBLY & EXECUTION
# ---------------------------------------------------------
finance_squad = Crew(
    agents=[researcher, analyst],
    tasks=[task1, task2],
    process=Process.sequential,
    verbose=True
)

if __name__ == "__main__":
    try:
        print("\n" + "="*60)
        print("🚀 BOOTING UP SECTOR ANALYSIS SQUAD (GEMINI 3.1 PRO)")
        print("="*60 + "\n")
        
        result = finance_squad.kickoff()
        
        if len(str(result)) < 200:
            raise ValueError("Output generated is suspiciously short. Possible failure.")
            
        print("\n" + "="*60)
        print("📊 FINAL INVESTMENT BRIEF")
        print("="*60 + "\n")
        print(result)
        print("\n" + "="*60 + "\n")
        
        save_path = os.path.join(os.getcwd(), "indian_ev_sector_brief.txt")
        with open(save_path, "w", encoding="utf-8") as f:
            f.write(str(result))
        print(f"💾 Brief successfully saved to: {save_path}\n")
        
    except Exception as e:
        print(f"\n❌ EXECUTION FAILED: {str(e)}")