import pandas as pd
import matplotlib.pyplot as plt

# ====== CONFIG ======
ARQUIVO = r"C:\Users\Lenovo\Desktop\python\vendas.csv"

# ====== FUNÇÕES ======
def carregar_dados():
    dados = pd.read_csv(ARQUIVO)
    
    # Corrige possíveis espaços nos nomes das colunas
    dados.columns = dados.columns.str.strip()
    
    print("Colunas encontradas:", dados.columns)
    
    return dados

def analisar(dados):
    # Garante que os dados são numéricos
    dados["preco_unitario"] = pd.to_numeric(dados["preco_unitario"], errors="coerce")
    
    # Se não tiver quantidade, assume 1
    if "quantidade" not in dados.columns:
        dados["quantidade"] = 1
    else:
        dados["quantidade"] = pd.to_numeric(dados["quantidade"], errors="coerce")

    # Cria faturamento
    dados["faturamento"] = dados["quantidade"] * dados["preco_unitario"]

    total = dados["faturamento"].sum()
    por_produto = dados.groupby("produto")["faturamento"].sum()
    por_cliente = dados.groupby("cliente")["faturamento"].sum() if "cliente" in dados.columns else None
    ticket_medio = dados["faturamento"].mean()

    return total, por_produto, por_cliente, ticket_medio

def gerar_relatorio_txt(total, por_produto, por_cliente, ticket_medio):
    with open("relatorio.txt", "w") as f:
        f.write("=== RELATÓRIO DE VENDAS ===\n\n")
        f.write(f"Faturamento total: R$ {total:.2f}\n")
        f.write(f"Ticket médio: R$ {ticket_medio:.2f}\n\n")

        f.write("Faturamento por produto:\n")
        f.write(str(por_produto))
        f.write("\n\n")

        if por_cliente is not None:
            f.write("Faturamento por cliente:\n")
            f.write(str(por_cliente))

def gerar_graficos(por_produto, por_cliente):
    por_produto.plot(kind="bar", title="Faturamento por Produto")
    plt.savefig("grafico_produto.png")
    plt.close()

    if por_cliente is not None:
        por_cliente.plot(kind="bar", title="Faturamento por Cliente")
        plt.savefig("grafico_cliente.png")
        plt.close()

def gerar_excel(dados, por_produto, por_cliente):
    with pd.ExcelWriter("relatorio.xlsx") as writer:
        dados.to_excel(writer, sheet_name="Dados", index=False)
        por_produto.to_excel(writer, sheet_name="Produtos")

        if por_cliente is not None:
            por_cliente.to_excel(writer, sheet_name="Clientes")

# ====== EXECUÇÃO ======
def main():
    dados = carregar_dados()

    total, por_produto, por_cliente, ticket_medio = analisar(dados)

    print("Total:", total)
    print("Ticket médio:", ticket_medio)

    gerar_relatorio_txt(total, por_produto, por_cliente, ticket_medio)
    gerar_graficos(por_produto, por_cliente)
    gerar_excel(dados, por_produto, por_cliente)

if __name__ == "__main__":
    main()