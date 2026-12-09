class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mapping_dict = {}
        for old, new in mappings:
            if old not in mapping_dict:
                mapping_dict[old] = set()
            mapping_dict[old].add(new)
        for i in range(len(s) - len(sub) + 1):
            match = True
            for j in range(len(sub)):
                s_char = s[i + j]
                sub_char = sub[j]
                if sub_char == s_char:
                    continue
                elif sub_char in mapping_dict and s_char in mapping_dict[sub_char]:
                    continue
                else:
                    match = False
                    break
            if match:
                return True
        return False