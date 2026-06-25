# Fei-Food - Sistema de Pedidos e Cardápio

O Fei-Food é uma aplicação de console desenvolvida em Python que simula o funcionamento de um sistema de entregas e pedidos de alimentos. O programa conta com controle de acesso de usuários, visualização de cardápio dinâmico, gerenciamento de carrinho de compras e um módulo de avaliações com persistência de dados em arquivos de texto locais.

Este projeto foi desenvolvido como parte da avaliação acadêmica do primeiro semestre da disciplina de Desenvolvimento de Algoritmos.

---

## Recursos do Sistema

### Gestão de Acesso
* Criar Conta: Permite o registro de novos usuários salvando as credenciais no banco de dados local.
* Fazer Login: Valida o nome de usuário e a senha fornecidos, garantindo o acesso individualizado ao sistema.

### Operações do Aplicativo
* Registrar Novo Pedido: Abre a interface do carrinho de compras, onde o cliente pode:
  * Incluir múltiplos itens consultando o catálogo.
  * Remover itens específicos inseridos por engano.
  * Visualizar o carrinho com a soma total dos valores em tempo real.
  * Confirmar e finalizar a compra.
* Ver Cardápio: Lista todos os pratos e produtos cadastrados, acompanhados de seus respectivos códigos e preços.
* Avaliar Pedido Anterior: Permite que usuários que já finalizaram ao menos um pedido registrem uma nota de 1 a 5 e um comentário sobre a experiência.
* Informação dos Alimentos: Exibe o histórico de avaliações e opiniões deixadas pelos clientes da plataforma.

---

## Tecnologia e Funcionamento

O projeto foi estruturado utilizando conceitos introdutórios e fundamentais de programação em Python:
* Estruturas de Dados: Uso de dicionários para mapeamento de menus estáticos e do cardápio, além de listas para a manipulação dos itens do carrinho.
* Persistência de Dados: Leitura e escrita automatizada em arquivos locais através do gerenciador de contexto `with open`, utilizando codificação UTF-8 para suporte a caracteres acentuados.
* Tratamento de Arquivos: Processamento de strings via métodos como `strip` e `split` para interpretar dados delimitados por vírgulas e pontos e vírgulas.

---

## Estrutura de Arquivos de Dados

O fluxo de dados da aplicação depende de quatro arquivos de texto que atuam como tabelas do sistema:
* cardapio.txt: Contém a lista de produtos disponíveis no formato `codigo,nome,preco`.
* usuarios.txt: Registra os dados de login dos clientes cadastrados no formato `usuario,senha`.
* pedidos.txt: Guarda o histórico de compras associando o nome do cliente aos itens pedidos.
* avaliacoes.txt: Armazena o feedback enviado no formato `usuario,nota,comentario`.

---

## Como Executar o Programa

Para rodar a aplicação, é necessário ter o Python 3 instalado no computador.

1. Baixe os arquivos do projeto e certifique-se de que o arquivo `cardapio.txt` esteja na mesma pasta que o script principal.
2. Crie o arquivo `cardapio.txt` com alguns itens iniciais caso ele ainda não exista, seguindo o padrão de exemplo:
   ```text
   1,Hambúrguer,25
   2,Batata Frita,12
   3,Refrigerante,6
