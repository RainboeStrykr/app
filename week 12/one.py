import threading
import time
import random

# Shared scoreboard
scoreboard = {"Player1": 0, "Player2": 0}
lock = threading.Lock()

def update_score(player):
    for _ in range(5):
        points = random.randint(1, 10)
        with lock:  # Critical section protected by Lock
            scoreboard[player] += points
            print(f"{player} scored {points}, Total: {scoreboard[player]}")
        time.sleep(0.2)

# Creating threads
t1 = threading.Thread(target=update_score, args=("Player1",))
t2 = threading.Thread(target=update_score, args=("Player2",))

t1.start()
t2.start()
t1.join()
t2.join()

print("\nFinal Scoreboard:", scoreboard)
