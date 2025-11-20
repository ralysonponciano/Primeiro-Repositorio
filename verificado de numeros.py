'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''


print ("Verificador De Numeros Positivos e Negativos")
print ("============================================")
nome = input ("Digite Seu Nome ")
numero = float (input("Digite um Numero "))

if numero < 0 :
    print (f"{nome} o numero {numero} que você digitou é negativo")
elif numero == 0:
    print (f"{nome} o numero {numero} que você digitou é nulo")
else :

    print (f"{nome} o numero {numero} que você digitou é positivo ")
print ("Obrigado por usa esse Programa")   