&nbsp;                                    🚚 Rota Inteligente: Otimização de Entregas com Algoritmos de IA



📌 Descrição do Problema



A empresa fictícia Sabor Express, que atua no delivery de alimentos na região central da cidade, enfrenta dificuldades para gerenciar suas entregas em horários de pico, como almoço e jantar. Atualmente, as rotas são definidas manualmente pelos entregadores, o que frequentemente resulta em percursos ineficientes, atrasos, aumento no consumo de combustível e insatisfação dos clientes.

Diante desse cenário, surge a necessidade de uma solução inteligente, baseada em Inteligência Artificial, capaz de otimizar as rotas de entrega, reduzindo tempo e custos operacionais.



🎯 Objetivo do Projeto



Desenvolver uma solução computacional que:

Modele a cidade como um grafo;

Encontre o menor caminho entre pontos de entrega;

Compare diferentes algoritmos de busca;

Utilize clustering (K-Means) para agrupar entregas próximas;

Demonstre, na prática, conceitos fundamentais de Inteligência Artificial.



🧠 Abordagem Adotada



A solução representa a cidade como um grafo ponderado, onde:

Os nós representam bairros ou pontos de entrega;

As arestas representam ruas;

Os pesos representam a distância entre os pontos.

A partir dessa modelagem, foram aplicados algoritmos clássicos de IA para otimização de rotas e análise comparativa.



⚙️ Algoritmos Utilizados

🔹 A\* (A-Star)



Algoritmo heurístico utilizado para encontrar o menor caminho entre dois pontos do grafo, considerando o custo acumulado e uma estimativa heurística.



🔹 BFS (Busca em Largura)



Utilizado para explorar o grafo por níveis, garantindo encontrar o caminho com o menor número de arestas (sem considerar peso).



🔹 DFS (Busca em Profundidade)



Explora o grafo em profundidade, sendo útil para análise estrutural, embora não garanta o menor caminho.



🔹 K-Means (Clustering)



Aplicado para agrupar entregas próximas em zonas, permitindo otimizar o trabalho dos entregadores em cenários de alta demanda. No protótipo, o módulo está desacoplado da rota principal por depender de dados reais de pedidos.



RESULTADO OBTIDO:



O algoritmo A\* encontrou a rota mais eficiente entre o ponto inicial e o destino final.

BFS e DFS foram utilizados para comparação de desempenho e comportamento.

O sistema demonstrou ser funcional, organizado e facilmente extensível.

A visualização gráfica facilita o entendimento da estrutura da cidade.



CONCLUSÃO:

Este projeto demonstra, de forma prática, como algoritmos clássicos de Inteligência Artificial podem ser aplicados para resolver problemas reais de logística urbana, contribuindo para maior eficiência operacional, redução de custos e melhoria na experiência do cliente.

