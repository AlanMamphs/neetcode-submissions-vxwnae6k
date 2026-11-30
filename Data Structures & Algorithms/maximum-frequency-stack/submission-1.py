class FreqStack:

    def __init__(self):
        self.counts = defaultdict(int)
        self.most_frequent = 0
        self.stacks = defaultdict(list)

    def push(self, val: int) -> None:
        self.counts[val] += 1
        if self.counts[val] > self.most_frequent:
            self.most_frequent = self.counts[val]
        self.stacks[self.counts[val]].append(val)

    def pop(self) -> int:
        res = self.stacks[self.most_frequent].pop()
        self.counts[res] -= 1
        if not self.stacks[self.most_frequent]:
            self.most_frequent -= 1
        return res


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()