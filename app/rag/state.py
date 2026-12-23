from typing import List, Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langchain_core.documents import Document

class RouteDecision(BaseModel):
    route:Literal['kb','direct'] = Field(description="kb for IT/support queston; direct for greetings")

class EvidenceGrade(BaseModel):
    grade:Literal['Strong','Weak'] = Field(description="Wheather the evvidence is sufficient")

class AgentState(TypedDict):
    question: str
    current_query:str
    kb_docs:List[Document]
    web_results:str
    web_grade:str
    kb_grade:str
    answer:str
    source_used:str
    retry_count:int
    trace:List[str]
    citations:List[dict]