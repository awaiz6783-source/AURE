class AgentExecution:
    def __init__(self, agent_name):
        self.agent_name = agent_name
        self.status ="pending"
        self.result = None

    def mark_success(self, result):
        self.status = "success"
        self.result = result

    def mark_failure(self, reason):
        self.status = "failure"
        self.result = reason


    def get_report(self):
        return {
            "agent": self.agent_name,
            "status": self.status,
            "result": self.result
        }
