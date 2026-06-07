import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("resultados_ordenacao.csv")

media = df.groupby(["algoritmo", "cenario", "n"], as_index=False).agg({
    "tempo_ms": "mean",
    "comparacoes": "mean",
    "trocas": "mean"
})

media.to_csv("media_resultados_ordenacao.csv", index=False)

print(media)


def gerar_grafico(cenario, metrica, ylabel, nome_arquivo):
    dados = media[media["cenario"] == cenario]

    plt.figure(figsize=(10, 6))

    for algoritmo in dados["algoritmo"].unique():
        dados_alg = dados[dados["algoritmo"] == algoritmo]
        plt.plot(dados_alg["n"], dados_alg[metrica], marker="o", label=algoritmo)

    plt.title(f"{ylabel} - cenário: {cenario}")
    plt.xlabel("Tamanho do vetor")
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(nome_arquivo)
    plt.close()


cenarios = df["cenario"].unique()

for cenario in cenarios:
    gerar_grafico(
        cenario,
        "tempo_ms",
        "Tempo médio de execução em ms",
        f"grafico_tempo_{cenario}.png"
    )

    gerar_grafico(
        cenario,
        "comparacoes",
        "Número médio de comparações",
        f"grafico_comparacoes_{cenario}.png"
    )

    gerar_grafico(
        cenario,
        "trocas",
        "Número médio de trocas",
        f"grafico_trocas_{cenario}.png"
    )

print("Gráficos gerados com sucesso.")