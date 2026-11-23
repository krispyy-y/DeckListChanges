def getNumAndName(splitLine):
    num = int(splitLine[0])
    name = ''

    for i in range(1,len(splitLine)):
        name += splitLine[i] + ' '

    for i in range(len(name)):
        if name[i] == '(':
            name = name[:i - 1]
            break

    return num, name.strip()

def buildCollectionOfCards(filepath):
    collection = set()

    with open(filepath) as file:
        for line in file:

            line = line.strip().split()
            if len(line) < 1: continue
            num, name = getNumAndName(line)

            collection.add((num, name))
    return collection

def printCollection(collection):
    for card in collection:
        print(str(card[0]) + 'x ', card[1], sep='')
    return

def get_intersection(setA, setB):
    intersection = set()
    for val in setA:
        if val in setA and val in setB:
            intersection.add(val)
    return intersection

def get_union(setA, setB):
    unionSet = set()
    for i in setA:
        unionSet.add(i)

    for i in setB:
        unionSet.add(i)

    return unionSet

def get_difference(setA, setB):
    for i in setB:
        if i in setA:
            setA.remove(i)

def getChanges(before, after):
    allCards = get_union(before, after)
    removedCards = set()
    addedCards = set()

    for card in allCards:
        removed = card in before and card not in after 
        added = (card in after and card not in before)
        if removed:
            # print(card)
            removedCards.add(card)

        if added:
            addedCards.add(card)

    return removedCards, addedCards

def formatCard(card):
    return f'{card[0]}x {card[1]}'

def printResults(removed, added):

    print(f'Removed: {len(removed)}' + ' ' * 35 + f'Added: {len(added)}') #Header
    headerLen = len(f'Removed: {len(removed)}' + ' ' * 35)

    sizeOfBiggest = max([len(removed), len(added)])

    for i in range(sizeOfBiggest):
        removedCards = list(removed)
        addedCards = list(added)

        removedCards.sort(key=sortKeyCards)
        addedCards.sort(key=sortKeyCards)

        if i < len(removed):
            rCardFormatted = formatCard(removedCards[i])
        else:
            rCardFormatted = ''

        if i < len(added):
            aCardFormatted = formatCard(addedCards[i])
        else:
            aCardFormatted = ''

        extra = headerLen - len(rCardFormatted)

        print(rCardFormatted + ' '*extra + aCardFormatted)

def countCards(collection):
    sum = 0
    for card in collection:
        sum += card[0]
    return sum

def sortKeyCards(card):
    return card[1]

def main():
    beforePath = "before.txt"
    afterPath = "after.txt"

    beforeDeck = buildCollectionOfCards(beforePath)
    afterDeck = buildCollectionOfCards(afterPath)

    removed, added = getChanges(beforeDeck, afterDeck)

    numCardsBefore = countCards(beforeDeck)
    numCardsAfter = countCards(afterDeck)

    print(f'Num cards before: {numCardsBefore}' + ' ' * (28 - len(str(numCardsBefore))) + f'Num cards after: {numCardsAfter}')
    print()
    printResults(removed, added)
    #printCollection(added)

if __name__  == "__main__": main()
