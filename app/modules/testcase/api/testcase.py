from fastapi import APIRouter,HTTPException
# 导入自定义异常类
from app.modules.testcase.exceptions import TestAnalysisError
# 导入pydantic数据模型
from app.modules.testcase.schemas import testcase
from app.modules.testcase.services import testcase_service
# 导入自定义异常类
from app.clients.exceptions import LLMTimeoutError,LLMConnectionError


router = APIRouter(
    prefix="/testcases",
    tags=["测试用例"]
)

@router.get("/health")
def health():
    """
    :return: status:ok
    """
    return {
  "status": "ok",
  "service": "AITestLab"
}

@router.post("/analyze",
             response_model=testcase.TestAnalysis)
def analyze_requirement(req:testcase.AnalyzeRequirementRequest):
    try:
        response = testcase_service.analyze_requirement(req.requirement)
    except TestAnalysisError as e:
        raise HTTPException(status_code=502, detail=str(e))from e
    except LLMTimeoutError as e:
        raise HTTPException(status_code=504, detail=str(e))from e
    except LLMConnectionError as e:
        raise HTTPException(status_code=502, detail=str(e))from e
    return response