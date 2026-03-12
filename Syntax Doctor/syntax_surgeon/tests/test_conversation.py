from syntax_surgeon import conversation


def test_stub_response():
    assert "stub" in conversation.ask("hello")
