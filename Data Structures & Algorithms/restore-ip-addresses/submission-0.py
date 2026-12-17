class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        n = len(s)
        if n < 4 or n > 12:
            return []

        res: list[str] = []

        def is_valid(part: str) -> bool:
            if not part or (len(part) > 1 and part[0] == "0"):
                return False
            return int(part) <= 255

        def backtrack(start: int, parts: list[str]) -> None:
            if len(parts) == 4:
                if start == n:
                    res.append(".".join(parts))
                return

            remaining_segments = 4 - len(parts)
            remaining_chars = n - start

            if remaining_chars < remaining_segments or remaining_chars > remaining_segments * 3:
                return

            for length in range(1, 4):
                if start + length > n:
                    break
                segment = s[start : start + length]
                if is_valid(segment):
                    parts.append(segment)
                    backtrack(start + length, parts)
                    parts.pop()

        backtrack(0, [])
        return res