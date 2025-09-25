class Restorent:
  def __init__(self):
    self.li=[]
    self.bill=0
    self.menu={
      'dosa':30,
      'bans':30,
      'edli':40,
      'masal dosa':80,
      'tea':10
    }
  def menu1(self):
    print("Welcome My Restorent")
    print('dosa:30\n bans:30\n edli:40\n masal dosa:80 \ntea:10')
  def select(self):
    
    while True:
      item=input('Enter your order\n').lower().strip()
      if item in self.menu:
        self.bill+=self.menu[item]
        print(f'your {item} is odered succefully')
        self.li.append(item)
      else:
        print(f'you odered {item} is not avalable')
      sec=input('if you want ant thing more(yes/no)\n').lower().strip()
      if sec=='no':
        print('thank you')
        break
      
        
  
  def bill1(self):
    print(f'you orderd item is')
    for i in(self.li):
      print(i)
    print(f'your bill is{self.bill}')
    print('your order is avalable in 10 minnute ')

R=Restorent()
R.menu1()
R.select()
R.bill1()
