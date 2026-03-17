# Lista de Exercícios TP3

1. **Multiplicação Recursiva por Soma**
Implemente uma função recursiva `mult(x, y)` que calcule o produto de dois inteiros apenas por meio de somas.
* Defina explicitamente o caso base da recursão.
* Garanta funcionamento correto para valores positivos.
* Instrumente a função para evidenciar chamadas e retornos.
* Analise em que momento a soma ocorre: na chamada ou no retorno.


2. **Fatoração Recursiva de Inteiros**
Implemente uma função recursiva `factor(x, lowest=2)` que retorne a lista de fatores de `x`.
* Limite os divisores ao intervalo entre `lowest` e a raiz quadrada de `x`.
* Trate corretamente números primos.
* Trate casos especiais como 0, 1 e números negativos.
* Teste com diferentes valores de entrada.


3. **Potenciação Recursiva com Expoentes Negativos**
Implemente uma função recursiva `power(x, y)` para calcular a potência.
* Defina casos base para expoentes 0 e 1.
* Trate expoentes negativos utilizando transformação matemática adequada.
* Teste a função com valores positivos, negativos e zero.
* Analise a complexidade da solução.


4. **Navegação Recursiva em Estrutura de Diretórios**
Implemente uma função recursiva que percorra um diretório e seus subdiretórios.
* Liste os arquivos encontrados em cada nível.
* Controle o nível de profundidade por meio de indentação.
* Evite funções que realizem a travessia completa automaticamente.
* Apresente evidências da execução.


5. **Geração Recursiva de Combinações (Times)**
Implemente uma função recursiva `teams(candidates, k)` para gerar times.
* Gere todas as combinações possíveis de tamanho `k`.
* Utilize strings para representar os conjuntos.
* Garanta que não haja repetições.
* Teste com diferentes valores de `k`.


6. **Problema da Mochila (Knapsack Recursivo)**
Implemente uma função recursiva `knapsack(target, weights, index)`.
* Gere combinações de pesos que somem exatamente o valor alvo.
* Utilize listas para armazenar combinações válidas.
* Defina corretamente os casos base.
* Teste com diferentes conjuntos de pesos.


7. **Análise de Complexidade em Algoritmos Recursivos**
Escolha uma função recursiva implementada anteriormente (como a Mochila).
* Identifique chamadas redundantes.
* Analise o crescimento do número de chamadas.
* Classifique a complexidade usando Notação Big O.
* Registre a análise em Markdown.


8. **Otimização com Programação Dinâmica**
Escolha um algoritmo recursivo com chamadas repetidas e otimize-o.
* Implemente uma versão otimizada com memoização.
* Compare o número de chamadas entre as versões pura e otimizada.
* Analise a redução de complexidade.
* Apresente evidências da melhoria.


9. **Implementação do QuickSort**
Implemente o QuickSort recursivo clássico.
* Utilize o último elemento como pivô.
* Separe corretamente as partições.
* Teste com arrays ordenados, invertidos e aleatórios.
* Analise o comportamento observado.


10. **Instrumentação do QuickSort**
Mensurar o custo real de execução do algoritmo de ordenação.

* Instrumente o QuickSort para contar comparações.
* Considere uma troca de elementos no array como três cópias de memória.
* Execute com diferentes tipos de entrada e registre os resultados.
* Compare os cenários analisados.

11. **Implementação do QuickSelect**
Implemente o QuickSelect recursivo para seleção sem ordenação completa.

* Permita selecionar qualquer índice desejado.
* Utilize a mesma lógica de partição do QuickSort.
* Interrompa a recursão ao encontrar o índice alvo.
* Teste para encontrar a mediana do array.

12. **Comparação entre QuickSort e QuickSelect**
Consolide a análise comparativa de eficiência entre os algoritmos.

* Execute QuickSort e QuickSelect sobre os mesmos dados.
* Compare o número de comparações e cópias de memória.
* Analise os resultados obtidos.
* Identifique cenários mais adequados para cada algoritmo e registre as conclusões técnicas.