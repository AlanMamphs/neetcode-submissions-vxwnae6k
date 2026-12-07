class TimeMap:

    def __init__(self):
        self.data = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        timestamps = self.data[key]

        l = 0
        r = len(timestamps) - 1
        res = ''
        while l <= r:
            m = l + (r - l) // 2
            if timestamps[m][0] == timestamp:
                return timestamps[m][1]
            
            if timestamps[m][0] < timestamp:
                res = timestamps[m][1]
                l = m + 1
            else:
                r = m - 1
        return res