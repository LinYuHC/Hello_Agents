
class LLMClientError(Exception):
    pass

class LLMTimeoutError(LLMClientError):
    pass

class LLMConnectionError(LLMClientError):
    pass