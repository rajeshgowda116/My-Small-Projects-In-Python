
history_file="history.txt"

def show_history():
  file=open(history_file,'r')
  lines=file.readline()
  if len(lines)==0:
    print('No History') # pyright: ignore[reportUndefinedVariable]
  else:
    for line in lines:
      print(line.strip())
    file.close()
def clear_history():
  file=open(history_file,'w')
  file.close()
  print('History clear')
def save_to_history(equation,result):
  file=open(history_file,'w')
  file.write(equation + "=" + str(result) +'\n')
def calculate(user_input):
  parts=user_input.split()
  if len(parts)!=3:
    print('Invalid input. use format: number operater number(eg:1+2)')
    return
  num1=float(parts[0])
  op=parts[1]
  num2=float(parts[2])
  if op=='+':
    result=num1+num2
  elif op=='-':
    result=num1+num2
  elif op=='*':
    result=num1*num2
  elif op=='/':
    if num2==0:
      print('Cannot be diveded by zero')
      return
    result=num1/num2
  else:
    print('Invalid operator use only +,-,*,/')

  if int(result)==result: # pyright: ignore[reportUndefinedVariable]
    result=int(result)
  print('Result=',result)
  save_to_history(user_input,result)
def main():
  print('-------SIMPLE CALCULATOR-------')
  while True:
    user_input=input('Enter calculation(+,-,*,/,history,clear,exit)\n')
    if user_input=='exit':
      print('Thank you')
    elif user_input=='history':
      show_history()
    elif user_input=='clear':
      clear_history()
    else:
      calculate(user_input)

main()