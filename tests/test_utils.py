"""Unit tests for helpme2.utils."""


from helpme2.utils import chunked, slugify


def test_slugify():
    assert slugify("Hello World!") == "hello-world"
    assert slugify("  Foo__Bar  ") == "foo__bar"


def test_chunked():
    assert chunked([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert chunked([], 3) == []


def test_chunked_invalid_size():
    try:
        chunked([1, 2], 0)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")
