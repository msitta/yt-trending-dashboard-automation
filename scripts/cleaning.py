import re

# Use o arquivo ORIGINAL (o que tem vírgulas)
arquivo_entrada = 'trending_by_time.csv'
arquivo_saida = 'trending_by_time_final.csv'

try:
    # Lemos com utf-8-sig para ignorar possíveis marcas de ordem de byte (BOM)
    with open(arquivo_entrada, 'r', encoding='utf-8-sig') as f:
        conteudo = f.read()

    # REGEX MELHORADO:
    # \r?\n -> Pega a quebra de linha (Windows ou Linux)
    # (?!\d) -> Só se NÃO for seguida por um número (seu ID)
    # Substituímos por um espaço para não "grudar" as palavras
    conteudo_limpo = re.sub(r'\r?\n(?!\d)', ' ', conteudo)

    # Salvamos garantindo que o final de linha seja o padrão correto
    with open(arquivo_saida, 'w', encoding='utf-8', newline='\n') as f:
        f.write(conteudo_limpo)

    print(f"SUCESSO! O arquivo '{arquivo_saida}' foi gerado.")
    print("Agora, use ESSE arquivo no Tableau.")

except Exception as e:
    print(f"Erro ao processar: {e}")
