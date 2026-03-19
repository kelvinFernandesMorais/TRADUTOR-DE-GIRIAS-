meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "VDD": "abreviação da palavra verdade",
            "BISCOITAR": "postar algo apenas para chamar a atenção",
            "HATER": "pessoa que está constantemente criticando os outros"
            }
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("por favor tente novamente, talvez tenha escrito errado ou não temos no nosso banco de dados ")
