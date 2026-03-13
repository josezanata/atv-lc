precos_produtos = [45.67, 12.90, 89.99, 5.50, 120.40]

def verificar_estoque(lista_precos):
    print("--- Sistema de Análise de Inventário ---")
    
    total_valor = sum(lista_precos)
    
    total_arredondado = round(total_valor, 2)
    
    print(f"O valor total bruto em estoque é: R$ {total_arredondado}")

    if total_arredondado > 200:
        print("Status: Estoque de alto valor. Requer seguro adicional.")
    else:
        print("Status: Estoque dentro do limite padrão.")

verificar_estoque(precos_produtos)