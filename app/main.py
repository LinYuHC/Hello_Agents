from fastapi import FastAPI
from app.modules.testcase.api import testcase

app = FastAPI(
    title="AITestLab",
    description="AI_Test_Case_Builder",
    version="1.0.0"
)

app.include_router(
    router=testcase.router,
    prefix="/api/v1"
)