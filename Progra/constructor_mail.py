def mail():
    nom = input("Quin es el teu nom? ").lower()
    cognom = input("Quin es el teu cognom? ").lower()
    domini = input("Quin es el teu domini? ").lower()
    return nom + cognom + "@" + domini
print(mail())
