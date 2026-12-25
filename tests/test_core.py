from aure.core.engine import AgentExecution
from aure.evaluation.failure_classifier import FailureClassifier
from aure.core.trace import ExecutionTrace


def test_initial_execution_state():
    execution = AgentExecution("test-agent")

    assert execution.agent_name == "test-agent"
    assert execution.status == "pending"
    assert execution.result is None


def test_mark_success():
    execution = AgentExecution("test-agent")

    execution.mark_success("Task completed")

    assert execution.status == "success"
    assert execution.result == "Task completed"


def test_mark_failure():
    execution = AgentExecution("test-agent")

    execution.mark_failure("Connection timeout")

    assert execution.status == "failure"
    assert execution.result == "Connection timeout"


def test_execution_report():
    execution = AgentExecution("test-agent")
    execution.mark_success("Completed")

    report = execution.get_report()

    assert report == {
        "agent": "test-agent",
        "status": "success",
        "result": "Completed"
    }

def test_failure_classifier_timeout():
    classifier = FailureClassifier()
    result = classifier.classify("timeout", "Task timed out")

    assert result["category"] == "timeout"


def test_failure_classifier_tool_error():
    classifier = FailureClassifier()
    result = classifier.classify("tool_error", "Tool execution failed")

    assert result["category"] == "tool_error"


def test_failure_classifier_invalid_output():
    classifier = FailureClassifier()
    result = classifier.classify("invalid_output", "Unexpected output")

    assert result["category"] == "invalid_output"


def test_failure_classifier_unknown():
    classifier = FailureClassifier()
    result = classifier.classify(None, "Something went wrong")

    assert result["category"] == "unknown"


def test_trace_initial_state():
    trace = ExecutionTrace("TASK-001")

    assert trace.task_id == "TASK-001"
    assert trace.events == []


def test_trace_records_event():
    trace = ExecutionTrace("TASK-001")
    trace.record_event("task_started", "Agent started")

    assert len(trace.events) == 1
    assert trace.events[0]["event_type"] == "task_started"
    assert trace.events[0]["details"] == "Agent started"


def test_trace_records_multiple_events():
    trace = ExecutionTrace("TASK-001")
    trace.record_event("task_started", "Agent started")
    trace.record_event("task_completed", "Task finished")

    assert len(trace.events) == 2


def test_trace_report():
    trace = ExecutionTrace("TASK-001")
    trace.record_event("task_started", "Agent started")

    report = trace.get_trace()

    assert report["task_id"] == "TASK-001"
    assert report["total_events"] == 1
    assert len(report["events"]) == 1
