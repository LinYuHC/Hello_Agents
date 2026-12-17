from pydantic import validate_call, ValidationError
from app.clients import llm_client
from app.modules.testcase.schemas import testcase
from app.prompts import testcase_prompt
from app.modules.testcase.exceptions import TestAnalysisError

@validate_call
def analyze_requirement(prompt:testcase.vali_prompt):
    # 请求调用模型
    content = llm_client.generate(prompt, system_prompt=testcase_prompt.SYSTEM_PROMPT)
    try:

        # 校验模型返回参数
        response = testcase.TestAnalysis.model_validate_json(content)
    except ValidationError as e:
        raise TestAnalysisError(f"模型返回数据不符合校验规则") from e
    return response
