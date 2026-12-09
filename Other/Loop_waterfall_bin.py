import random, time
while True:
    print(" ".join(str(random.randint(0,1)) for _ in range(125)))
    time.sleep(0.2)
