from __future__ import annotations

import unittest

from studio.model import QwenRuntime


class FakeModel:
    def __init__(self, content):
        self.content = content
        self.last_call = None

    def create_chat_completion(self, **kwargs):
        self.last_call = kwargs
        return {"choices": [{"message": {"content": self.content}}], "usage": {"completion_tokens": 9}}


class ModelRuntimeTests(unittest.TestCase):
    def test_generate_applies_profile_and_removes_thinking_block(self):
        model = FakeModel("<think>private reasoning</think>Final answer.")
        runtime = QwenRuntime()
        runtime.model = model

        result = runtime.generate(
            "system",
            "user",
            {
                "temperature": 0.4,
                "top_p": 0.8,
                "top_k": 12,
                "repetition_penalty": 1.05,
                "max_new_tokens": 321,
            },
        )

        self.assertEqual(result, "Final answer.")
        self.assertEqual(model.last_call["temperature"], 0.4)
        self.assertEqual(model.last_call["top_p"], 0.8)
        self.assertEqual(model.last_call["top_k"], 12)
        self.assertEqual(model.last_call["repeat_penalty"], 1.05)
        self.assertEqual(model.last_call["max_tokens"], 321)

    def test_smoke_test_uses_chat_completion_and_returns_visible_text(self):
        model = FakeModel("<think>checking</think>READY")
        runtime = QwenRuntime()
        runtime.model = model

        self.assertEqual(runtime.smoke_test(), "READY")
        self.assertEqual(model.last_call["max_tokens"], 128)


if __name__ == "__main__":
    unittest.main()
