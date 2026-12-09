import random, time
while True:
    print(" ".join(str(random.randint(0,99999)) for _ in range(15)))
    time.sleep(0.2)
