import re


def solve_problem(title: str, description: str, sample_input=None, language='python'):
    """Very small heuristic solver for common simple patterns.
    Returns dict with keys: 'solution' (str) and 'solved' (bool).
    Extend this function with more patterns as needed.
    """
    text = (title or '') + ' ' + (description or '')
    t = text.lower()

    # Reverse string
    if 'reverse' in t and 'string' in t:
        code = (
            "def reverse_string(s):\n"
            "    return s[::-1]\n"
        )
        return {'solution': code, 'solved': True}

    # Sum of array/list
    if ('sum' in t and 'array' in t) or 'sum of array' in t or 'sum of list' in t:
        code = (
            "def sum_array(arr):\n"
            "    return sum(arr)\n"
        )
        return {'solution': code, 'solved': True}

    # Two Sum
    if 'two sum' in t or ('two' in t and 'sum' in t and 'array' in t):
        code = (
            "def two_sum(nums, target):\n"
            "    seen = {}\n"
            "    for i, n in enumerate(nums):\n"
            "        if target - n in seen:\n"
            "            return [seen[target - n], i]\n"
            "        seen[n] = i\n"
            "    return []\n"
        )
        return {'solution': code, 'solved': True}

    return {'solution': 'No automatic solution available yet. Please add solver patterns.', 'solved': False}
