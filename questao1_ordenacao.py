import random
import time
import csv
import sys
from dataclasses import dataclass
from copy import deepcopy

sys.setrecursionlimit(1000000)


@dataclass
class Estatisticas:
    comparacoes: int = 0
    trocas: int = 0


def trocar(vetor, i, j, stats):
    if i != j:
        vetor[i], vetor[j] = vetor[j], vetor[i]
        stats.trocas += 1

xxxxxxxxxxxxxxxxxxxxxxxxx
# QUICKSORT

def particionar(vetor, inicio, fim, stats, tipo_pivo):
    if tipo_pivo == "aleatorio":
        indice_pivo = random.randint(inicio, fim)
    elif tipo_pivo == "meio":
        indice_pivo = (inicio + fim) // 2
    else:
        raise ValueError("Tipo de pivô inválido")

    trocar(vetor, indice_pivo, fim, stats)

    pivo = vetor[fim]
    i = inicio

    for j in range(inicio, fim):
        stats.comparacoes += 1

        if vetor[j] < pivo:
            trocar(vetor, i, j, stats)
            i += 1

    trocar(vetor, i, fim, stats)
    return i


def quicksort(vetor, inicio, fim, stats, tipo_pivo):
    if inicio < fim:
        pos_pivo = particionar(vetor, inicio, fim, stats, tipo_pivo)
        quicksort(vetor, inicio, pos_pivo - 1, stats, tipo_pivo)
        quicksort(vetor, pos_pivo + 1, fim, stats, tipo_pivo)


def quicksort_pivo_aleatorio(vetor, stats):
    quicksort(vetor, 0, len(vetor) - 1, stats, "aleatorio")


def quicksort_pivo_meio(vetor, stats):
    quicksort(vetor, 0, len(vetor) - 1, stats, "meio")


# HEAPSORT RECURSIVO

def heapify_recursivo(vetor, n, i, stats):
    maior = i
    esquerda = 2 * i + 1
    direita = 2 * i + 2

    if esquerda < n:
        stats.comparacoes += 1
        if vetor[esquerda] > vetor[maior]:
            maior = esquerda

    if direita < n:
        stats.comparacoes += 1
        if vetor[direita] > vetor[maior]:
            maior = direita

    if maior != i:
        trocar(vetor, i, maior, stats)
        heapify_recursivo(vetor, n, maior, stats)


def heapsort_recursivo(vetor, stats):
    n = len(vetor)

    for i in range(n // 2 - 1, -1, -1):
        heapify_recursivo(vetor, n, i, stats)

    for i in range(n - 1, 0, -1):
        trocar(vetor, 0, i, stats)
        heapify_recursivo(vetor, i, 0, stats)


# HEAPSORT NÃO-RECURSIVO

def heapify_iterativo(vetor, n, i, stats):
    while True:
        maior = i
        esquerda = 2 * i + 1
        direita = 2 * i + 2

        if esquerda < n:
            stats.comparacoes += 1
            if vetor[esquerda] > vetor[maior]:
                maior = esquerda

        if direita < n:
            stats.comparacoes += 1
            if vetor[direita] > vetor[maior]:
                maior = direita

        if maior != i:
            trocar(vetor, i, maior, stats)
            i = maior
        else:
            break


def heapsort_nao_recursivo(vetor, stats):
    n = len(vetor)

    for i in range(n // 2 - 1, -1, -1):
        heapify_iterativo(vetor, n, i, stats)

    for i in range(n - 1, 0, -1):
        trocar(vetor, 0, i, stats)
        heapify_iterativo(vetor, i, 0, stats)


# MASSAS DE TESTE

def gerar_vetor(cenario, n):
    if cenario == "aleatorio":
        return [random.randint(0, n * 10) for _ in range(n)]

    if cenario == "ordenado":
        return list(range(n))

    if cenario == "inversamente_ordenado":
        return list(range(n, 0, -1))

    if cenario == "quase_ordenado":
        vetor = list(range(n))
        qtd_trocas = max(1, n // 20)

        for _ in range(qtd_trocas):
            i = random.randint(0, n - 1)
            j = random.randint(0, n - 1)
            vetor[i], vetor[j] = vetor[j], vetor[i]

        return vetor

    if cenario == "muitos_repetidos":
        return [random.randint(0, 10) for _ in range(n)]

    raise ValueError("Cenário inválido")


# EXECUÇÃO DOS TESTES

def executar_algoritmo(nome, funcao, vetor_original):
    vetor = deepcopy(vetor_original)
    stats = Estatisticas()

    inicio = time.perf_counter()
    funcao(vetor, stats)
    fim = time.perf_counter()

    if vetor != sorted(vetor_original):
        raise Exception(f"O algoritmo {nome} não ordenou corretamente.")

    tempo_ms = (fim - inicio) * 1000

    return tempo_ms, stats.comparacoes, stats.trocas


def main():
    random.seed(42)

    algoritmos = {
        "Quicksort pivo aleatorio": quicksort_pivo_aleatorio,
        "Quicksort pivo meio": quicksort_pivo_meio,
        "Heapsort recursivo": heapsort_recursivo,
        "Heapsort nao-recursivo": heapsort_nao_recursivo
    }

    cenarios = [
        "aleatorio",
        "ordenado",
        "inversamente_ordenado",
        "quase_ordenado",
        "muitos_repetidos"
    ]

    tamanhos = [100, 500, 1000, 2000, 5000]
    repeticoes = 5

    resultados = []

    for n in tamanhos:
        for cenario in cenarios:
            for repeticao in range(1, repeticoes + 1):
                vetor_base = gerar_vetor(cenario, n)

                for nome_algoritmo, funcao in algoritmos.items():
                    tempo_ms, comparacoes, trocas = executar_algoritmo(
                        nome_algoritmo,
                        funcao,
                        vetor_base
                    )

                    resultados.append({
                        "algoritmo": nome_algoritmo,
                        "cenario": cenario,
                        "n": n,
                        "repeticao": repeticao,
                        "tempo_ms": tempo_ms,
                        "comparacoes": comparacoes,
                        "trocas": trocas
                    })

                    print(
                        f"{nome_algoritmo} | {cenario} | n={n} | "
                        f"rep={repeticao} | tempo={tempo_ms:.3f} ms | "
                        f"comp={comparacoes} | trocas={trocas}"
                    )

    with open("resultados_ordenacao.csv", "w", newline="", encoding="utf-8") as arquivo:
        campos = [
            "algoritmo",
            "cenario",
            "n",
            "repeticao",
            "tempo_ms",
            "comparacoes",
            "trocas"
        ]

        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(resultados)

    print("\nArquivo resultados_ordenacao.csv gerado com sucesso.")


if __name__ == "__main__":
    main()