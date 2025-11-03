import csv
import os

def criar_arquivo_filmes_inicial(nome_arquivo):
    if not os.path.exists(nome_arquivo):
        print(f"Criando arquivo '{nome_arquivo}'...")
        filmes_padrao = [
            "1982,TRON",
            "1983,WarGames",
            "1995,Hackers",
            "1999,Pirates of Silicon Valley",
            "2010,The Social Network",
            "2013,Jobs",
            "2014,The Imitation Game",
            "2014,Ex Machina",
            "2016,Snowden",
            "2018,Ready Player One"
        ]
        
        try:
            with open(nome_arquivo, mode='w', encoding='utf-8') as f:
                for filme in filmes_padrao:
                    f.write(filme + "\n")
        except Exception as e:
            print(f"Erro ao criar arquivo inicial: {e}")
            return False
    return True

def avaliar_filmes():
    filmes_entrada = 'filmes.txt'
    filmes_saida = 'filmes_avaliacao.txt'
    avaliacoes = []

    if not criar_arquivo_filmes_inicial(filmes_entrada):
        return

    try:
        with open(filmes_entrada, mode='r', encoding='utf-8') as f_in:
            leitor_csv = csv.reader(f_in)
            
            for linha in leitor_csv:
                if not linha:
                    continue
                
                ano = linha[0].strip()
                titulo = linha[1].strip()
                
                while True:
                    try:
                        nota_str = input(f"Digite a nota para {titulo} ({ano}): ")
                        nota = float(nota_str)
                        
                        if 0 <= nota <= 10:
                            avaliacoes.append([ano, titulo, nota])
                            break
                        else:
                            print("Valor inválido. A nota deve estar entre 0 e 10.")
                    except ValueError:
                        print("Entrada inválida. Por favor, digite um número.")

        with open(filmes_saida, mode='w', newline='', encoding='utf-8') as f_out:
            escritor_csv = csv.writer(f_out)
            escritor_csv.writerows(avaliacoes)
            
        print(f"\nAvaliações salvas em {filmes_saida}")

    except FileNotFoundError:
        print(f"Erro: Arquivo '{filmes_entrada}' não encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    avaliar_filmes()