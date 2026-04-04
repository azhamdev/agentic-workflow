from scalar_fastapi import get_scalar_api_reference
from fastapi import FastAPI

from app.modules.research.schema import ResearchInput
from app.modules.research.tasks import research_task


app = FastAPI()

@app.post("/research")
def do_research(body: ResearchInput):
    research_task.delay(body.user_story) 

    return {"message": "Processing"}

@app.get("/scalar")
def scalar():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title
    )