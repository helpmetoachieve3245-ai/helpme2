"""Unit tests for helpme2.core."""


from helpme2.core import Config, greet, process_data


def test_greet_default():
    assert greet("Alice") == "APP: Hello, Alice! Welcome to helpme2."


def test_greet_custom_prefix():
    assert greet("Bob", Config(prefix="HELLO")) == "HELLO: Hello, Bob! Welcome to helpme2."


def test_greet_disabled():
    assert greet("Carol", Config(enabled=False)) == "Greetings are disabled."


def test_process_data():
    result = process_data(["  a  ", "b", "", "  c  "])
    assert result.items == ["a", "b", "c"]
    assert result.count == 3
    assert result.prefix == "APP"
