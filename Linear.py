import random

#list comprehension
nlist = [random.randrange(1, 100) for x in range(1000)]
found = False

#search term
sTerm = int(input('Enter a search term: '))

#each data element is visited in the list
for a in range(0 ,len(nlist)):

    if (sTerm == nlist[a]):

        found = True

if(found == True):
    print('Found data item')
else:
    print('Not found data item')