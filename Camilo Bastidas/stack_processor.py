import random

CLIENTS = {
    "CLI-001": {"name": "Maria Gomez",    "credit_score": 720, "active_loans": 0, "approved": []},
    "CLI-002": {"name": "Carlos Perez",   "credit_score": 580, "active_loans": 1, "approved": []},
    "CLI-003": {"name": "Ana Rodriguez",  "credit_score": 810, "active_loans": 0, "approved": []},
    "CLI-004": {"name": "Luis Martinez",  "credit_score": 640, "active_loans": 2, "approved": []},
}

LOAN_RATES = {
    "HIPOTECARIO":  0.08,
    "PERSONAL":     0.15,
    "VEHICULO":     0.12,
    "EDUCATIVO":    0.06,
}

MIN_CREDIT_SCORE  = 600
MAX_DEBT_RATIO    = 0.40
MAX_ACTIVE_LOANS  = 2


class ApprovalStack:

    def __init__(self):
        self._stack = []

    def push(self, step: dict):
        self._stack.append(step)

    def pop(self) -> dict | None:
        if self.is_empty():
            return None
        return self._stack.pop()

    def is_empty(self) -> bool:
        return len(self._stack) == 0

    def get_all(self) -> list:
        return list(self._stack)

    def clear(self):
        self._stack.clear()


class LoanProcessor:

    def __init__(self):
        self.stack = ApprovalStack()

    def _get_client(self, client_id: str) -> dict | None:
        return CLIENTS.get(client_id)

    def process(self, request: dict) -> dict:
        self.stack.clear()
        steps_log  = []
        amount     = request["amount"]
        income     = request["income"]
        client_id  = request["client_id"]
        loan_type  = request["loan_type"]
        client     = self._get_client(client_id)

        identity_step = {"name": "IDENTITY", "description": f"Verificar identidad de {client_id}"}
        if client is None:
            identity_step["result"] = "FAILED"
            identity_step["error"]  = "Cliente no registrado en el sistema"
            steps_log.append(identity_step)
            return self._rollback(request, steps_log, identity_step["error"])

        identity_step["result"] = "OK"
        self.stack.push(identity_step)
        steps_log.append(identity_step)

        credit_step = {"name": "CREDIT", "description": f"Revisar historial crediticio (score: {client['credit_score']})"}
        if client["credit_score"] < MIN_CREDIT_SCORE:
            credit_step["result"] = "FAILED"
            credit_step["error"]  = f"Score crediticio insuficiente ({client['credit_score']} < {MIN_CREDIT_SCORE})"
            steps_log.append(credit_step)
            return self._rollback(request, steps_log, credit_step["error"])

        if client["active_loans"] >= MAX_ACTIVE_LOANS:
            credit_step["result"] = "FAILED"
            credit_step["error"]  = f"Limite de prestamos activos alcanzado ({client['active_loans']})"
            steps_log.append(credit_step)
            return self._rollback(request, steps_log, credit_step["error"])

        credit_step["result"] = "OK"
        self.stack.push(credit_step)
        steps_log.append(credit_step)

        capacity_step = {"name": "CAPACITY", "description": "Calcular capacidad de pago vs ingreso"}
        rate          = LOAN_RATES.get(loan_type, 0.15)
        monthly_quota = (amount * rate) / 12
        debt_ratio    = monthly_quota / income if income > 0 else 1.0

        if debt_ratio > MAX_DEBT_RATIO:
            capacity_step["result"] = "FAILED"
            capacity_step["error"]  = f"Ratio deuda/ingreso excede el limite ({debt_ratio:.0%} > {MAX_DEBT_RATIO:.0%})"
            steps_log.append(capacity_step)
            return self._rollback(request, steps_log, capacity_step["error"])

        capacity_step["result"] = "OK"
        self.stack.push(capacity_step)
        steps_log.append(capacity_step)

        approval_step = {"name": "APPROVAL", "description": "Generar contrato y registrar prestamo"}
        if random.random() < 0.08:
            approval_step["result"] = "FAILED"
            approval_step["error"]  = "Falla en sistema de registro de contratos"
            steps_log.append(approval_step)
            return self._rollback(request, steps_log, approval_step["error"])

        client["active_loans"] += 1
        client["approved"].append({"loan_id": request["id"], "amount": amount, "type": loan_type})
        approval_step["result"]       = "OK"
        approval_step["monthly_quota"] = round(monthly_quota, 2)
        approval_step["rate"]          = rate
        self.stack.push(approval_step)
        steps_log.append(approval_step)
        self.stack.clear()

        return {
            "success":        True,
            "request_id":     request["id"],
            "steps":          steps_log,
            "rollback_steps": [],
            "monthly_quota":  round(monthly_quota, 2),
            "rate":           rate,
            "message":        f"Prestamo {request['id']} aprobado — Cuota mensual: ${monthly_quota:,.2f}",
            "clients":        self._get_clients()
        }

    def _rollback(self, request: dict, steps_log: list, error: str) -> dict:
        rollback_steps = []
        while not self.stack.is_empty():
            step = self.stack.pop()
            rollback_steps.append({
                "name":        f"REVERTIR {step['name']}",
                "description": f"Anulando: {step['description']}"
            })

        client = self._get_client(request.get("client_id", ""))
        if client:
            approval_done = any(s["name"] == "APPROVAL" and s.get("result") == "OK" for s in steps_log)
            if approval_done:
                client["active_loans"] = max(0, client["active_loans"] - 1)

        return {
            "success":        False,
            "request_id":     request["id"],
            "steps":          steps_log,
            "rollback_steps": rollback_steps,
            "error":          error,
            "message":        f"Prestamo {request['id']} RECHAZADO — rollback ejecutado",
            "clients":        self._get_clients()
        }

    def _get_clients(self) -> dict:
        return {
            k: {
                "name":         v["name"],
                "credit_score": v["credit_score"],
                "active_loans": v["active_loans"]
            }
            for k, v in CLIENTS.items()
        }

    def get_clients(self) -> dict:
        return self._get_clients()
