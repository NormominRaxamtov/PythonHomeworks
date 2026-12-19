


# Questions:
# 2. continue skips the rest of the current iteration and goes to the next loop step; break exits the whole loop immediately.
# 3. for loops are used for sequences or a known range; while loops run as long as a condition stays true.
# 4. A nested for loop is a for loop inside another for loop, example:
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end=" ")
    print()




# 1
list1 = [1, 1, 2, 3, 4, 2]
list2 = [1, 3, 4, 5]

res = []
for x in list1:
    if x not in list2:
        res.append(x)
for x in list2:
    if x not in list1:
        res.append(x)
print(res)


# 2
n = int(input())
for i in range(1, n):
    print(i * i)


# 3
txt = input()
vowels = "aeiouAEIOU"
out = []
count = 0
i = 0
used = set()

while i < len(txt):
    ch = txt[i]
    out.append(ch)
    count += 1
    if count == 3 and i != len(txt) - 1:
        if ch in vowels or i in used:
            if i + 1 < len(txt):
                out.append(txt[i + 1])
                used.add(i + 1)
                i += 1
        if i != len(txt) - 1:
            out.append("_")
            used.add(i)
        count = 0
    i += 1

print("".join(out))


# 4
import random

while True:
    secret = random.randint(1, 100)
    tries = 10
    won = False

    while tries > 0:
        guess = int(input())
        tries -= 1
        if guess > secret:
            print("Too high!")
        elif guess < secret:
            print("Too low!")
        else:
            print("You guessed it right!")
            won = True
            break

    if not won:
        ans = input("You lost. Want to play again? ").strip()
        if ans in ("Y", "YES", "y", "yes", "ok"):
            continue
    break


# 5
pw = input()
if len(pw) < 8:
    print("Password is too short.")
elif not any(c.isupper() for c in pw):
    print("Password must contain an uppercase letter.")
else:
    print("Password is strong.")


# 6
for num in range(2, 101):
    is_prime = True
    for d in range(2, num):
        if num % d == 0:
            is_prime = False
            break
    if is_prime:
        print(num)


# bonus
import random

choices = ["rock", "paper", "scissors"]
p_score = 0
c_score = 0

while p_score < 5 and c_score < 5:
    player = input("rock, paper, or scissors: ").strip().lower()
    if player not in choices:
        continue
    comp = random.choice(choices)
    print(comp)

    if player == comp:
        print("tie")
    elif (
        (player == "rock" and comp == "scissors")
        or (player == "paper" and comp == "rock")
        or (player == "scissors" and comp == "paper")
    ):
        p_score += 1
        print("player wins")
    else:
        c_score += 1
        print("computer wins")

    print(p_score, c_score)