MAX_SIZE = 10


class RejectionArray:

    def __init__(self):
        self._array = [None] * MAX_SIZE
        self._head  = 0
        self._count = 0

    def insert(self, request_id: str, applicant: str, loan_type: str,
               amount: float, reason: str, timestamp: str):
        self._array[self._head] = {
            "index":      self._head,
            "request_id": request_id,
            "applicant":  applicant,
            "loan_type":  loan_type,
            "amount":     amount,
            "reason":     reason,
            "timestamp":  timestamp
        }
        self._head = (self._head + 1) % MAX_SIZE
        if self._count < MAX_SIZE:
            self._count += 1

    def get_at(self, index: int) -> dict | None:
        if 0 <= index < MAX_SIZE:
            return self._array[index]
        return None

    def get_all(self) -> list:
        result = []
        for i in range(self._count):
            idx = (self._head - 1 - i) % MAX_SIZE
            if self._array[idx] is not None:
                result.append(self._array[idx])
        return result

    def get_raw_array(self) -> list:
        return list(self._array)

    def count(self) -> int:
        return self._count

    def capacity(self) -> int:
        return MAX_SIZE

    def clear(self):
        self._array = [None] * MAX_SIZE
        self._head  = 0
        self._count = 0
