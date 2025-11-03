import csv

def gerar_indicacao():
    arquivo_entrada = 'filmes_avaliacao.txt'
    arquivo_saida = 'filmes_indicacao.txt'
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

        filmes.sort(key=lambda x: (-x['nota'], x['titulo']))
        
        top_5_filmes = filmes[:5]

        with open(arquivo_saida, mode='w', newline='', encoding='utf-8') as f_out:
            escritor_csv = csv.writer(f_out)
            for filme in top_5_filmes:
                escritor_csv.writerow([filme['ano'], filme['titulo'], filme['nota']])
                
        print(f"Top 5 filmes salvos em {arquivo_saida}")

    except FileNotFoundError:
        print(f"Erro: Arquivo '{arquivo_entrada}' não encontrado.")
        print("Por favor, execute o script 'avaliacao.py' primeiro.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    gerar_indicacao()