print('welcome My Restorent')
print('PLAIN DOSA:30 \n EDLI:40 \n BANS:30 \n MASAL DOSA:80\n')
menu={
  'PLAIN DOSA':30, 
  'EDLI':40,  
  'BANS':30,
  'MASAL DOSA':80
}
bill=0
order=input('Enter Your Item').lower().strip()
if order in menu:
  bill+=menu[order]
  print(f"your{order} id orderd succefully")
else:
  print(f'your item {order} is not avalable')
another=input('Orderd anything else(yes/No):').lower().strip()
if another=='yes':
  order2=input('Whatr  do you want').lower().strip()
  if order2 in menu:
    bill+=menu[order2]
  else:
    print(f'your {order2} item is not avalable')
else:
  print('Thank you')
print(f'thank  your order succeful and your bill:{bill}')