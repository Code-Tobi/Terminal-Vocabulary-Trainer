import os

original_vocab = [] # Die Wörter originalen Sprache
translation_vocab = [] # Die Übersetzung der Wörter

def user_option():
    """Fragt den Benutzer was er machen möchte"""

    # Auswahlmöglichkeiten anzeigen
    print("\nDeine Auswahlmöglichkeiten: ")
    print("(1) Vokabelliste anzeigen")
    print("(2) Vokabel hinzufügen")
    print("(3) Vokabel löschen")
    print("(4) Vobabeltest starten")

    # Auswahl des Benutzers abfragen
    while True:
        try:
            option = int(input("Gib deine Auswahl als Zahl ein: "))
            if option >= 1 and option <= 4:
                return option
            else: 
                print("Fehler! Ungültige Eingabe")
        except ValueError:
            print("Fehler! Ungültige Eingabe")


def show_vocabulary():
    """Zeigt die Vokabel Liste an"""

    if not original_vocab: # Falls keine Vokabeln forhanden sind
        print("Keine To-Dos")
    else: # Vokabeln anzeigen
        for count, (original, translation) in enumerate(zip(original_vocab, translation_vocab), start=1): 
            print(f"({count}) {original} - {translation}")

    # Vokabel Liste verstecken
    input("Drücke Enter zum Beenden und die Liste zu verstecken")
    os.system('cls')

def add_vocabulary():
    """Fügt eine neue Vokabel hinzu"""

    original_vocab.append(input("Gib das Wort der originalen Sprache ein: "))
    translation_vocab.append(input("Gib die Übersetzung ein: "))

def delete_vocabulary():
    """Löscht eine Vokabel"""

    # Benutzer abfragen welche Vokabel gelöscht werden soll
    while True:
        try:
            vocab_index = int(input("Gib die Position (Zahl) der Vokabel ein, die du löschen möchtest: "))
            break
        except ValueError:
            print("Fehler! Ungültige eingabe")
    
    # Vokabel  löschen
    try:
        original_vocab.pop(vocab_index - 1)
        translation_vocab.pop(vocab_index - 1)
    except IndexError:
        print("Fehler! Diese Vokabel ist nicht vorhanden")            
    
def test():
    mistakes = 0 # Zählt die Fehler

    for i in range(len(original_vocab)):
        # Die Eingabe des Benutzers abfragen und überprüfen
        if input(f"Wie lautet die Übersetzung von {original_vocab[i]}: ") == translation_vocab[i]: 
            print("Richtig!")
        else:
            print(f"Falsch! Richtig wäre {translation_vocab[i]}")
            mistakes += 1
        

    input("Drücke Enter zum Beenden")
    
    print("Vokabeltest abgeschlossen")
    print(f"Du hast {mistakes} Fehler gehabt")

if __name__ == "__main__":
    print("--- Vocabeltrainer ---")

    while True:
        match(user_option()): 
            case 1: # Vokabeln anzeigen
                show_vocabulary()
            case 2: # Vokabel hinzufügen
                add_vocabulary()
            case 3: # Vokabel löschen
                delete_vocabulary()
            case _: # Vokabeltest
                test()

        os.system('cls') # Alles löschen und somit das Terminal aufräumen