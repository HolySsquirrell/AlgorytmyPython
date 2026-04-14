class Node: 
    def __init__(self,k):
        self.key = k
        self.next = None

class LinkedListOneWay:
    def __init__(self):
        self.head = None
    def Insert(self,k):
        x = Node(k)
        x.next = self.head
        self.head = x
    def Printel(self):
        x = self.head
        if x == None:
            print(None)
        else:
            while x != None:
                print(x.key)
                x = x.next
    def len(self):
        x = self.head
        lenght = 0
        if x == None:
            return lenght
        else:
            while x != None:
                lenght += 1
                x = x.next
        return lenght

tablica1 = [
    "jak", "I", "jego", "że", "on", "było", "dla", "na", "są", "zespół",
    "oni", "być", "w", "jeden"
]

tablica2 = [
    "odnaleźć", "głowa", "stać", "własna", "strona", "powinna", "kraj", "znaleziono",
    "odpowiedź", "szkoła", "rosnąć", "badanie", "jeszcze", "uczyć się", "roślin", "okładka",
    "jedzenie", "słońce", "cztery", "między", "stan", "zachować", "oko", "nigdy", "ostatnia",
    "niech"
]


tablica3 = [
    "jak", "I", "jego", "że", "on", "było", "dla", "na", "są", "zespół",
    "oni", "być", "w", "jeden", "mieć", "tego", "z", "przez", "gorący", "słowo",
    "ale", "co", "niektóre", "jest", "to", "ty", "lub", "miał", "kilka", "stopa",
    "do", "i", "ciągnąć", "w", "my", "puszka", "na zewnątrz", "inne", "były", "który",
    "zrobić", "ich", "czas", "jeśli", "będzie", "jak", "powiedział", "próba", "każda", "powiedzieć",
    "nie", "zestaw", "trzy", "chcą", "powietrze", "dobrze", "również", "grać", "mały", "koniec",
    "wkładać", "Strona główna", "czytaj", "ręka", "port", "duży", "zaklęcie", "dodać", "nawet", "ziemia",
    "tutaj", "musi", "duży", "wysoki", "takie", "śledzić", "akt", "dlaczego", "zapytaj", "mężczyźni",
    "zmiana", "poszedł", "światła", "rodzaj", "z", "potrzeba", "dom", "obraz", "spróbuj", "nas",
    "ponownie", "zwierząt", "punkt", "matka", "świat", "blisko", "budować", "własny", "ziemia", "ojciec",
    "dowolny", "nowy", "praca", "część", "wziąć", "dostać", "miejsce", "wykonane", "żyć", "gdzie",
    "później", "z powrotem", "mało", "tylko", "okrągły", "mężczyzna", "rok", "spokojnie", "pokaż", "każdy",
    "dobry", "mnie","ktoś"
]

sciezka_do_pliku = 'AAAA.txt'


with open(sciezka_do_pliku, 'r', encoding='utf-8') as plik:
    linie = plik.readlines()

tablica4 = [linia.strip() for linia in linie]

m = [7,13,57,1000]

def h1(slowo,m): 
    index = 0
    for letter in slowo:
        index += ord(letter)
    index = index**2
    return int(index % m)
# tą funkcje wybrałem, ponieważ aby słowa znalazły sie 
# na tych samych pozycjach ich index przed potęgą musi byc
# równy sobie lub wartości index różną od siebie o m*k dla k in R

def h2(slowo,m):
    index = 0
    for letter in slowo:
        index += (ord(letter)**2)/len(slowo)
    return int(index % m)
# wybrałem tą funkcje ponieważ, aby słowa znalazły się na tym samym miejscu,
# musiałyby być mieć taką samą długość słowa oraz sume ord liter
# lub wartości index różną od siebie o m*k dla k in R

#Wybrałem te dwie funkcje hashujące aby porównać pomiędzy mniej i bardziej skomplikowaną funkcją

def createTable(m):
    return [LinkedListOneWay() for _ in range(m)]

