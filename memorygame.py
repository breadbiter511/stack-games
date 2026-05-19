import random

items = ["*","£","#","@","!"]
stack = []
for i in range(5):
    item = random.choice(items)
    stack.append(item)
print("memorize this stack : ",stack)
print("start geussing which items should be removed from the stack.")
while stack:# while stack means until the time we have items in the stack
    geuss = input("geuss which item should be removed")
    if geuss == stack[-1]:
        print("correct answer")
        stack.pop()
    else:
        print("wrong asnswer, game over.")
        break
if not stack:#means we have deleted all the items from the stack so the stack is empty
    print("well done, you have won the game. All items have been deleted!")