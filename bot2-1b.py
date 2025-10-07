def exibir_menu():
    print("\n" + "=" * 50)
    print("Assistente Virtual - Tec Info RDS")
    print("=" * 50)
    print("Digite sua dúvida ou escolha uma opção: ")
    print("📜 'menu' - Ver tópicos disponíveis")
    print("❓ 'ajuda' - Como usar este assistente")
    print("🚪 'sair' - Encerrar atendimento")

def listar_topicos():
    print("📃 Tópicos disponíveis")
    print("✔️ Variáveis e tipos de dados")
    print("✔️ Estruturas condicionais (if/else)")
    print("✔️ Laços e repetição (for/while)")
    print("✔️ Listas e manipulação")
    print("✔️ Funções")
    print("✔️ Importar bibliotecas\n")

def buscar_respostas(pergunta):
    respostas = {
        "variável": {
            "texto": "Variáveis armazenam informações. Em Python, basta atribuir um valor:",
            "exemplo": "nome = 'João'\nidade = 17\naltura = 1.75"
        },
        "if": {
            "texto": "O if serve pra tomar decisões no código. Por exemplo: Se chover, eu levo guarda-chuva.",
            "exemplo": "idade = 18\nif idade >= 18:\n    print('Você é maior de idade!')"
        },
        "else": {
            "texto": "O else é usado quando a condição do if não é verdadeira.",
            "exemplo": "idade = 16\nif idade >= 18:\n    print('Você é maior de idade!')\nelse:\n    print('Você é menor de idade!')"
        },
        "for": {
            "texto": "Pensa no for como um contador. Ele serve pra repetir algo um número determinado de vezes.",
            "exemplo": "for i in range(5):\n    print('Oi!')"
        },
        "while": {
            "texto": "O while repete enquanto a condição for verdadeira.",
            "exemplo": "x = 1\nwhile x <= 5:\n    print(x)\n    x = x + 1"
        },
        "listas": {
            "texto": "Uma lista é tipo uma caixinha onde tu guarda várias coisas juntas (números, textos, misturado, o que quiser).",
            "exemplo": "lista = ['celular', 'carregador', 'fone']\nlista.append('chave')"
        },
        "funções": {
            "texto": "Uma função é tipo um mini programa dentro do teu código. Tu cria ela uma vez e pode usar várias vezes depois.",
            "exemplo": "def dizer_ola():\n    print('Olá')\n\ndizer_ola()"
        },
        "importar bibliotecas": {
            "texto": "Pensa assim: o Python é tipo um celular novo. Ele vem com algumas funções básicas, mas pra fazer umas coisas diferentes (tipo tirar foto com filtro, ver mapa, tocar música...), tu precisa baixar aplicativos. Esses 'aplicativos' no Python são as bibliotecas.",
            "exemplo": "import random\nprint(random.randint(1, 10))"
        }
    }


    chave = pergunta.lower()
    if chave in respostas:
        print("\n" + respostas[chave]["texto"])
        print("\n💡 Exemplo:")
        print(respostas[chave]["exemplo"])
    else:
        print("Desculpe, não encontrei esse tópico. Digite 'menu' para ver as opções.")

while True:
    exibir_menu()
    duvida = input("👉 Digite sua dúvida: ").lower()
    if duvida == "sair":
        print("Encerrando... 👋")
        break
    elif duvida == "menu":
        listar_topicos()
    else:
        buscar_respostas(duvida)
