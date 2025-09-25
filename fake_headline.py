import random
subjects=[
  'Rajesh',
  'Virat kohli',
  'Parvati',
  'Monkey group',
  'prime minister',
  'Honnavar cat',
  'Auto riksha driver from honnavar'
]
action=['launches',
        'cancle',
        'dances with',
        'eates',
        'declares war on',
        'orders',
        'celabrate' ]
places_things=[
  'at red fort',
  'honnavar local train',
  'plate of samosa',
  'inside parliment',
  'at ganga gaht',
  'during ipl match',
  'india gate'
]
while True:
  subject=random.choice(subjects)
  actions=random.choice(action)
  place=random.choice(places_things)
  headline=f"BREAKING NEWS: {subject} {actions} {place}"
  print('\n',headline)
  user=input('\n do you want to another headline(yes/no)').lower().strip()
  if user=='no':
    break
  print('Thanks for using the fack news head line generater.')
