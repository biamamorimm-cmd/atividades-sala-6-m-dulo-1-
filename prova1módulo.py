nome= input ('Nome do paciente:')
peso= float (input ('Peso do paciente em quilogramas:'))
altura= float (input('Altura do paciente em metros:'))

imc= peso/(altura*altura)
print ('Seu IMC equivale a:',imc)

# > maior
# < menor

if peso <18.5:
    print (f'O paciente {nome} está abaixo do peso',imc)
elif peso >=18.5 and peso <=24.9:
    print (f'O paciente {nome} está com o peso adequado',imc)
elif peso >=25.0 and peso <=29.9:
    print (f'O paciente {nome} está com sobrepeso',imc)
elif peso >=30.0 and peso <=34.9:
    print (f'O paciente {nome} possui obesidade grau 1',imc)
elif peso >=35.0 and peso <=39.9:
    print (f'O paciente {nome} possui obesidade grau 2',imc)    
else:
    print (f'O paciente {nome} possui obesidade grau 3',imc)        





