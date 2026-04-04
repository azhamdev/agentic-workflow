from pydantic import BaseModel, Field

class InterviewsSchema(BaseModel):
    interviews: list[str] = Field(description="A list of 5 analytical and technical interview questions designed to extract specific requirements for a proposed SaaS feature.")


class UserStorySchema(BaseModel):
    user_story: list[str] = Field(description="list of 3 user stories for a proposed SaaS feature")


class ResearchInput(BaseModel):
    user_story: str