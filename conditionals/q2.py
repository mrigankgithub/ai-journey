# x = input('Greetings:').lower().split(' ')
# if not x:
#     print("$100")
# elif x[0].startswith("hello"):
#     print("$0")
# elif x[0][0] == "h":
#     print("$20")
# else:
#     print("$100")

greetings = input('Greetings:').strip().lower()
if greetings.startswith('hello'):
    print('$0')
elif greetings.startswith('h'):
    print('$20')
else: print('$100')

    