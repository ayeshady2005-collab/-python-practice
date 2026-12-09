from collections import defaultdict


class Solution:

  def matchReplacement(
      self, s: str, sub: str, mappings: list[list[str]]
  ) -> bool:
    # Build a lookup table for O(1) replacement checks
    allowed = defaultdict(set)
    for old_char, new_char in mappings:
      allowed[old_char].add(new_char)

    n, m = len(s), len(sub)

    # Try every possible starting index in s
    for i in range(n - m + 1):
      match = True
      for j in range(m):
        # Check if characters are identical or if a valid mapping exists
        if s[i + j] != sub[j] and s[i + j] not in allowed[sub[j]]:
          match = False
          break
      if match:
        return True

    return False