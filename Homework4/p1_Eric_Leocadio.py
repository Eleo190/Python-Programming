#PROBLEM 1
class RndSeq:
    def __init__(self, x0, n):
        self.x = x0
        self.n = n
        self.m = 2**32
        self.a = 22695477
        self.c = 1
        self.count = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.n >= 0 and self.count < self.n:
            self.count += 1
            self.x = (self.a*self.x + self.c)%self.m
            return self.x
        elif self.n >= 0 and self.count >= self.n:
            raise StopIteration
        elif self.n < 0:
            self.x = (self.a*self.x + self.c)%self.m
            return self.x

def rnd_gen(x0, n):
    count = 0
    x = x0
    while count < n:
        x = (22695477*x + 1)%(2**32)
        yield x
        count +=1

def main():
    print("___CLASS___")
    seq = RndSeq(2, 10)
    print([i for i in seq])
    print("___FUNCTION___")
    print([i for i in rnd_gen(2, 10)])
    print("ERIC LEOCADIO Z23712790")

if __name__ == "__main__":
    main()