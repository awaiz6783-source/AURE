from aure.core.engine import AgentExecution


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
