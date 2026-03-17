import os
import random
import time


# 1. Multiplicação Recursiva por Soma
def mult(x, y, depth=0):
    print(f"{'  ' * depth}Chamada: mult({x}, {y})")
    if y == 0:
        print(f"{'  ' * depth}Retorno base: 0")
        return 0

    resultado = x + mult(x, y - 1, depth + 1)
    print(f"{'  ' * depth}Retorno: {x} + mult({x}, {y-1}) = {resultado}")
    return resultado


# 2. Fatoração Recursiva de Inteiros
def factor(x, lowest=2):
    if x <= 1:
        return []
    # Otimização: Limitar a busca à raiz quadrada de x
    if lowest * lowest > x:
        return [x]

    if x % lowest == 0:
        # Se for divisível, guarda o fator e divide o número
        return [lowest] + factor(x // lowest, lowest)
    else:
        # Avança para o próximo possível divisor
        return factor(x, lowest + 1)


# 3. Potenciação Recursiva com Expoentes Negativos
def power(x, y):
    if y == 0:
        return 1
    if y == 1:
        return x
    if y < 0:
        # Transformação matemática para expoente negativo
        if x == 0:
            raise ValueError("Divisão por zero.")
        return 1 / power(x, -y)

    return x * power(x, y - 1)


# 4. Navegação Recursiva em Estrutura de Diretórios
def navegar_diretorios(caminho, prefixo="", limite_arquivos=5):
    try:
        itens = sorted(os.listdir(caminho))
    except PermissionError:
        print(prefixo + "└── [Acesso Negado]")
        return
    except FileNotFoundError:
        return

    arquivos_mostrados = 0
    total_itens = len(itens)

    for indice, item in enumerate(itens):
        caminho_completo = os.path.join(caminho, item)
        eh_ultimo = indice == total_itens - 1

        conector = "└── " if eh_ultimo else "├── "

        if os.path.isdir(caminho_completo):
            print(prefixo + conector + item + "/")
            # Se for o último diretório, o filho não precisa de linha vertical descer
            novo_prefixo = prefixo + ("    " if eh_ultimo else "│   ")
            navegar_diretorios(caminho_completo, novo_prefixo, limite_arquivos)
        else:
            if arquivos_mostrados < limite_arquivos:
                print(prefixo + conector + item)
                arquivos_mostrados += 1
            elif arquivos_mostrados == limite_arquivos:
                print(prefixo + conector + "... (arquivos ocultados)")
                arquivos_mostrados += 1


# 5. Geração Recursiva de Combinações (Times)
def teams(candidates, k, idx=0, current_team=None):
    if current_team is None:
        current_team = []

    # Caso base 1: O time atingiu o tamanho k
    if len(current_team) == k:
        return [", ".join(current_team)]

    # Caso base 2: Acabaram os candidatos
    if idx == len(candidates):
        return []

    # Decisão 1: INCLUIR o candidato atual
    com_atual = teams(candidates, k, idx + 1, current_team + [candidates[idx]])

    # Decisão 2: EXCLUIR o candidato atual
    sem_atual = teams(candidates, k, idx + 1, current_team)

    return com_atual + sem_atual


# 6. Problema da Mochila (Knapsack Recursivo Puro)
def knapsack(target, weights, index=0):
    global chamadas_knapsack_pura
    chamadas_knapsack_pura += 1

    if target == 0:
        return [[]]  # Encontrou uma combinação válida
    if target < 0 or index == len(weights):
        return []  # Estourou o alvo ou acabaram os itens

    # Usar o item atual
    incluir = knapsack(target - weights[index], weights, index + 1)
    combinacoes_incluindo = [[weights[index]] + comb for comb in incluir]

    # Ignorar o item atual
    ignorar = knapsack(target, weights, index + 1)

    return combinacoes_incluindo + ignorar


# 7. Análise de Complexidade em Algoritmos Recursivos
def analise_complexidade_q7():
    return """
    [Q7] ANÁLISE DO KNAPSACK RECURSIVO PURO (Mochila)
    
    - Árvore de Recursão: A cada nível (item), o algoritmo faz duas escolhas: incluir ou ignorar o item.
    - Chamadas Redundantes: O algoritmo avalia as mesmas capacidades restantes diversas vezes em caminhos diferentes.
    - Crescimento: Para N itens, a árvore atinge profundidade N, gerando até 2^N folhas.
    - Complexidade (Big O): O(2^N) no tempo. Exponencial. Inviável para listas grandes.
    """


# 8. Otimização com Programação Dinâmica (Memoização)
def knapsack_memo(target, weights, index=0, memo=None):
    global chamadas_knapsack_memo
    chamadas_knapsack_memo += 1

    if memo is None:
        memo = {}

    state = (target, index)
    if state in memo:
        return memo[state]

    if target == 0:
        return [[]]
    if target < 0 or index == len(weights):
        return []

    incluir = knapsack_memo(target - weights[index], weights, index + 1, memo)
    combinacoes_incluindo = [[weights[index]] + comb for comb in incluir]

    ignorar = knapsack_memo(target, weights, index + 1, memo)

    memo[state] = combinacoes_incluindo + ignorar
    return memo[state]


# 9. Implementação do QuickSort e 10. Instrumentação do QuickSort
def quicksort_instrumentado(arr):
    comparacoes = [0]
    copias = [0]

    def _qs(low, high):
        if low < high:
            pi = _partition(low, high)
            _qs(low, pi - 1)
            _qs(pi + 1, high)

    def _partition(low, high):
        pivot = arr[high]  # Último elemento como pivô
        copias[0] += 1

        i = low - 1
        for j in range(low, high):
            comparacoes[0] += 1
            if arr[j] <= pivot:
                i = i + 1
                arr[i], arr[j] = arr[j], arr[i]
                copias[0] += 3  # Uma troca equivale a 3 cópias em baixo nível

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        copias[0] += 3
        return i + 1

    _qs(0, len(arr) - 1)
    return arr, comparacoes[0], copias[0]


# 11. Implementação do QuickSelect
def quickselect_instrumentado(arr, k):
    comparacoes = [0]
    copias = [0]

    def _qselect(low, high, k_index):
        if low == high:
            return arr[low]

        pivot = arr[high]
        copias[0] += 1
        i = low - 1

        for j in range(low, high):
            comparacoes[0] += 1
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                copias[0] += 3

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        copias[0] += 3
        pi = i + 1

        if k_index == pi:
            return arr[pi]
        elif k_index < pi:
            return _qselect(low, pi - 1, k_index)
        else:
            return _qselect(pi + 1, high, k_index)

    # Convertendo k (1-based) para índice (0-based)
    return _qselect(0, len(arr) - 1, k - 1), comparacoes[0], copias[0]


# 12. Comparação entre QuickSort e QuickSelect
def analise_comparativa_q12():
    return """
    [Q12] COMPARAÇÃO TÉCNICA: QUICKSORT vs QUICKSELECT
    
    - QuickSort: Processa ambas as metades geradas pela partição. Complexidade média O(N log N).
    - QuickSelect: Descarta metade do array a cada iteração recursiva, processando apenas a partição 
      onde o alvo (k) está. Complexidade média O(N).
      
    Conclusão: Se o objetivo é apenas encontrar a mediana (ou o k-ésimo maior/menor elemento), 
    ordenar todo o array com QuickSort representa um desperdício de CPU (comparações) e RAM (cópias). 
    O QuickSelect alinha o custo algorítmico estritamente à necessidade do problema.
    """


if __name__ == "__main__":
    print("--- Q1: Multiplicação Recursiva por Soma ---")
    resultado = mult(4, 3)
    print(f"Resultado final: {resultado}")

    print("\n--- Q2: Fatoração Recursiva ---")
    print(f"Fatores de 36: {factor(36)}")
    print(f"Fatores de 13 (Primo): {factor(13)}")

    print("\n--- Q3: Potenciação com Expoentes Negativos ---")
    print(f"2^3  = {power(2, 3)}")
    print(f"2^-3 = {power(2, -3)}")

    print("\n--- Q4: Navegação em Diretórios ---")
    print("Mapeando diretório atual (limitado a 5 arquivos por pasta):")
    navegar_diretorios(".", limite_arquivos=3)  # Usando raiz do script como teste

    print("\n--- Q5: Combinações (Times de 2 pessoas) ---")
    candidatos = ["Ana", "Bruno", "Carlos", "Diana"]
    print(f"Candidatos: {candidatos}")
    for time_str in teams(candidatos, k=2):
        print(f" - [{time_str}]")

    print("\n--- Q6, Q7 e Q8: Problema da Mochila (Pura vs Memoizada) ---")
    alvo = 10
    pesos = [2, 3, 5, 7, 1, 4]

    chamadas_knapsack_pura = 0
    chamadas_knapsack_memo = 0

    res_pura = knapsack(alvo, pesos)
    res_memo = knapsack_memo(alvo, pesos)

    print(f"Combinações que somam {alvo}: {res_pura}")
    print(f"Chamadas O(2^N) Pura: {chamadas_knapsack_pura}")
    print(f"Chamadas O(N*W) Memoizada: {chamadas_knapsack_memo}")
    print(analise_complexidade_q7())

    print("--- Q9 e Q10: QuickSort Instrumentado ---")
    arr_qs = [random.randint(1, 100) for _ in range(50)]
    arr_qs_copia = arr_qs.copy()  # Cópia para usar no QuickSelect
    arr_ordenado, comp_qs, copias_qs = quicksort_instrumentado(arr_qs)
    print(
        f"Vetor de 50 elementos -> Comparações: {comp_qs} | Cópias de Memória: {copias_qs}"
    )

    print("\n--- Q11: QuickSelect Instrumentado ---")
    k_alvo = 25  # Buscando a mediana
    valor_k, comp_qsel, copias_qsel = quickselect_instrumentado(arr_qs_copia, k_alvo)
    print(f"Mediana ({k_alvo}º elemento): {valor_k}")
    print(
        f"Vetor de 50 elementos -> Comparações: {comp_qsel} | Cópias de Memória: {copias_qsel}"
    )

    print("\n--- Q12: Comparação Final ---")
    print(analise_comparativa_q12())
