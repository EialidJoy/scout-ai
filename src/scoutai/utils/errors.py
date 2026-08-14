class ScoutAIError(Exception):

    """ ScoutAIError extends all exceptions to Exception class and handles all childs customized exception classes """
    def __init__(self, message: str, details: dict | None=None):
        super().__init__(message)
        self.details=details or {}


class APIError(ScoutAIError):

    def __init__(self, message: str, statusCode: int | None = None, **kwargs):
        super().__init__(message, **kwargs)
        self.statusCode=statusCode


class DatabaseError(ScoutAIError):
    pass

class CalendarError(ScoutAIError):
    pass

class TranscriptionError(ScoutAIError):
    pass

class ToolError(ScoutAIError):
    def __init__(self, tool_name: str, message: str, **kwargs):
        super().__init__(f"ToolName '{tool_name}' failed: {message}", **kwargs)
        self.tool_name=tool_name