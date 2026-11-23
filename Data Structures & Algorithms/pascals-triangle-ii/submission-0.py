from math import comb

class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        counts = []
        row = [comb(rowIndex, k) for k in range(rowIndex + 1)]
        return row
