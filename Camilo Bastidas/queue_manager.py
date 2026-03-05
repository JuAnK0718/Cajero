from collections import deque
from datetime import datetime
import uuid


class LoanQueue:

    def __init__(self):
        self._queue = deque()

    def enqueue(self, applicant_name: str, loan_type: str, amount: float, income: float) -> dict:
        request = {
            "id":             str(uuid.uuid4())[:8].upper(),
            "applicant":      applicant_name,
            "loan_type":      loan_type,
            "amount":         amount,
            "income":         income,
            "timestamp":      datetime.now().strftime("%H:%M:%S"),
            "status":         "PENDING"
        }
        self._queue.append(request)
        return request

    def dequeue(self) -> dict | None:
        if self.is_empty():
            return None
        return self._queue.popleft()

    def peek(self) -> dict | None:
        if self.is_empty():
            return None
        return self._queue[0]

    def is_empty(self) -> bool:
        return len(self._queue) == 0

    def size(self) -> int:
        return len(self._queue)

    def get_all(self) -> list:
        return list(self._queue)

    def clear(self):
        self._queue.clear()
