from fastapi import FastAPI
from agents.research_agent import ResearchAgent

app = FastAPI()
agent = ResearchAgent()

@app.get('/')
async def root():
    return {'message': 'Autonomous AI Research Agent running'}

@app.get('/research')
async def research(query: str):
    return {'query': query, 'results': agent.run(query)}
