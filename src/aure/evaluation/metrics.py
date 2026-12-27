class ReliabilityMetrics:
    def __init__(self):
        self.total_tasks = 0
        self.successful_tasks = 0
        self.failed_tasks = 0

    def record_success(self):
        self.total_tasks += 1
        self.successful_tasks += 1

    def record_failure(self):
        self.total_tasks += 1
        self.failed_tasks += 1

    def get_succes_rate(self):
        if self.total_tasks == 0:
            return 0.0
        return (self.successful_tasks / self.total_tasks) * 100

    def get_failure_rate(self):
        if self.total_tasks == 0:
            return 0.0
        return (self.failed_tasks / self.total_tasks) * 100
