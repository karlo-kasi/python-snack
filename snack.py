#Scrivi una funzione area_rettangolo(base, altezza) che ritorni l’area
#Chiedi all’utente base e altezza, poi stampa l’area
#Obiettivo: funzioni + input + return


import random

def area_rettangolo(base, altezza):
    area = base * altezza
    return print(f"Calcolo area: {area}")

area_rettangolo(int(input("Base: ")), int(input("Altezza: ")))


#Chiedi all’utente un numero e stampa il suo quadrato.

#Genera un numero casuale tra 1 e 50 e chiedi all’utente di indovinarlo (finché non ci riesce).


print("Indovina il numero!!")
numeroutente = int(input("Inserisci il numero: "))
numerorandom = random.randint(1, 50)

while numeroutente != numerorandom:
    if numeroutente == numerorandom:
        print("Hai indovinato!")  
    else:
        numerorandom = random.randint(1, 50)
        print(f"Il numero era {numerorandom}.")
        numeroutente = int(input("Riprova: "))


#Scrivi un programma che conta quante vocali ci sono in una stringa inserita dall’utente.

vocali = "aeiou"

parolautente = input("Scrivi una parola: ")
count = 0

for lettera in parolautente:
    for vocale in vocali:
        if lettera.lower() == vocale.lower():
            count += 1
    
print(f"Vocali trovate: {count}")


#Chiedi una parola e controlla se è un palindromo (uguale da sinistra a destra e viceversa).

parola = input("Scrivi una parola: ")

parola_inversa = "".join(list(reversed(parola)))

if parola.lower() == parola_inversa.lower():
    print("La parola è palindroma")
else:
    print("La parola non è palindroma")
    

#Stampa la tabellina di un numero scelto dall’utente (da 1 a 10).

numero_per_tabellina = int(input("Scrivi una numero: "))

for i in range(1,11):
    risultato = numero_per_tabellina * i
    print(f"{numero_per_tabellina} * {i} = {risultato}")


#Chiedi all’utente una frase e stampa quante parole contiene.

frase_utente = input("Scrivi una frase: ")

parole = frase_utente.split()

numero_parole = len(parole)
    
print(numero_parole)


#Stampa i primi 15 numeri della sequenza di Fibonacci.

risultato_sequenza = 0

for i in range(15):
    fibonaci = risultato_sequenza + i 
    print(fibonaci)


#Dato un elenco di numeri, trova il massimo e il minimo senza usare max() e min().

lista_numeri = [50, 10, 90, 30, 20]
numero_max = lista_numeri[0]
numero_min = lista_numeri[0]

for i in range(len(lista_numeri)):
    if lista_numeri[i] > numero_max:
        numero_max = lista_numeri[i]
    if lista_numeri[i] < numero_min:
        numero_min = lista_numeri[i]

print(f"Numero Max: {numero_max}, Numero Min: {numero_min}")

#Inverti una lista (es. [1,2,3,4] → [4,3,2,1]).

lista_numeri2 = [50, 10, 90, 30, 20]

print(lista_numeri2[::-1])


#Crea una mini-calcolatrice: chiedi due numeri e poi chiedi all’utente quale operazione fare (+ - * /) e mostra il risultato.    