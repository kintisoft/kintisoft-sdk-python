# kintisoft_sdk/exceptions.py

class KintiSoftError(Exception):
    def __init__(self, message: str, status: int | None = None, details: object | None = None):
        super().__init__(message)
        self.status = status
        self.details = details

    def __str__(self) -> str:
        if self.status is not None:
            return f"[{self.status}] {super().__str__()}"
        return super().__str__()
