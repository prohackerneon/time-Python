import time

current_time = time.strftime('%H:%M:%S')
hour = int(time.strftime('%H'))

print(current_time)

if hour > 0 and hour < 12:
    print("Good morning")
elif hour >= 12 and hour < 17:
    print("Good afternoon")
else:
    print("Good evening")

      