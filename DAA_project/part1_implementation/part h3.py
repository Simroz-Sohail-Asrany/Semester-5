import random

calls = 0

def read_n():
    while True:
        try:
            n = int(input("Enter number of cards n (at least 10): "))
            if n >= 10:
                return n
        except ValueError:
            pass
        print("n must be a whole number >= 10")


def equivalent(card1, card2):     
    global calls
    calls += 1
    return card1 == card2  


def majority(cards):
    n = len(cards)
    if n == 1:
        return cards[0]
    mid = n // 2
    for candidate in (majority(cards[:mid]), majority(cards[mid:])):
        if candidate is not None:
            count = sum(1 for c in cards if equivalent(c, candidate))
            if count > n / 2:
                return candidate
    return None


n = read_n()
accounts = max(2, n // 3)
cards = [random.randint(1, accounts) for _ in range(n)]
if random.random() < 0.5:                     
    cards = [7 if random.random() < 0.6 else c for c in cards]

winner = majority(cards)
print("Account numbers (hidden from algorithm):", cards)
if winner is None:
    print("Answer: NO set of more than n/2 equivalent cards")
else:
    print("Answer: YES, more than n/2 cards are equivalent (account", winner, ")")
print("Equivalence tester used", calls, "times")
print("Brute force check:", "YES" if any(cards.count(c) > n / 2 for c in set(cards)) else "NO")