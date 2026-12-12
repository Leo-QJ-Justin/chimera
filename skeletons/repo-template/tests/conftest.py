import pytest


class StubModel:
    """Stands in for a model call: returns canned replies in order and records each prompt."""

    def __init__(self, replies: list[str]):
        self.replies = list(replies)
        self.prompts: list[str] = []

    def __call__(self, prompt: str) -> str:
        self.prompts.append(prompt)
        return self.replies.pop(0)


@pytest.fixture
def stub_model() -> StubModel:
    return StubModel(["stub reply"])
