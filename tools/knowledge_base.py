import json
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class SearchKnowledgeBaseInput(BaseModel):
    """Input for the internal knowledge base search tool."""

    query: str = Field(..., description="Search term, such as 'error 500' or 'export excel'")
    category: str = Field(default="all", description="Category: bugs, questions, features or all")


class SearchKnowledgeBase(BaseTool):
    name: str = "search_knowledge_base"
    description: str = "Searches the company's internal knowledge base for approved support answers."
    args_schema: Type[BaseModel] = SearchKnowledgeBaseInput

    def _run(self, query: str, category: str = "all") -> str:
        with open("data/knowledge_base.json", "r", encoding="utf-8") as file:
            base = json.load(file)

        results = []
        categories = [category] if category != "all" else base.keys()

        for cat in categories:
            for item in base.get(cat, []):
                item_text = json.dumps(item, ensure_ascii=False).lower()
                if any(term.lower() in item_text for term in query.split()):
                    results.append(f"[{cat.upper()}] {item}")

        if not results:
            return "No approved answer found in the knowledge base."

        return "\n\n".join(results[:3])
