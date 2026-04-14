from timeit import default_timer as timer
def wczytanie(sciezka):
    with open(sciezka, 'r') as plik:
        return [linia.strip() for linia in plik.readlines() if linia.strip()]

class Element:
    def __init__(self, nazwisko):
        self.nazwisko = nazwisko
        self.ilosc = len(nazwisko)

class TablicaHash:
    def __init__(self,size):
        self.size = size
        self.tablica = [None for _ in range(size)]
    def hashowanie(self,nazwisko):
        index = 0
        for letter in nazwisko:
            index += (ord(letter)**2)/len(nazwisko)
        return int(index % self.size)
    def proba(self,nazwisko, i):
        return (self.hashowanie(nazwisko) + i * 2 + (i**2) * 3) % self.size
    def WSTAW(self,nazwisko):
        for i in range(self.size):
            index = self.proba(nazwisko, i)
            if self.tablica[index] is None or self.tablica[index] == "DEL":
                self.tablica[index] = Element(nazwisko)
                return True
        return False
    def SZUKAJ(self, nazwisko):
        for i in range(self.size):
            index = self.proba(nazwisko, i)
            if self.tablica[index] == "DEL":
                return "DEL", i + 1
            elif self.tablica[index] is None:
                return None, i + 1
            elif self.tablica[index].nazwisko == nazwisko:
                return self.tablica[index], i + 1
        return None, self.size
    def Delete(self,nazwisko):
        for i in range(self.size):
            index = self.proba(nazwisko, i)
            if self.tablica[index] is None:
                print("Takiej wartości nie ma na tablicy")
                return
            elif self.tablica[index].nazwisko == nazwisko:
                self.tablica[index] = "DEL"
                return
        return False
    def DRUK(self):
        for i, obiekt in enumerate(self.tablica):
            if obiekt == "DEL":
                print(f"[{i}] DEL")
            elif obiekt is None:
                print(f"[{i}] PUSTE")
            else:
                print(f"[{i}] {obiekt.nazwisko}")


def testHasha(nazwiska,size,wypelnienie,ilosc1,usun_index,wypisanie):#ilosc czyli ile szukamy ostatnich nazwisk
    print(f"\nTest: m = {size}, wypełnienie = {wypelnienie * 100}%")
    tabela  = TablicaHash(size)
    n = int(size * wypelnienie)
    dane = []
    start = timer()
    for i in range(ilosc1):
        nazwisko = nazwiska[i]
        tabela.WSTAW(nazwisko)
        dane.append(nazwisko)
    tabela.Delete(nazwiska[usun_index])
    stop = timer()
    Pomiar = stop - start
    print(f"Czas na wypelnienie tablicy: {Pomiar}s\n")
    if size < 30:
        tabela.DRUK()
    print("#############################################")
    for i in range(n-ilosc1):
        nazwisko = nazwiska[i + ilosc1]
        tabela.WSTAW(nazwisko)
        dane.append(nazwisko)
    tabela.Delete(nazwiska[14])
    if size < 30:
        tabela.DRUK()
    print("\nOstatnie 20 wyszukań i liczba prób")
    for nazwisko in dane[-wypisanie:]:
        wynik, proby = tabela.SZUKAJ(nazwisko)
        print(f"[{nazwisko}]")
        if wynik == "DEL":
            print(f"Nie znaleziono, wartość została usunięta, liczba prób: {proby}\n")
        elif wynik:
            print(f"Znaleziono po {proby} próbach\n")
        else:
            print(f"Nie znaleziono, liczba prób: {proby}\n")

nazwiska = wczytanie("AAAA.txt")
##################################
#bez druku
#testHasha(nazwiska, 5000, 0.4, 20)  
#testHasha(nazwiska, 5000, 0.8, 20)
##################################
# z drukiem
testHasha(nazwiska, 25, 0.4, 5, 3, 20) 
testHasha(nazwiska, 25, 0.8, 5, 3, 20) 

