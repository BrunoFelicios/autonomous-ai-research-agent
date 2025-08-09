import httpx
from bs4 import BeautifulSoup

class ResearchAgent:
    def __init__(self):
        pass
    def run(self, query):
        html = httpx.get(f'https://duckduckgo.com/html/?q={query}').text
        soup = BeautifulSoup(html, 'html.parser')
        results = [a.text for a in soup.select('.result__title')]
        return results
