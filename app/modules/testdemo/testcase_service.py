from app.modules.testcase.services.testcase_service import analyze_requirement
from app.modules.testcase.schemas.testcase import TestAnalysisResponse

if __name__ == '__main__':
    response = analyze_requirement("登录模块")
    print(response.model_dump_json())
    # response = {"requirement='用户输入“你叫什么”与软件测试需求分析无关，拒绝回答' items=[TestPoint(test_points='拒绝回答：仅分析软件测试需求，不处理无关问题', risk_level='low')]"}
    print(TestAnalysisResponse.model_validate(response))