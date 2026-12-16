def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    ss, st = sorted(s.lower()), sorted(t.lower())

    nums = [0] * 26

    for i in ss:
        nums[ord(i) - ord("a")] += 1

    for i in st:
        nums[ord(i) - ord("a")] -= 1

    return not any(nums)


s = "racecar"
t = "carrace"

isAnagram(s, t)
