import random, time, os

text = "Reality is loading..."
glitches = ['%', '/', '\\', ':', ',', '\'', '"', '_']

def glitchify(t):
    return ''.join(ch + random.choice(glitches + ['']) for ch in t)

for i in range(30):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(glitchify(text))
    time.sleep(0.1)

print("\nReality loaded successfully.")

input()