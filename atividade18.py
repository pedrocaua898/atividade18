# Crie um dicionário chamado notas com as chaves: Matemática, Português, História. 
# Atribua valores (notas) e exiba a média.


notas = {
    "matemática": float(input("Digite sua nota de matemática: ")),
    "português": float(input("Digite sua nota de português: " )),
   "história": float(input("Digite sua nota de história: "))
}

média = notas["matemática"] + notas["português"] + notas["história"] / 3

print("Suas notas de matemática, português e história são, respectivamente:", notas)
print("A média de suas três notas é:", média)