# Esercizio: Pulizia Descrizioni Prodotti HTML con Regex

## Contesto
Stai sviluppando un sistema di importazione dati per un e-commerce. Le descrizioni dei prodotti provengono da diverse fonti e contengono markup HTML, entità HTML e caratteri speciali che devono essere rimossi per ottenere testo pulito da visualizzare in modo uniforme.

## Dati di Input

Ecco un esempio di descrizione prodotto da pulire:

```python
product_description = """
<div class="long-description">
    <p><strong>Amazing</strong> and&amp; creative  sample description of  a \
    product&trade; with <em>5-star***** reviews!!!</em></p>
</div>
"""
```

## Obiettivo
Scrivi una funzione `clean_product_description()` che pulisce il testo in **4 passi sequenziali** usando espressioni regolari:

### Passo 1: Rimuovere i Tag HTML
Rimuovi tutti i tag HTML (es. `<div>`, `<p>`, `<strong>`, `<em>`, ecc.).

**Risultato atteso dopo il Passo 1:**
```
Amazing and&amp; creative  sample description of  a     product&trade; with 5-star***** reviews!!!
```

### Passo 2: Rimuovere le Entità HTML
Rimuovi le entità HTML (es. `&amp;`, `&trade;`, `&nbsp;`, ecc.).

**Risultato atteso dopo il Passo 2:**
```
Amazing and creative  sample description of  a     product with 5-star***** reviews!!!
```

### Passo 3: Rimuovere Caratteri Speciali
Rimuovi tutti i caratteri speciali, mantenendo solo:
- Lettere (a-z, A-Z)
- Numeri (0-9)
- Spazi
- Punteggiatura di base: `. , ! ? -`

**Risultato atteso dopo il Passo 3:**
```
Amazing and creative  sample description of  a     product with 5-star reviews!!!
```

### Passo 4: Normalizzare gli Spazi Bianchi
Converti sequenze multiple di spazi (inclusi tab, newline, ecc.) in un singolo spazio e rimuovi gli spazi all'inizio e alla fine.

**Risultato finale:**
```
Amazing and creative sample description of a product with 5-star reviews!!!
```

## Requisiti Tecnici

- Usa il modulo `re` per tutte le operazioni
- Usa `re.sub()` per le sostituzioni
- Stampa il risultato dopo ogni passo per verificare la progressione
- La funzione deve restituire il testo pulito finale

## Pattern Regex Suggeriti

1. **Tag HTML**: `<[^>]+>` (apri parentesi angolare + qualsiasi cosa tranne > + chiudi parentesi angolare)
2. **Entità HTML**: `&[a-zA-Z]+;` (& + lettere + punto e virgola)
3. **Caratteri speciali**: `[^\w\s.,!?-]` (tutto tranne word characters, spazi e punteggiatura base)
4. **Spazi multipli**: `\s+` (uno o più whitespace characters)

## Suggerimenti

- Usa `.strip()` alla fine per rimuovere spazi iniziali/finali
- L'ordine delle operazioni è importante!
- Testa la funzione con il testo fornito
- Aggiungi print statements per vedere l'evoluzione del testo

---

**Buon lavoro! 🧹**
