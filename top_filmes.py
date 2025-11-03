import csv

def imprimir_top_filmes():
    arquivo_entrada = 'filmes_indicacao.txt'
    filmes = []

    try:
        with open(arquivo_entrada, mode='r', encoding='utf-8') as f_in:
            leitor_csv = csv.reader(f_in)
            for linha in leitor_csv:
                if linha:
                    ano = linha[0]
                    titulo = linha[1]
                    nota = float(linha[2])
                    filmes.append({'ano': ano, 'titulo': titulo, 'nota': nota})

        filmes.sort(key=lambda x: x['nota'], reverse=True)
        
        print("--- Top Filmes Indicados ---")
        for filme in filmes:
            print(f"Nota: {filme['nota']} | Título: {filme['titulo']} ({filme['ano']})")

    except FileNotFoundError:
        print(f"Erro: Arquivo '{arquivo_entrada}' não encontrado.")
        print("Por favor, execute os scripts 'avaliacao.py' e 'indicacao.py' primeiro.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    imprimir_top_filmes()