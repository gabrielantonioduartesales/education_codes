
exec = input("Deseja iniciar a calculadora? ")
historico = []
if exec == "sim":
    while exec == "sim":
        print("Iniciando a calculadora! ")
        num01 = float(input(""))
        op = input(f"{num01} ")
        num02 = float(input(f"{num01} {op} "))
        print(num01, op, num02)
        r = " = "

        match op:
            case "+":
                resultado = num01 + num02
            case "-":
                resultado = num01 - num02
            case "/":
                resultado = num01 / num02
            case "*":
                resultado = num01 * num02
        
        print(num01, op, num02, r, resultado)
        historico.extend([num01, op, num02, r, resultado])
        print(historico)
        exec = input("Deseja realizar outra operação? ")

        

print("programa encerrado! ")