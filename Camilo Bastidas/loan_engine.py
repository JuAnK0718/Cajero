from datetime import datetime
from queue_manager import LoanQueue
from stack_processor import LoanProcessor
from audit_array import RejectionArray


class LoanEngine:

    def __init__(self):
        self.queue     = LoanQueue()
        self.processor = LoanProcessor()
        self.rejections = RejectionArray()
        self.history   = []

    def submit_request(self, applicant_name: str, client_id: str,
                       loan_type: str, amount: float, income: float) -> dict:
        request = self.queue.enqueue(applicant_name, loan_type, amount, income)
        request["client_id"] = client_id
        return {"queued": True, "request": request, "queue_size": self.queue.size()}

    def process_next(self) -> dict:
        request = self.queue.dequeue()
        if request is None:
            return {"error": "La cola esta vacia — no hay solicitudes pendientes"}

        request["status"] = "PROCESSING"
        result = self.processor.process(request)

        if not result["success"]:
            self.rejections.insert(
                request_id = request["id"],
                applicant  = request["applicant"],
                loan_type  = request["loan_type"],
                amount     = request["amount"],
                reason     = result.get("error", "Error desconocido"),
                timestamp  = datetime.now().strftime("%H:%M:%S")
            )
            request["status"] = "REJECTED"
        else:
            request["status"] = "APPROVED"

        self.history.append({
            "request":      request,
            "result":       result,
            "processed_at": datetime.now().strftime("%H:%M:%S")
        })
        return result

    def process_all(self) -> list:
        results = []
        while not self.queue.is_empty():
            results.append(self.process_next())
        return results

    def get_state(self) -> dict:
        return {
            "queue": {
                "items": self.queue.get_all(),
                "size":  self.queue.size()
            },
            "rejections": {
                "items":    self.rejections.get_all(),
                "raw":      self.rejections.get_raw_array(),
                "count":    self.rejections.count(),
                "capacity": self.rejections.capacity()
            },
            "clients": self.processor.get_clients(),
            "history": self.history[-30:]
        }

    def reset(self):
        self.queue.clear()
        self.rejections.clear()
        self.history.clear()
        from stack_processor import CLIENTS
        for c in CLIENTS.values():
            c["active_loans"] = 0
            c["approved"]     = []
        CLIENTS["CLI-001"]["credit_score"] = 720
        CLIENTS["CLI-002"]["credit_score"] = 580
        CLIENTS["CLI-003"]["credit_score"] = 810
        CLIENTS["CLI-004"]["credit_score"] = 640
