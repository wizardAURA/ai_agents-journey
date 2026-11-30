suits = ["hearts", "diamonds", "clubs", "spades"]
rank = ["a", "2", "3", "4", "5", "6", "7", "8", "9", "10", "j", "q", "k"]
value = 10
suits.append("snakes")
print(f"your rank is:{rank} of {suits[0]}")
for suit in suits:
    for r in rank:
        print([f"{r} of {suit}"])