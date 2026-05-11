# 🤖 Autonomous AI Sector Analyst 

A multi-agent Python architecture designed to automate quantitative market research and generate executive-ready investment briefs.

## 📌 The Business Problem
Traditional preliminary sector analysis requires hours of manual web scraping, data aggregation, and formatting by junior analysts. This creates bottlenecks in rapidly shifting macro environments. 

## 🚀 The Solution
This tool leverages the **CrewAI framework** to deploy a squad of autonomous AI agents that handle the heavy lifting:
1. **The Researcher:** Equipped with live web-scraping APIs to extract strictly quantitative data (CAGR, subsidy limits, market share percentages).
2. **The Analyst:** Synthesizes the raw data into a strict, 3-paragraph investment brief featuring the thesis, the math, and a direct BUY/HOLD/AVOID recommendation.

## 🛠️ Tech Stack & Architecture
* **Language:** Python
* **Framework:** CrewAI (Multi-Agent System)
* **LLM Engine:** Google Gemini 2.5 Flash
* **Live Search:** Serper API (Google Search Wrapper)

## 📄 Output Example
The engine generates a clean text file containing the final brief. An example output for the **Indian EV Sector (FY24-25)** is included in this repository (`indian_ev_sector_brief.txt`).