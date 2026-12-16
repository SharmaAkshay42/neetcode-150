# LC - 49
from collections import defaultdict
from typing import *


def groupAnagrams(strs: List[str]) -> List[List[str]]:
    map = defaultdict(list)

    for w in strs:
        ct = [0] * 26
        for c in w:
            ct[ord(c) - ord("a")] += 1
        map[tuple(ct)].append(w)

    return list(map.values())


def main():
    s1 = ["act", "pots", "tops", "cat", "stop", "hat"]
    s2 = ["x"]
    print(groupAnagrams(s1))
    print(groupAnagrams(s2))


main()
