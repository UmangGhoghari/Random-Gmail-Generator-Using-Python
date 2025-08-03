import random
import string 

random1 = string.ascii_letters + string.digits + "@" + "gmail.com" 
username = ''.join(random.choices(random1,k=10))
gmail = username + "@gmail.com"
print(gmail)
