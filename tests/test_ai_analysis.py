
import pytest
import ai_analysis


def test_generate_ai_analysis_when_api_fails(monkeypatch):

    # Arrange: Create a fake Gemini client
    class FakeModels:

        def generate_content(self, model, contents):
            raise RuntimeError("Simulated Gemini API failure")

    class FakeClient:

        def __init__(self, api_key):
            self.models = FakeModels()

    # Replace the real Gemini client with our fake client
    monkeypatch.setattr(ai_analysis.genai, "Client", FakeClient)

    # Act and Assert: Verify the failure is raised
    with pytest.raises(
        RuntimeError,
        match="Simulated Gemini API failure"
    ):
        ai_analysis.generate_ai_analysis({
            "overall_performance": {
                "Total_Revenue": 335050
            }
        })


def test_generate_ai_analysis_success(monkeypatch):

    # Arrange
    class FakeResponse:
        text = "Electronics is the highest revenue category."

    class FakeModels:

        def generate_content(self, model, contents):
            return FakeResponse()

    class FakeClient:

        def __init__(self, api_key):
            self.models = FakeModels()

    monkeypatch.setattr(ai_analysis.genai, "Client", FakeClient)

    # Act
    result = ai_analysis.generate_ai_analysis({
        "overall_performance": {
            "Total_Revenue": 335050
        }
    })

    # Assert
    assert result == "Electronics is the highest revenue category."


def test_generate_ai_analysis_with_empty_response(monkeypatch):

    # Arrange
    class FakeResponse:
        text = None

    class FakeModels:

        def generate_content(self, model, contents):
            return FakeResponse()

    class FakeClient:

        def __init__(self, api_key):
            self.models = FakeModels()

    monkeypatch.setattr(
        ai_analysis.genai,
        "Client",
        FakeClient
    )

    # Act and Assert
    with pytest.raises(
        ValueError,
        match="Gemini returned an empty response"
    ):
        ai_analysis.generate_ai_analysis({
            "overall_performance": {
                "Total_Revenue": 335050
            }
        })
