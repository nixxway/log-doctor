import pytest

from rag import cosine


def test_cosine_same_vector_is_one():
    assert cosine([1, 2, 3], [1, 2, 3]) == pytest.approx(1.0)


def test_cosine_known_example():
    assert cosine([3, 1], [2, 4]) == pytest.approx(0.707, abs=0.001)


def test_cosine_perpendicular_is_zero():
    assert cosine([1, 0], [0, 1]) == pytest.approx(0)
