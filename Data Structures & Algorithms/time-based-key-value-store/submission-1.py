from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.hash_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hash_map[key].append((timestamp, value))

        

    def get(self, key: str, timestamp: int) -> str:
        lst = self.hash_map.get(key, [])

        l, r = 0, len(lst) - 1

        res = ""

        while l <= r:

            m = (l + r) // 2


            if lst[m][0] <= timestamp:
                res = lst[m][1]
                l = m + 1
            else:
                r = m - 1


        return res


        

        

        
        
