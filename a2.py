amount=int(input('Enter amount:'))
n100=amount//100
n50=(amount%100)//50
n10=(amount%100)%50//10
print('Note of 100$:',n100)
print('Note of 50$:',n50)
print('Note of 10$:',n10)