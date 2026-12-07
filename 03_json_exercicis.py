###
# EXERCICIS - JSON
# Fes servir json i fitxers temporals amb codificació UTF-8.
###

import json
from pathlib import Path
from tempfile import TemporaryDirectory
# Exercici 1 - Bàsic - Configuració d'un dispositiu
# Implementa desar_configuracio(ruta, configuracio) i llegir_configuracio(ruta)
# amb json.dump i json.load. Fes servir ensure_ascii=False per als accents.
# El diccionari següent s'ha de recuperar igual, incloent-hi True com a bool.
# Cas límit, {} es recupera com {}.
configuracio = {"dispositiu": "Estació UAB", "actiu": True, "periode_s": 5}

def desar_configuracio(ruta, configuracio):
    with open(ruta, "w", encoding= "UTF-8") as f:
        json.dump(configuracio, f, ensure_ascii = False, indent = 2)

def llegir_configuracio(ruta):
    with open(ruta, "r", encoding= "UTF-8") as f:
        return json.load(f)

# Exercici 2 - Bàsic - Mitjana d'un històric
# Implementa mitjana_historic(ruta). El JSON conté una llista de diccionaris
# vàlids amb sensor, valor i unitat, tots de temperatura i amb valors finits.
# Retorna la mitjana dels camps valor. Amb aquestes lectures s'espera 21.0.
# Amb [] s'espera None. Prepara el fitxer amb json.dump abans de llegir-lo.
historic = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T1", "valor": 22.0, "unitat": "°C"},
]

def mitjana_historic(ruta):
    suma = 0
    with open(ruta, "r", encoding= "UTF-8", newline="") as f:
        dades = json.load(f)
        if len(dades) == 0:
            return None
        for lecture in dades:
            suma += lecture["valor"]
    return suma/len(dades)
    

# Exercici 3 - Intermedi - Detectar JSON malmès
# Implementa carregar_o_informar(ruta). Retorna les dades si json.load té èxit.
# Si el fitxer falta, imprimeix "Fitxer absent" i retorna None.
# Si el JSON és invàlid, imprimeix "JSON invàlid" i retorna None.
# Casos de prova, fitxer absent, text '{"actiu":' i text '{"actiu": true}'.
# L'últim cas retorna {"actiu": True}. Un JSON null retorna None sense avís.
text_incomplet = '{"actiu":'
def carregar_o_informar(ruta):
    try:
        with open(ruta, encoding="UTF-8", newline="") as f:
            return json.load(f)
    except FileNotFoundError:
        print("fitxer absent")
        return None
    except json.JSONDecodeError:
        print("json invalid")
        return None
        
# Exercici 4 - Repte opcional - Històric de sensors
# Implementa afegir_lectura(ruta, lectura). Si el fitxer falta, parteix de [].
# Si existeix, recupera la llista, afegeix-hi la lectura i desa-la de nou.
# Precondició, fitxer existent amb una llista JSON vàlida i lectures vàlides.
# Després de dues crides, el fitxer ha de contenir aquestes dues lectures
# en el mateix ordre. La tercera crida amb la primera lectura ha d'afegir-la
# de nou. Conserva l'històric anterior. json.JSONDecodeError s'ha de propagar.
# Aquest exercici s'executa en un únic procés i sense escriptors simultanis.
lectures_noves = [
    {"sensor": "H1", "valor": 45.0, "unitat": "%"},
    {"sensor": "H1", "valor": 46.0, "unitat": "%"},
]
def afegir_lectura(ruta, lectura):
    try:
        with open(ruta, "r", encoding="UTF-8", newline="") as f:
            dades = json.load(f)
    except FileNotFoundError:
        dades = []
    dades.append(lectura)

    with open(ruta, "w", encoding= "UTF-8", newline="") as f:
        json.dump(dades, f, ensure_ascii=False, indent=2)
    
    


def main():
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "archivo.json"
        #1
        desar_configuracio(ruta, configuracio)
        print(llegir_configuracio(ruta))
        #2
        desar_configuracio(ruta, historic)
        print(mitjana_historic(ruta))
        #3
        with open(ruta, "w", encoding="UTF-8") as f:
            f.write('{"actiu":')
        print(carregar_o_informar(ruta))

        with open(ruta, "w", encoding="UTF-8") as f:
            f.write('{"actiu": true}')
        print(carregar_o_informar(ruta))
        #4
        ruta2 = Path(carpeta) / "archivo2.json"
        afegir_lectura(ruta2, lectures_noves[0])
        print(llegir_configuracio(ruta2))

if __name__ == "__main__":
    main()