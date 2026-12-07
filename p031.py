
#%%
import numpy as np

coins = [200, 100, 50, 20, 10, 5, 2, 1]
maxes = [1, 2, 4, 10, 20, 40, 100, 200]

acceptable = set()

#%%

for i in range(200//coins[0] + 1):
    for j in range((200 - i * coins[0]) // coins[1] + 1):
        for k in range((200 - i * coins[0] - j * coins[1]) //coins[2] + 1):
            for l in range((200 - i * coins[0] - j * coins[1] - k * coins[2]) // coins[3] + 1):
                for m in range((200 - i * coins[0] - j * coins[1] - k * coins[2] - l * coins[3]) // coins[4] + 1):
                    for n in range((200 - i * coins[0] - j * coins[1] - k * coins[2] - l * coins[3] - m * coins[4]) // coins[5] + 1):
                        for o in range((200 - i * coins[0] - j * coins[1] - k * coins[2] - l * coins[3] - m * coins[4] - n * coins[5]) // coins[6] + 1):
                            for p in range((200 - i * coins[0] - j * coins[1] - k * coins[2] - l * coins[3] - m * coins[4] - n * coins[5] - o * coins[6]) // coins[7] + 1):
                                combo = tuple([i, j, k, l, m, n, o, p])
                                if np.array(combo) @ np.array(coins) == 200:
                                    acceptable.add(combo)
print(len(acceptable))
# %%
