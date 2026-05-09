
def main():


    integrante1 = "Andres"
    integrante2 = "Pepe"
    integrante3 = "Leonardo"

    print(integrante1[1].upper() + "." + integrante1[-2:])
    print(integrante2[1].upper() + "." + integrante2[-2:])
    print(integrante3[1].upper() + "." + integrante3[-2:])

    new_text = f"{integrante1[1].upper()}.{integrante1[-2:]}_{integrante2[1].upper()}.{integrante2[-2:]}_{integrante3[1].upper()}.{integrante3[-2:]}"

    print(new_text)

if __name__ == "__main__" :
    main() 