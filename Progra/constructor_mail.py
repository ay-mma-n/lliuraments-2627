def mail():
    nom = input("Quin es el teu nom? ")
    cognom = input("Quin es el teu cognom? ")
    domini = input("Quin es el teu domini? ")
    return nom + cognom + "@" + domini
print(mail())
