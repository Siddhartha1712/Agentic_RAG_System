import logging
from typing import Literal

from sqlalchemy import Result 
from app.rag.llm import get_chat_model
from langchain_tavily import TavilySearch
from langgraph.graph import StateGraph, START, END
from app.core.config import get_settings
from app.rag.state import AgentState, RouteDecision, EvidenceGrade
from app.rag.vectorstore import get_retriever

logger = logging.getLogger(__name__)
settings = get_settings()

_llm = get_chat_model()
_web_search = None 

def web_search_tool():
    global _web_search
    if _web_search is None:
        if not settings.tavily_api_key:
            raise RuntimeError("Tavily api key not found")
    _web_search = TavilySearch(
        tavily_api_key = settings.tavily_api_key,
        max_results = 5,
        topic = "general",
        include_answer=True,
        include_raw_content =False
    )
    return _web_search

def add_tace(state:AgentState,message:str):
    return [*state.get("trace",[]),message]

router_llm = _llm.with_structured_output(
    RouteDecision,
    method="json_mode"
)

def route_question(state: AgentState):
    question = state["question"]

    decision = router_llm.invoke(f"""
    you are an agentic rag assistant 
    
    Route to "direct" if the user asks greetings, thanks, or general conversations
    Route to "kb" if the user asks for anything other than genral conversation such as any information about certain things or topics

    Question:
    {question}

    return your resone as valid JSON
    Example:
    {{"route":"kb"}}
    """)

    print(f"Router decision: {decision}")

    return {
        "current_query": question,
        "source_used": decision.route # type: ignore
    }

def route_after_router(state:AgentState)-> Literal["retrieve_kb","direct_answer"]:
    route = state.get("source_used")
    if route == "kb":
        return "retrieve_kb"
    elif route == "direct":
        return "direct_answer"
    else:
        raise ValueError(f"Invalid route: {route}")

def retrieve_kb(state:AgentState):
    query = state["current_query"]
    docs = get_retriever().invoke(query)
    print(f"Current query: {query}")
    print(f"Retrieved {len(docs)} documents from the knowledge base.")

    return {
        "kb_docs": docs,
    }

def grade_kb_evidence(state:AgentState):
    question = state["current_query"]
    kb_grader_llm = _llm.with_structured_output(EvidenceGrade,method="json_mode")

    context_docs = "\n\n".join(
        f"Source: {doc.metadata.get('source')}\nContent: {doc.page_content}" for doc in state["kb_docs"]
    )
    grade = kb_grader_llm.invoke(f"""
    You are an agentic rag evidence grader.
    question: 
    {question}
    private kb evidence:
    {context_docs}

    can this private kb evidence answer the question?
    Return "Strong" if it can answer,
    Return "Weak" if it cannot answer. 

    Return your response as valid JSON.
    Example:    
    {{"grade":"Strong"}}
    """)
    print("Private KB grade: ",grade.grade) #type:ignore
    return {
        "kb_grade":grade.grade #type:ignore
    }

def decide_after_kb_grader(state:AgentState)-> Literal["web_search","generate_from_kb"]:
    grade = state.get("kb_grade")
    if grade == "Strong":
        return "generate_from_kb"
    elif grade == "Weak":
        return "web_search"
    else:
        raise ValueError(f"Invalid grade: {grade}")

def search_web(state:AgentState):
    query = state["current_query"]
    results = web_search_tool().invoke({"query":query})

    #Tavily can return either dict or list depends on package version
    #Conveting it into readable text

    output,citation = [], []
    if isinstance(results,dict):
        answer = results.get("answer","")
        result = results.get("results","")

        if answer:
            output.append(f"Tavily answers: {answer}")
        for item in result if isinstance(result,list) else []:
            title = item.get("title","")
            url = item.get("url","")
            content = item.get("content","")

            output.append(f"Title:{title} \nURLs:{url}\ncontent{content}")
            citation.append({"title":title or url,"url":url,"type":"web"})
        web_text = "\n\n".join(output) if output else str(result)
    else:
        output.append(str(results))
        web_text = "\n\n".join(output)
    return {
        "web_results":web_text,
        "citations":citation,
        "source_used":"web",
        "trace": add_tace(state,"web fallback -> Tavily Search")
    }

def grade_web_content(state:AgentState):
    query = state['current_query']
    web_content = state['web_results']
    web_graded_llm = _llm.with_structured_output(EvidenceGrade,method="json_mode")

    grade = web_graded_llm.invoke(f"""
    You are Content Grader
     
    question:
    {query}
    content:
    {web_content}

    If the Content can able to answer the question?
    Return "Strong" if content can answer question
    Return "Weak" if content cannot answer question
    Return only valid json with a single grade field, for example {{"grade":"Strong"}}.
    """)
    print("[Web Grader]",grade.grade) #type: ignore
    return {
        "web_grade":grade.grade #type: ignore
    }
