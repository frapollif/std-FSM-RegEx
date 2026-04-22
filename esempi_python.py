#!/usr/bin/env python3
"""
Tutorial Regex - Esempi Python
Per studenti OC Informatica
"""

import re
from datetime import datetime

print("=" * 60)
print("TUTORIAL REGEX - ESEMPI PYTHON")
print("=" * 60)

# =============================================================================
# ESEMPIO 1: VALIDAZIONE EMAIL
# =============================================================================
print("\n--- ESEMPIO 1: Validazione Email ---")

def valida_email(email):
    """Valida un indirizzo email"""
    # Pattern migliorato: non permette punti all'inizio/fine o consecutivi
    # Parte locale: inizia con alfanumerico, può contenere . _ % + - ma non consecutivi
    # Dominio: inizia con alfanumerico, può contenere . - ma non all'inizio/fine
    pattern = r'^[a-zA-Z0-9][a-zA-Z0-9._%+-]*[a-zA-Z0-9]@[a-zA-Z0-9][a-zA-Z0-9.-]*\.[a-zA-Z]{2,}$|^[a-zA-Z0-9]@[a-zA-Z0-9][a-zA-Z0-9.-]*\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Test
emails = [
    "mario.rossi@example.com",      # Valida
    "laura_123@scuola.edu.ch",      # Valida
    "m@example.com",                # Valida (email corta)
    "invalid.email",                # Non valida (no @)
    "test@",                        # Non valida (no dominio)
    "@example.com",                 # Non valida (no parte locale)
    ".test@example.com",            # Non valida (inizia con punto)
    "test.@example.com",            # Non valida (finisce con punto)
    "test..name@example.com",       # Non valida (punti consecutivi)
    ".@a.com",                      # Non valida (solo punto)
]

for email in emails:
    risultato = "✓ VALIDA" if valida_email(email) else "✗ NON VALIDA"
    print(f"{email:30} → {risultato}")

# =============================================================================
# ESEMPIO 2: ESTRAZIONE INFORMAZIONI DA TESTO
# =============================================================================
print("\n--- ESEMPIO 2: Estrazione Dati Studenti ---")

testo_studenti = """
Studente: Mario Rossi, Età: 17, Classe: 4A
Studente: Laura Bianchi, Età: 18, Classe: 4B
Studente: Luca Verdi, Età: 16, Classe: 3A
Studente: Sofia Neri, Età: 17, Classe: 4A
"""

# Pattern con gruppi nominati
pattern = r'Studente: (?P<nome>\w+ \w+), Età: (?P<eta>\d+), Classe: (?P<classe>\w+)'

studenti = []
for match in re.finditer(pattern, testo_studenti):
    studenti.append(match.groupdict())

for studente in studenti:
    print(f"{studente['nome']:20} → {studente['eta']} anni, Classe {studente['classe']}")

# =============================================================================
# ESEMPIO 3: VALIDAZIONE PASSWORD SICURA
# =============================================================================
print("\n--- ESEMPIO 3: Validazione Password ---")

def valida_password(password):
    """
    Password valida deve avere:
    - Almeno 8 caratteri
    - Almeno una lettera maiuscola
    - Almeno una lettera minuscola
    - Almeno un numero
    - Almeno un carattere speciale
    """
    requisiti = {
        'lunghezza': len(password) >= 8,
        'maiuscola': re.search(r'[A-Z]', password) is not None,
        'minuscola': re.search(r'[a-z]', password) is not None,
        'numero': re.search(r'\d', password) is not None,
        'speciale': re.search(r'[!@#$%^&*(),.?":{}|<>]', password) is not None
    }
    
    return all(requisiti.values()), requisiti

# Test password
passwords = [
    "Password123!",
    "weakpass",
    "NOLOWER123!",
    "noupper123!",
    "NoNumber!",
    "NoSpecial123",
    "Short1!"
]

for pwd in passwords:
    valida, req = valida_password(pwd)
    status = "✓ VALIDA" if valida else "✗ NON VALIDA"
    print(f"\n{pwd:20} → {status}")
    
    if not valida:
        problemi = [k for k, v in req.items() if not v]
        print(f"  Problemi: {', '.join(problemi)}")

# =============================================================================
# ESEMPIO 4: PULIZIA E NORMALIZZAZIONE TESTO
# =============================================================================
print("\n--- ESEMPIO 4: Pulizia Testo ---")

def pulisci_testo(testo):
    """Pulisce e normalizza il testo"""
    # Rimuove spazi multipli
    testo = re.sub(r'\s+', ' ', testo)
    
    # Rimuove caratteri speciali (mantiene lettere, numeri, spazi, virgole, punti)
    testo = re.sub(r'[^a-zA-Z0-9\s,.]', '', testo)
    
    # Trim degli spazi
    testo = testo.strip()
    
    return testo

testi_sporchi = [
    "  Hello,   World!!!   ",
    "Troppi    spazi     qui",
    "Caratteri@#$%strani!",
    "   Mix   di   tutto!!!   @#$  "
]

for testo in testi_sporchi:
    pulito = pulisci_testo(testo)
    print(f"Prima:  '{testo}'")
    print(f"Dopo:   '{pulito}'")
    print()

# =============================================================================
# ESEMPIO 5: FORMATTAZIONE NUMERI DI TELEFONO
# =============================================================================
print("\n--- ESEMPIO 5: Formattazione Telefoni ---")

def formatta_telefono(testo):
    """Formatta numeri svizzeri da 0781234567 a 078 123 45 67"""
    pattern = r'0(\d{2})(\d{3})(\d{2})(\d{2})'
    return re.sub(pattern, r'0\1 \2 \3 \4', testo)

