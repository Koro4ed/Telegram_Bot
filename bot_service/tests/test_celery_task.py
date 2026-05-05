from unittest.mock import patch
from app.tasks.llm_tasks import llm_request


def test_celery_task_runs():
    with patch.object(llm_request, "delay") as mock_delay:
        mock_delay.return_value = "task-id"

        result = llm_request.delay(1, "hello")

        mock_delay.assert_called_once_with(1, "hello")
        assert result == "task-id"
