

menu_login = {
    1: "fazer login",
    2: "criar conta",
    0: "encerrar"
    
}

menu_app = {
    1: "registrar novo pedido",
    2: "ver cardápio",
    3: "avaliar pedido anterior",
    4: "informação dos alimentos",
    0: "sair da conta"
}

menu_carrinho = {
    1: "incluir item",
    2: "excluir item",
    3: "mostrar carrinho atual",
    4: "confirmar pedido",
    0: "desistir do pedido"
}


def ler_cardapio():
    itens_cardapio = {}
    with open("cardapio.txt", "r", encoding="utf-8") as arq_cardapio:
        for linha in arq_cardapio:
            linha = linha.strip()
            parts = linha.split(",")
            codigo, nome, preco = parts
            codigo_int = int(codigo)
            preco_int = int(preco)
            itens_cardapio[codigo_int] = (nome, preco_int)
    return itens_cardapio

def ver_cardapio():
    itens_cardapio = ler_cardapio() 
    print()
    print("cardápio fei-food")
    
    for codigo, (nome_item, preco_item) in itens_cardapio.items():
        print(f"{codigo}. {nome_item} - r${preco_item}")

def novo_pedido(usuario_atual): 
    itens_cardapio = ler_cardapio() 
    
    carrinho_compras = [] 
    print()
    print("novo pedido")
    
    while True:
        print()
        print("opções do pedido:")
        for codigo, texto in menu_carrinho.items(): 
            print(f"{codigo} - {texto}")
        
        opcao_selecionada = int(input("\nescolha uma opção: "))
        
        if opcao_selecionada == 1: 
            ver_cardapio()
            item_selecionado = int(input("\ndigite o código do item para adicionar: "))

            if item_selecionado in itens_cardapio:
                nome_item, preco_item = itens_cardapio[item_selecionado]
                carrinho_compras.append(f"{nome_item};{preco_item}")
                print(f"_item '{nome_item}' adicionado ao carrinho!_")
            else:
                print()
                print("código não encontrado no cardápio.")

        elif opcao_selecionada == 2:
            if carrinho_compras == []:
                print()
                print("carrinho vazio. nada para remover.")
            else:
                print()
                print("itens no seu carrinho:")
                for i in range(len(carrinho_compras)):
                    nome_item, preco_item = carrinho_compras[i].split(';')
                    print(f"{i + 1}. {nome_item} (r${preco_item})")
                
                item_para_remover = int(input("\ndigite o número do item a remover: "))
                if 1 <= item_para_remover <= len(carrinho_compras):
                    item_removido_dados = carrinho_compras.pop(item_para_remover - 1) 
                    item_removido_nome = item_removido_dados.split(';')[0]
                    print()
                    print(f"item '{item_removido_nome}' foi tirado do carrinho.")
                else:
                    print()
                    print("número de item inválido.")

        elif opcao_selecionada == 3:
            if carrinho_compras == []:
                print()
                print("o carrinho está vazio.")
            else:
                print()
                print("seu carrinho atual:")
                total = 0
                for i in range(len(carrinho_compras)):
                    nome_item, preco_item = carrinho_compras[i].split(';')
                    print(f"{i + 1}. {nome_item} (r${preco_item})")
                    total += int(preco_item)
                print(f"total: r${total}")

        elif opcao_selecionada == 4:
            if carrinho_compras == []:
                print()
                print("impossível finalizar. o carrinho está vazio.")
            else:
                with open("pedidos.txt", "a", encoding="utf-8") as arq_pedidos:
                    itens_formatados_str = ";".join(carrinho_compras) 
                    arq_pedidos.write(f"{usuario_atual},{itens_formatados_str}\n") 
                print()
                print("pedido enviado com sucesso! retornando ao menu.")
                break 

        elif opcao_selecionada == 0:
            print()
            print("pedido cancelado. retornando ao menu principal.")
            break 
        
        else:
            print()
            print("erro! opção desconhecida. tente novamente.")

