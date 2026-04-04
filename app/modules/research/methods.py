import json
import logging

from .prompt import REPORT_SYSTEM_PROMPT
from .schema import UserStorySchema
from app.utils.openai import oa_client
from app.utils.tavily import tavily_client

logger = logging.getLogger(__name__)


def generate_user_stories(feature_description:str) -> UserStorySchema:
    response = oa_client.chat.completions.parse(
        model="google/gemini-3-flash-preview",
        messages=[{
            "role": "system",
            "content": "generate a list of user stories for a proposed SaaS feature."
        },{
            "role": "user",
            "content": f"feature description: {feature_description}"
        }],
        response_format= UserStorySchema
    )
    if not response:
        raise ValueError("no response from OpenAI API")
    parsed_data = response.choices[0].message.parsed.model_dump() # type: ignore
    return UserStorySchema(**parsed_data)

def search_web(query:str) -> str:
    result = tavily_client.search(query=query, search_depth="advanced", include_raw_content="markdown")
    print(f"Search result: {result}")

    response = oa_client.chat.completions.create(
        model="deepseek/deepseek-v3.2-exp",
        messages=[{
            "role": "system",
            "content": "You are a helpful assistant that summarizes search results."
        },{
            "role": "user",
            "content": f"Search query: {query}\nSearch result: {result}\nSummarize the search result in a clear and concise manner. Oriented to developers and technical teams."
        }],
        extra_body={"reasoning":{"enabled": True}}
    )

    return response.choices[0].message.content # type: ignore

def generate_db_schema(feature_description:str, research_context:str) -> str:
    response = oa_client.chat.completions.create(
        model="google/gemini-3-flash-preview",
        messages=[{
            "role": "system",
            "content": "generate a structured DB schema in SQL for a proposed SaaS feature, based on the provided research context."
        },{
            "role": "user",
            "content": f"feature description: {feature_description}\nresearch context: {research_context}"
        }],
    )
    return response.choices[0].message.content # type: ignore

def generate_report(feature_description:str, research_context:str) -> str:
    response = oa_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{
            "role": "system",
            "content": REPORT_SYSTEM_PROMPT.format(research_context=research_context)
        },{
            "role": "user",
            "content": f"feature description: {feature_description}"
        }],
        extra_body={"reasoning":{"enabled": True}}
    )
    return response.choices[0].message.content # type: ignore




