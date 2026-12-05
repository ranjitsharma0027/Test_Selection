import pytest
from Matrix import add_matrices


@pytest.mark.parametrize("a, b, expected", [
    ([[1, 2], [3, 4]], [[5, 6], [7, 8]], [[6, 8], [10, 12]]),
    ([[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [1, 2, 3]], [[8, 10, 12], [5, 7, 9]]),
    ([[5]], [[3]], [[8]]),
    ([[-1, -2], [-3, -4]], [[1, 2], [3, 4]], [[0, 0], [0, 0]]),
    ([[0, 0], [0, 0]], [[0, 0], [0, 0]], [[0, 0], [0, 0]]),
    ([[1.5, 2.5]], [[0.5, 0.5]], [[2.0, 3.0]]),
])
def test_add_matrices(a, b, expected):
    assert add_matrices(a, b) == expected


# def test_add_matrices_does_not_modify_inputs():
#     a = [[1, 2], [3, 4]]
#     b = [[5, 6], [7, 8]]
#     add_matrices(a, b)
#     assert a == [[1, 2], [3, 4]]
#     assert b == [[5, 6], [7, 8]]


# @pytest.mark.parametrize("a, b", [
#     ([[1, 2]], [[1, 2], [3, 4]]),      # different row count
#     ([[1, 2, 3]], [[1, 2]]),           # different column count
#     ([[1, 2], [3]], [[1, 2], [3, 4]]), # ragged matrix
# ])
# def test_add_matrices_dimension_mismatch(a, b):
#     with pytest.raises(ValueError, match="same dimensions"):
#         add_matrices(a, b)


# @pytest.mark.parametrize("a, b", [
#     ([], [[1]]),
#     ([[1]], []),
#     ([], []),
# ])
# def test_add_matrices_empty(a, b):
#     with pytest.raises(ValueError, match="must not be empty"):
#         add_matrices(a, b)


# def test_main_output(capsys):
#     main()
#     output = capsys.readouterr().out
#     assert "[8, 10, 12]" in output
#     assert "[5, 7, 9]" in output
