from solution import Solution


def test_valid():
    solution = Solution()
    assert solution.isValid("()") is True


def test_multiple():
    solution = Solution()
    assert solution.isValid("()[]{}") is True


def test_invalid():
    solution = Solution()
    assert solution.isValid("(]") is False


def test_wrong_order():
    solution = Solution()
    assert solution.isValid("([)]") is False


def test_nested():
    solution = Solution()
    assert solution.isValid("{[]}") is True


def test_empty():
    solution = Solution()
    assert solution.isValid("") is True


if __name__ == "__main__":
    test_valid()
    test_multiple()
    test_invalid()
    test_wrong_order()
    test_nested()
    test_empty()

    print("All tests passed!")