MAX_RETRIES = 1

def decide_after_web_grade(state:AgentState):
    if state['web_grade'] == 'Strong':
        return 'generate_from_web'
    if state['retry_count']<MAX_RETRIES:
        return "rewrite_query"
    return "answer_insufficient"

def rewrite_query(state: AgentState):
    query = state['current_query']
    state['retry_count'] = state['retry_count']+1

    rewritten = _llm.invoke(f'''
    Rewrite the query given for better retrival and web search

    Rules:
    - Preserve the orginal intent
    - Do not answer to the question
    - Give only Rewritten query
    - make it specific and search friendly

    query:
    {query}

''').content.strip() # type: ignore
    print("Rewrittn Qury",rewritten)
    return{"current_query":rewritten}

def generate_from_kb(state: AgentState):
    query = state['current_query']

    kb_docs = "\n\n".join(
        f"[Source: {doc.metadata.get('source')}]\n{doc.page_content}"
        for doc in state['kb_docs']
    )

    answer = _llm.invoke(f'''
    You are a Technical Instructor
    Answer only from the private Knowledge base content

    Rules:
    - Beginners-friendly explaination.
    - Do not invent unsupport details
    - Include source type: Private KB

    question:
    {query}
    Private KB Docs:
    {kb_docs}
    ''').content.strip() # type: ignore
    return {
        "source_used":"Private KB",
        "answer":answer
    }

def generate_from_web(state:AgentState):
    query = state["question"]

    web_ans = state['web_results']

    answer = _llm.invoke(f'''
    You are a technical Instructor

    The private kb is insufficient, so web search was used

    Rules:
    - Use a beginner friendly explaination
    - Do not invent unsupport details
    - Mention that the answer is based on tavily web search
    - If urls present in the content, include only the most useful URLS.
    - don't create any tables, use paragraph, points or other methods

    Question:
    {query}
    Web Search content:
    {web_ans}

''').content.strip() #type: ignore

    return {
        "answer": answer,
        "source_used":"web_search"
    }

def direct_answer(state:AgentState):
    question = state['question']

    response = _llm.invoke(f'''
    Respond briefly and naturally 

    Message:
    {question}
''').content
    return {
        "answer":response,
        "source_used":"direct"
    }

def answer_insufficient(state: AgentState):
    answer = (
        "I Could not find enough reliable evidence in private KB"
        "or the web search results to answer this confidently"
        "Please provide more specific documents or rephrase the question."
    )
    return{
        "answer":answer,
        "soruce_used":"Insufficient_Evidence"
    }


def build_graph():
    graph = StateGraph(AgentState)
    for name,fn in{
        "route_question":route_question,
        "retrieve_kb":retrieve_kb,
        "web_search":search_web,
        "grade_kb_evidence":grade_kb_evidence,
        "grade_web_content":grade_web_content,
        "rewrite_query":rewrite_query,
        "generate_from_kb":generate_from_kb,
        "generate_from_web":generate_from_web,
        "direct_answer":direct_answer,
        "answer_insufficient":answer_insufficient
    }.items():
        graph.add_node(name,fn)


    graph.add_edge(START,"route_question")
    graph.add_conditional_edges(
    "route_question",
    route_after_router,
    {
        "retrieve_kb":"retrieve_kb",
        "direct_answer":"direct_answer"
        }
    )
    graph.add_edge("retrieve_kb","grade_kb_evidence")

    graph.add_conditional_edges(
        "grade_kb_evidence",
        decide_after_kb_grader,{
            "generate_from_kb":"generate_from_kb",
            "web_search":"web_search"
        }
    )

    graph.add_edge("web_search","grade_web_content")
    graph.add_conditional_edges(
        "grade_web_content",
        decide_after_web_grade,
        {
            "generate_from_web":"generate_from_web",
            "rewrite_query":"rewrite_query",
            "answer_insufficient":"answer_insufficient"
        }
    )

    graph.add_edge("rewrite_query","retrieve_kb")
    graph.add_edge("generate_from_kb",END)
    graph.add_edge("generate_from_web",END)
    graph.add_edge("direct_answer",END)
    graph.add_edge("answer_insufficient",END)

    return graph.compile()

    
agent = build_graph()
def ask_agent(question:str):
    initial_state:AgentState = {
        "question":question, 
        "current_query":question,
        "kb_docs":[],
        "web_results":"",
        "kb_grade":"",
        "web_grade":"",
        "answer":"",
        "source_used":"",
        "retry_count":0,
        "trace":[],
        "citations":[]
    } # type: ignore
    return agent.invoke(initial_state)

    