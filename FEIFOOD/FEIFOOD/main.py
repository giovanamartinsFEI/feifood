
import os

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


# --- funções do sistema ---

def ler_cardapio():
    itens_cardapio = {}
    with open("cardapio.txt", "r", encoding="utf-8") as arq_cardapio:
        for linha in arq_cardapio:
            linha = linha.strip()
            if not linha:
                continue
            parts = linha.split(",")
            if len(parts) != 3:
                # pula linhas malformadas
                continue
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
                print("_código não encontrado no cardápio._")

        elif opcao_selecionada == 2:
            if carrinho_compras == []:
                print()
                print("_carrinho vazio. nada para remover._")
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
                    print(f"_item '{item_removido_nome}' foi tirado do carrinho._")
                else:
                    print()
                    print("_número de item inválido._")

        elif opcao_selecionada == 3:
            if carrinho_compras == []:
                print()
                print("_o carrinho está vazio._")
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
                print("_impossível finalizar. o carrinho está vazio._")
            else:
                with open("pedidos.txt", "a", encoding="utf-8") as arq_pedidos:
                    # construir string de itens manualmente em vez de usar join
                    itens_formatados_str = ""
                    for idx, itm in enumerate(carrinho_compras):
                        if idx > 0:
                            itens_formatados_str += ";"
                        itens_formatados_str += itm
                    arq_pedidos.write(f"{usuario_atual},{itens_formatados_str}\n") 
                print()
                print("_pedido enviado com sucesso! retornando ao menu._")
                break 

        elif opcao_selecionada == 0:
            print()
            print("_pedido cancelado. retornando ao menu principal._")
            break 
        
        else:
            print()
            print("_erro! opção desconhecida. tente novamente._")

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
        print("_você precisa ter finalizado um pedido para poder avaliar._")
        return
    
    print()
    print(f"_certo, {usuario_atual}, vamos registrar sua opinião!_")

    nota_avaliacao = 0
    while nota_avaliacao < 1 or nota_avaliacao > 5:
        nota_avaliacao_str = input("dê uma nota de 1 a 5: ")
        nota_avaliacao = int(nota_avaliacao_str)
        if (1 <= nota_avaliacao <= 5) == False: 
            print()
            print("_nota inválida. apenas números de 1 a 5._")
    
    comentario_avaliacao = input("deixe um comentário (opcional): ")
    if comentario_avaliacao == "":
        comentario_avaliacao = "n/a"
    
    with open("avaliacoes.txt", "a", encoding="utf-8") as arq_avaliacoes:
        arq_avaliacoes.write(f"{usuario_atual},{nota_avaliacao},{comentario_avaliacao}\n")
    print()
    print("_avaliação enviada. obrigado!_")

# mostra todas as avaliações salvas
def ver_avaliacoes():
    print()
    print("informação dos alimentos")
    with open("avaliacoes.txt", "r", encoding="utf-8") as arq_avaliacoes:
        linhas_lidas = arq_avaliacoes.readlines()
        
        if not linhas_lidas:
            print("_nenhuma avaliação registrada por enquanto._")
            return
        
        for linha_avaliacao in linhas_lidas:
            nome_usr, nota_usr, comentario_usr = linha_avaliacao.strip().split(",", 2)
            print()
            print(f"cliente: {nome_usr}")
            print(f"nota: {nota_usr}/5")
            print(f"comentário: {comentario_usr}")

def cadastrar():
    with open("usuarios.txt", "a", encoding="utf-8") as arq_usuarios:
        print()
        print("criar nova conta")
        novo_nome_usuario = input("\ndigite um nome de usuário: ")
        nova_senha_usuario = input("digite uma senha: ")
        arq_usuarios.write(f"{novo_nome_usuario},{nova_senha_usuario}\n")
        print()
        print("_conta criada com sucesso!_")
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
                    print("_login efetuado. carregando..._")
                    return nome_usr 
                else:
                    print(f"senha incorreta")
                
                print()
                print("_número de tentativas excedido. tente novamente mais tarde._")
                print()
                return None 
        
        if usuario_encontrado == False:
            print()
            print("_usuário não localizado no sistema._")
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
            print("_opção inválida! tente de novo._")

def ver_menu_app(nome_usuario): 
    print()
    print(f"_olá, {nome_usuario}! o que deseja fazer?_")
    
    while True:
        for codigo, texto in menu_app.items(): 
            print(f"{codigo} - {texto}")
        
        opcao_selecionada = int(input("\nescolha uma opção: "))
        if opcao_selecionada in menu_app: 
            return opcao_selecionada
        else:
            print()
            print("_erro! opção inválida. digite um número do menu._")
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
            ver_avaliacoes()
            input("\n_pressione enter para voltar ao menu..._")
        elif opcao_menu == 0:
            print()
            print("_desconectando... voltando à tela inicial._")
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

# --- execução ---
main()