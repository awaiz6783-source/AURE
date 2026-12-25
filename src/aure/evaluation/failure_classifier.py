class FailureClassifier:
    FAILURE_TYPES = {
        "timeout",
        "tool_error",
        "invalid_output",
        "unknown",
    }

    def classify(self, error_type=None, message=""):
        if error_type in self.FAILURE_TYPES:
            category = error_type
        else:
            text = str(message).lower()

            if "timeout" in text or "timed out" in text:
                category = "timeout"

            elif "tool" in text or "execution failed" in text:
                category = "tool_error"

            elif "invalid output" in text or "unexpected output" in text:
                category = "invalid_output"

            else:
                category = "unknown"

        return {
            "category": category,
            "message": str(message),
        }
