from typing import Literal, Annotated

from pydantic import BaseModel, Field, StringConstraints


vali_prompt = Annotated[str,StringConstraints(min_length=1,strict=True,strip_whitespace=True)]

class TestPoint(BaseModel):
    """
    单个测试点，格式校验
    """
    test_points: Annotated[str,StringConstraints(min_length=1,strip_whitespace=True,strict=True)]
    risk_level: Literal["low", "medium", "high"] = Field(description="测试点风险等级")

class TestAnalysis(BaseModel):
    """
    测试点输出，字段校验模板
    """
    requirement:vali_prompt
    items:Annotated[list[TestPoint],Field(min_length=3,max_length=5)]

# 定义用户传参数据模型 Prompt
class AnalyzeRequirementRequest(BaseModel):
    """
    需求-Request校验
    """
    requirement:vali_prompt

class AnalyzeRequirementResponse(BaseModel):
    """
    需求-response output model
    """
    requirement: str
    message:str
    code:int