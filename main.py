meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "ROFL":"una respuesta a una broma",
            "SHEESH":"ligera desaprobacion",
            "CREEPY":"aterador, siniestro",
            "AGGRO":"ponerse agresivo/enojado"
            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ").upper()

print(word)

if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print(meme_dict[word])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("Error, No se ha encontrado la palabra que pusiste :/")