def avaliar_pedido(usuario_atual): 
    possui_pedido_anterior = False
    
    with open("pedidos.txt", "r", encoding="utf-8") as arq_pedidos:
        arq_pedidos.seek(0)
        for linha_pedido in arq_pedidos:
            dados_linha = linha_pedido.strip().split(",")
            if dados_linha and dados_linha[0].lower() == usuario_atual.lower():
                possui_pedido_anterior = True
                break

    if possui_pedido_anterior == False:
        print()
        print("você precisa ter finalizado um pedido para poder avaliar.")
        return
    
    print()
    print(f"certo, {usuario_atual}, vamos registrar sua opinião!")

    nota_avaliacao = 0
    while nota_avaliacao < 1 or nota_avaliacao > 5:
        nota_avaliacao_str = input("dê uma nota de 1 a 5: ")
        nota_avaliacao = int(nota_avaliacao_str)
        if (1 <= nota_avaliacao <= 5) == False: 
            print()
            print("nota inválida. apenas números de 1 a 5.")
    
    comentario_avaliacao = input("deixe um comentário (opcional): ")
    if comentario_avaliacao == "":
        comentario_avaliacao = "n/a"
    
    with open("avaliacoes.txt", "a", encoding="utf-8") as arq_avaliacoes:
        arq_avaliacoes.write(f"{usuario_atual},{nota_avaliacao},{comentario_avaliacao}\n")
    print()
    print("avaliação enviada. obrigado!")


def ler_itens():
    itens_info = {}
    print()
    print("informação dos alimentos")
    with open("info.txt", "r", encoding="utf-8") as arq_infoAlimento:
        for linha in arq_infoAlimento:
            linha = linha.strip()
            parts = linha.split(",")
            codigoint, nome, descricao = parts
            codigoint = int(codigoint)
            itens_info[codigoint] = (nome, descricao)
    return itens_info

def ver_info():
    itens_info = ler_itens() 
    print()
    print("cardápio fei-food")
    for codigo, (nome_item, descricao) in itens_info.items():
        print(f"{codigo}. {nome_item} - {descricao}")

def cadastrar():
    with open("usuarios.txt", "a", encoding="utf-8") as arq_usuarios:
        print()
        print("criar nova conta")
        novo_nome_usuario = input("\ndigite um nome de usuário: ")
        nova_senha_usuario = input("digite uma senha: ")
        arq_usuarios.write(f"{novo_nome_usuario},{nova_senha_usuario}\n")
        print()
        print("conta criada com sucesso!")
        print()

def login():
    usuario_encontrado = False
    print()
    print("fazer login")
    nome_login = input("nome de usuário: ")

    with open("usuarios.txt", "r", encoding="utf-8") as arq_usuarios:
        conteudo_arquivo = arq_usuarios.readlines()
        for linha_usuario in conteudo_arquivo:
            nome_usr, senha_usr = linha_usuario.strip().split(",")

            if nome_login.lower() == nome_usr.lower():
                usuario_encontrado = True
                senha_login = input("senha: ")
                if senha_login == senha_usr:
                    print()
                    print("login efetuado. carregando...")
                    return nome_usr 
                else:
                    print(f"senha incorreta")
            
                return None 
        
        if usuario_encontrado == False:
            print()
            print("usuário não localizado no sistema.")
            print()
    
    return None 

def ver_tela_login():
    while True:
        print()
        print("selecione uma opção:")
        for codigo, texto in menu_login.items(): 
            print(f"{codigo} - {texto}")
        
        opcao_selecionada = int(input("\ndigite a opção: "))

        if opcao_selecionada == 1:
            usuario_logado = login()
            if usuario_logado: 
                return usuario_logado 
        elif opcao_selecionada == 2:
            cadastrar()
        elif opcao_selecionada == 0:
            return None 
        else:
            print()
            print("opção inválida! tente de novo.")

def ver_menu_app(nome_usuario): 
    print()
    print(f"olá! o que deseja fazer?")
    
    while True:
        for codigo, texto in menu_app.items(): 
            print(f"{codigo} - {texto}")
        
        opcao_selecionada = int(input("\nescolha uma opção: "))
        if opcao_selecionada in menu_app: 
            return opcao_selecionada
        else:
            print()
            print("erro! opção inválida. digite um número do menu.")
            print()

def rodar_app(usuario_atual):
    while True:
        opcao_menu = ver_menu_app(usuario_atual)
        
        if opcao_menu == 1:
            novo_pedido(usuario_atual)
        elif opcao_menu == 2:
            ver_cardapio()
            input("\n_pressione enter para voltar ao menu..._")
        elif opcao_menu == 3:
            avaliar_pedido(usuario_atual)
        elif opcao_menu == 4:
            ler_itens()
            input("\n_pressione enter para voltar ao menu...")
        elif opcao_menu == 0:
            print()
            print("desconectando... voltando à tela inicial.")
            print()
            break 

def main():
    print()
    print("bem-vindo")
    print()
    
    while True: 
        id_usuario_logado = ver_tela_login()
        
        if id_usuario_logado is None:
            print()
            print("encerrando sistema. até logo!")
            break 
        
        rodar_app(id_usuario_logado)

main()