def Hash1(array,m):
    table = createTable(m)
    for slowo in array:
        index = h1(slowo,m)
        table[index].Insert(slowo)
    return table

def Hash2(array,m):
    table = createTable(m)
    for slowo in array:
        index = h2(slowo,m)
        table[index].Insert(slowo)
    return table

def Empty(array):
    empty = 0
    for list in array:
        if list.head == None:
            empty += 1
    return empty

def Hashing1(array,m):
    table = Hash1(array,m)
    print("Ilość pustych tablic:",Empty(table))
    maximum = 0
    for lista in table:
        if lista.len() >= maximum:
            maximum = lista.len()
    print("Maksymalna długość listy wynosi",maximum)
    average = 0
    for lista in table:
        average += lista.len()
    average = average/(len(table)-Empty(table))
    print("Śrenia długość nie pustych tablic wynosi",average)

def Hashing2(array,m):
    table = Hash2(array,m)
    print("Ilość pustych tablic:",Empty(table))
    maximum = 0
    for lista in table:
        if lista.len() >= maximum:
            maximum = lista.len()
    print("Maksymalna długość listy wynosi",maximum)
    average = 0
    for lista in table:
        average += lista.len()
    average = average/(len(table)-Empty(table))
    print("Średnia długość nie pustych tablic wynosi",average)

print("Dla m = 7, i dla h1:")
Hashing1(tablica1,7)
print("\n")
#Ilość pustych tablic: 3
#Maksymalna długość listy wynosi 5
#Śrenia długość nie pustych tablic wynosi 3.5


print("Dla m = 7, i dla h2:")
Hashing2(tablica1,7)
print("\n")
#Ilość pustych tablic: 2
#Maksymalna długość listy wynosi 7 
#Średnia długość nie pustych tablic wynosi 2.8

print("Dla m = 13, i dla h1:")
Hashing1(tablica2,13)
print("\n")
#Ilość pustych tablic: 6
#Maksymalna długość listy wynosi 7
#Śrenia długość nie pustych tablic wynosi 3.7142857142857144

print("Dla m = 13, i dla h2:")
Hashing2(tablica2,13)
print("\n")
#Ilość pustych tablic: 1
#Maksymalna długość listy wynosi 5
#Średnia długość nie pustych tablic wynosi 2.1666666666666665

print("Dla m = 57, i dla h1:")
Hashing1(tablica3,57)
print("\n")
#Ilość pustych tablic: 38
#Maksymalna długość listy wynosi 13
#Śrenia długość nie pustych tablic wynosi 6.473684210526316

print("Dla m = 57, i dla h2:")
Hashing2(tablica3,57)
#Ilość pustych tablic: 4
#Maksymalna długość listy wynosi 6
#Średnia długość nie pustych tablic wynosi 2.3207547169811322

print("Dla m = 1000, i dla h1:")
Hashing1(tablica4,1000)
#Dla m = 1000, i dla h1:
#Ilość pustych tablic: 841
#Maksymalna długość listy wynosi 77
#Śrenia długość nie pustych tablic wynosi 12.578616352201259

print("Dla m = 1000, i dla h2:")
Hashing2(tablica4,1000)
#Dla m = 1000, i dla h2:
#Ilość pustych tablic: 159
#Maksymalna długość listy wynosi 12
#Średnia długość nie pustych tablic wynosi 2.3781212841854935

# Wnioski: Funkcja h2 zaskoczyła mnie, minimalna ilość pustych tablic,
# niska maksymalna długość(oprócz dla m = 7, gdzie najdłuższa lista ma połowe elementów) 
# oraz średnia długość poniżej 3
# Natomiast funkcja h1 była bardzo rozczarowująca pod każdym względem
# duża ilość pustych tablic(szczególnie dla m = 57),
# maksymalna długość była na wysokim poziomie dla każdej tablicy
# oraz średnia długość była powyżej 3 we wszystkich próbach
# 
# Z tego wynika, że im bardziej skomplikowana jest funckja tym większa szansa na równomierne rozłożenie elementów i lepsze hashowanie 