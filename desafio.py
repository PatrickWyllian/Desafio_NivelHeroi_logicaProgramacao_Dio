nome = input ("Qual é o seu nome de Herói? ")
xp = float(input ("Digite seu xp: "))

Ferro = 'Ferro'
Bronze = 'Bronze'
Prata = 'Prata'
Ouro = 'Ouro'
Platina = 'Platina'
Ascendente = 'Ascendente'
Imortal = 'Imortal'
Radiante = 'Radiante'

while True:

    if xp < 1000:
        print(f'O Herói de nome {nome} está no nível de {Ferro}')
        break
    if xp >= 1000 and xp <= 2000:
        print(f'O Herói de nome {nome} está no nível de {Bronze}')
        break
    if xp > 2000 and xp <= 5000:
        print(f'O Herói de nome {nome} está no nível de {Prata}')
        break
    if xp > 5000 and xp <= 7000:
        print(f'O Herói de nome {nome} está no nível de {Ouro}')
        break

    elif xp > 7000 and xp <= 8000:
        print(f'O Herói de nome {nome} está no nível de {Platina}')
        break

    elif xp > 8000 and xp <= 9000:
        print(f'O Herói de nome {nome} está no nível de {Ascendente}')
        break

    elif xp > 9000 and xp <= 10000:
        print(f'O Herói de nome {nome} está no nível de {Imortal}')
        break

    else:
        xp >= 10001
        print(f'O Herói de nome {nome} está no nível de {Radiante}')
        break
    

    
        
