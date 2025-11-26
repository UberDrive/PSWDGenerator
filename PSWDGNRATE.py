# Generatore di password con la specifica della lunghezza
# genera una password casuale con l'uso di lettere, numeri e simboli.
import random
import string


def get_length(prompt):
    """Richiede all'utente una lunghezza intera.

    Restituisce un intero >=4 oppure 0 se l'utente vuole annullare.
    """
    while True:
        s = input(prompt)
        try:
            n = int(s)
        except ValueError:
            print("Input non valido. Inserisci un numero intero (0 per annullare).")
            continue

        if n == 0:
            return 0
        if n < 4:
            print("Inserisci un numero intero >= 4 (0 per annullare).")
            continue
        return n


def generate_password(length):
    """Genera una password di lunghezza `length` contenente minuscole, maiuscole, cifre e simboli."""
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    # Ensure the password has at least one character from each pool
    password = [random.choice(lowercase), random.choice(uppercase), random.choice(digits), random.choice(symbols)]

    # Fill the rest of the password length with a mix of all character types
    if length > 4:
        all_characters = lowercase + uppercase + digits + symbols
        password += random.choices(all_characters, k=length - 4)

    # Shuffle the resulting password list to avoid predictable patterns
    random.shuffle(password)

    # Join the list into a string and return
    return ''.join(password)


def main():
    while True:
        length = get_length("Enter the desired password length (>=4, 0 per uscire): ")
        if length == 0:
            print("Generazione password annullata. Uscita.")
            break

        pwd = generate_password(length)
        print("Generated Password:", pwd)

        again = input("Generare un'altra password? (s/n): ").strip().lower()
        if again not in ('s', 'si', 'y', 'yes'):
            break


if __name__ == '__main__':
    main()