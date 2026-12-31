# Seconds to hh:mm:ss

secs = int(input("Please enter the number of seconds you want to convert to hh:mm:ss = "))

h = secs // 3600
m = (secs % 3600) // 60
s = secs % 60

print(f"The total format hh:mm:ss for {secs} seconds = {h}:{m}:{s}")