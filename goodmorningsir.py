# import time
# timestamp = time.strftime("%H:%M:%S") # this will give you the current time in hours, minutes and seconds
# timestamp = int(time.strftime("%H"))

# name = input("what is your name: ")
# name = name.capitalize()

# if timestamp >= 20 or timestamp<4:
#     print("good night", name, "its", timestamp, "in the clock")
# elif timestamp >= 4 and timestamp <12 :
#     print("good morning", name, "its", timestamp, "in the clock")
# elif timestamp >= 12 and timestamp <16 :
#     print("good afternoon", name, "its", timestamp, "in the clock")
# elif timestamp >= 16 and timestamp <20 :
#     print("good evening", name, "its", timestamp, "in the clock")

   
   
import time

timestamp = int(time.strftime("%H"))

name = input("what is your name: ")
name = name.capitalize()

if timestamp >= 20 or timestamp < 4:
    print("good night", name, "it's", timestamp, "in the clock")

elif timestamp >= 4 and timestamp < 12:
    print("good morning", name, "it's", timestamp, "in the clock")

elif timestamp >= 12 and timestamp < 16:
    print("good afternoon", name, "it's", timestamp, "in the clock")

elif timestamp >= 16 and timestamp < 20:
    print("good evening", name, "it's", timestamp, "in the clock")
    

import time
t=time.strftime('%H,%M,%S')
print (t)
t1=time.strftime('%H')
print(t1)