testo_telefoni = """
Contattami al 0781234567 oppure al 0791234567.
Il numero fisso è 0912345678.
"""

print("Prima:")
print(testo_telefoni)
print("\nDopo:")
print(formatta_telefono(testo_telefoni))

# =============================================================================
# ESEMPIO 6: PARSING DI LOG FILE
# =============================================================================
print("\n--- ESEMPIO 6: Parsing Log File ---")

log_entries = [
    "2025-11-10 14:30:45 ERROR: Database connection failed",
    "2025-11-10 14:31:12 WARNING: Slow query detected",
    "2025-11-10 14:32:01 INFO: User logged in",
    "2025-11-10 14:33:45 ERROR: File not found"
]

pattern = r'(?P<data>\d{4}-\d{2}-\d{2}) (?P<ora>\d{2}:\d{2}:\d{2}) (?P<livello>\w+): (?P<messaggio>.*)'

print("Analisi log:\n")
for entry in log_entries:
    match = re.match(pattern, entry)
    if match:
        info = match.groupdict()
        print(f"[{info['livello']:7}] {info['ora']} - {info['messaggio']}")

# =============================================================================
# ESEMPIO 7: ESTRAZIONE HASHTAG
# =============================================================================
print("\n--- ESEMPIO 7: Estrazione Hashtag ---")

def estrai_hashtag(testo):
    """Estrae tutti gli hashtag da un testo"""
    pattern = r'#(\w+)'
    return re.findall(pattern, testo)

post = "Imparare le #regex è importante! #programming #python #tutorial"
hashtags = estrai_hashtag(post)

print(f"Post: {post}")
print(f"Hashtag trovati: {', '.join(hashtags)}")

# =============================================================================
# ESEMPIO 8: RICERCA E SOSTITUZIONE AVANZATA
# =============================================================================
print("\n--- ESEMPIO 8: Sostituzione con Funzione ---")

def celsius_a_fahrenheit(match):
    """Converte temperatura da Celsius a Fahrenheit"""
    celsius = float(match.group(1))
    fahrenheit = (celsius * 9/5) + 32
    return f"{fahrenheit:.1f}°F"

testo_temperature = "Oggi fa 20°C, ieri erano 15°C, domani saranno 25°C"

# Sostituisce tutte le temperature
pattern = r'(\d+)°C'
risultato = re.sub(pattern, celsius_a_fahrenheit, testo_temperature)

print(f"Prima:  {testo_temperature}")
print(f"Dopo:   {risultato}")

# =============================================================================
# ESEMPIO 9: VALIDAZIONE DATI SVIZZERI
# =============================================================================
print("\n--- ESEMPIO 9: Validazione Dati Svizzeri ---")

def valida_cap_svizzero(cap):
    """Valida codice postale svizzero (4 cifre)"""
    return re.match(r'^\d{4}$', cap) is not None

def valida_numero_avs(avs):
    """Valida numero AVS: 756.1234.5678.90"""
    return re.match(r'^756\.\d{4}\.\d{4}\.\d{2}$', avs) is not None

# Test
test_data = [
    ("CAP", "6900", valida_cap_svizzero),
    ("CAP", "123", valida_cap_svizzero),
    ("AVS", "756.1234.5678.90", valida_numero_avs),
    ("AVS", "756123456789", valida_numero_avs),
]

for tipo, valore, funzione in test_data:
    valido = "✓" if funzione(valore) else "✗"
    print(f"{tipo} {valore:20} → {valido}")

# =============================================================================
# ESEMPIO 10: CONTEGGIO OCCORRENZE
# =============================================================================
print("\n--- ESEMPIO 10: Conteggio Parole ---")

testo = """
Python è un linguaggio fantastico. Python è usato in molti campi:
web development, data science, automation. Python, Python, Python!
"""

# Conta quante volte appare "Python" (case-insensitive)
occorrenze = re.findall(r'\bPython\b', testo, re.IGNORECASE)
print(f"La parola 'Python' appare {len(occorrenze)} volte")

# Trova tutte le parole
parole = re.findall(r'\b\w+\b', testo.lower())
print(f"Totale parole: {len(parole)}")

# Parole uniche
parole_uniche = set(parole)
print(f"Parole uniche: {len(parole_uniche)}")

# =============================================================================
# ESEMPIO 11: SPLIT AVANZATO
# =============================================================================
print("\n--- ESEMPIO 11: Split con Regex ---")

# Split su multipli separatori
testo_misto = "mela,banana;arancia|pera  kiwi"
frutti = re.split(r'[,;|\s]+', testo_misto)
print(f"Testo: {testo_misto}")
print(f"Frutti: {frutti}")

# =============================================================================
# ESEMPIO 12: VERIFICA FORMATO DATA
# =============================================================================
print("\n--- ESEMPIO 12: Validazione Date ---")

def valida_data(data_str):
    """Valida formato DD/MM/YYYY o DD-MM-YYYY"""
    pattern = r'^(\d{2})[/-](\d{2})[/-](\d{4})$'
    match = re.match(pattern, data_str)
    
    if not match:
        return False, "Formato non valido"
    
    giorno, mese, anno = map(int, match.groups())
    
    # Validazione base
    if not (1 <= giorno <= 31):
        return False, "Giorno non valido"
    if not (1 <= mese <= 12):
        return False, "Mese non valido"
    if not (1900 <= anno <= 2100):
        return False, "Anno non valido"
    
    return True, "Data valida"

date = ["10/11/2025", "32/13/2025", "10-11-2025", "10.11.2025", "2025-11-10"]

for data in date:
    valida, msg = valida_data(data)
    simbolo = "✓" if valida else "✗"
    print(f"{data:15} → {simbolo} {msg}")

print("\n" + "=" * 60)
print("Fine esempi!")
print("=" * 60)
