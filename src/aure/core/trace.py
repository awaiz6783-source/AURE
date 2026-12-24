from datetime import datetime


class ExecutionTrace:
    def __init__(self, task_id):
        self.task_id = task_id
        self.events = []

    def record_event(self, event_type, details):
        event = {
            "event_type": event_type,
            "details": details,
            "timestamp": datetime.now().isoformat()
        }
        self.events.append(event)
    def get_trace(self):
        return {
            "task_id": self.task_id,
            "total_events": len(self.events),
            "events": self.events
        }


