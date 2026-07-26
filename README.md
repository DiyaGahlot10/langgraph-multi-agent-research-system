# LangGraph Multi-Agent Research Assistant

An AI-powered **multi-agent research system** built using **LangGraph**, **LangChain**, and **Google Gemini**. The system coordinates multiple AI agents to research a topic, verify factual information, and generate a structured research report.

##  Features

-  Research Agent for web search and information gathering
-  Verification Agent for fact-checking
-  Report Writer Agent for structured report generation
-  Web scraping using BeautifulSoup
-  LangGraph workflow orchestration
-  Google Gemini integration

##  Workflow

```
User Query
     │
     ▼
Research Agent
     │
     ▼
Verification Agent
     │
     ▼
Report Writer
     │
     ▼
Final Research Report
```

##  Tech Stack

- Python
- LangGraph
- LangChain
- Google Gemini
- BeautifulSoup
- Requests

##  Project Structure

```
agents/
graph/
prompts/
tools/
tests/
utils/
main.py
```

## Future Improvements

- Streamlit UI
- PDF report export
- Better source citation
- Parallel agent execution
- Memory support
- Additional research tools

---

