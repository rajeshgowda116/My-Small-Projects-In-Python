import random
import string
def generate_password(length=12):
  char=string.ascii_letters+string.digits+string.punctuation
  password=''.join(random.choice(char) for _ in range(length))
  return password
print('PASSWORD GENERATER')
try:
  length=int(input('Enter password length \n'))
  passwords=generate_password(length)
  print(f'your secret passaword is {passwords}')
except ValueError:
  print('please enter valid number')

