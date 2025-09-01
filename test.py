import random

words = ["雲", "風", "火", "星星", "大海", "山峰", "雨", "夢"]
actions = ["跳舞", "沉睡", "閃爍", "低語", "奔跑", "歌唱"]

subject = random.choice(words)
action = random.choice(actions)

print(f"{subject}正在{action}。")
