### Topologia

As divergências até aqui comparam matrizes de correlação entrada por entrada. Elas não dizem quais variáveis andam juntas em blocos, quais ficam sozinhas e onde há laços. Esta seção mede essa forma contando pedaços e buracos, com uma conta que Euler fez para poliedros.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

O tetraedro tem 4 vértices, 6 arestas e 4 faces, e $4 - 6 + 4 = 2$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_60a.svg" alt="um tetraedro em arame sobre faces cinza, com o título 4 menos 6 mais 4 igual a 2" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

O cubo tem 8 vértices, 12 arestas e 6 faces, e $8 - 12 + 6 = 2$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_60b.svg" alt="um cubo em arame sobre faces cinza, com 8 menos 12 mais 6 igual a 2" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A moldura de quadro tem um furo de lado a lado. Ela tem 16 vértices, 32 arestas e 16 faces, e a mesma conta dá 0[^script_topologia].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_60c.svg" alt="em vermelho, uma moldura quadrada em arame com um furo quadrado no meio, dividida em 16 faces, com 16 menos 32 mais 16 igual a 0" loading="lazy"/>

</div>
</div>
</div>
</div>

[Euler][w_leuler], o mesmo dos eixos principais da [teoria espectral](#teoria-espectral), queria classificar os sólidos de faces planas como os polígonos se classificam pelo número de lados. Num trabalho escrito em 1750 e impresso em 1758, ele contou vértices $V$, arestas $A$ e faces $F$ e afirmou que $V - A + F = 2$ em todo sólido limitado por planos[^euler1758]. [Simon Lhuilier][w_lhuilier] catalogou as exceções nos _Annales_ de Gergonne de 1812-1813: num sólido com uma cavidade por dentro, a conta dá 4, e num sólido furado de lado a lado, como a moldura, dá 0[^lhuilier1813]. [Henri Poincaré][w_hpoincare], em 1895, levou a soma alternada a qualquer dimensão e a escreveu com os números de buracos de cada dimensão, que ele chamou de números de Betti, em homenagem a [Enrico Betti][w_ebetti][^poincare1895].

Um triângulo de vértices 1, 2 e 3 se monta com 7 peças: os vértices 1, 2 e 3, as arestas 1-2, 2-3 e 1-3 e a face 1-2-3. Cada peça é o conjunto dos seus vértices, e cada peça traz as menores contidas nela: a face traz as 3 arestas, e cada aresta traz os 2 vértices.
{: .ilustracao}

Um [complexo simplicial][w_complexo] é uma coleção finita $K$ de conjuntos de vértices fechada para subconjuntos: se $s$ está em $K$ e $s' \subseteq s$, então $s'$ está em $K$. Cada conjunto é um simplexo, de dimensão $\lvert \sigma \rvert - 1$: vértice (0), aresta (1), triângulo (2), tetraedro (3)[^edelsbrunner2010]. A [característica de Euler][w_euler] de $K$ é a soma alternada do número de simplexos de cada dimensão:

$$\boxed{\chi(K) = \sum_{k \geq 0} (-1)^k n_k} \label{eq:topologia-1}$$

em que $n_k$ é o número de simplexos de dimensão $k$: $n_0$ conta vértices, $n_1$ arestas e $n_2$ triângulos.

A superfície do tetraedro é um complexo simplicial, com $n_0 = 4$, $n_1 = 6$ e $n_2 = 4$, e a $\eqref{eq:topologia-1}$ dá o 2 de Euler. O cubo não é, porque as faces dele são quadrados. Cortando cada face pela diagonal, ele passa a ter 8 vértices, 18 arestas e 12 triângulos, e $8 - 18 + 12 = 2$ de novo. O não exemplo é a face 1-2-3 sem a aresta 1-3: falta um subconjunto da face, e a coleção não é um complexo.
{: .ilustracao}

O triângulo se monta peça por peça.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com 3 vértices soltos, $\chi = 3$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_61a.svg" alt="os 3 vértices pretos de um triângulo, soltos; chi 3 e beta 0 igual a 3" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A aresta 1-2 junta dois pedaços, e $\chi$ cai para 2.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_61b.svg" alt="os 3 vértices e uma aresta vermelha, chi 2" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A aresta 2-3 junta mais dois, e $\chi$ cai para 1.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_61c.svg" alt="duas arestas, a nova em vermelho, chi 1" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A aresta 1-3 não junta nada, porque 1 e 3 já estão no mesmo pedaço: ela fecha um laço, e $\chi$ cai para 0.

**Cada aresta nova ou junta dois pedaços ou fecha um laço, e nos dois casos $\chi$ cai 1.**

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_61d.svg" alt="a terceira aresta vermelha fecha o triângulo oco, chi 0, beta 0 igual a 1 e beta 1 igual a 1" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A face tapa o laço, e $\chi$ volta a 1.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_61e.svg" alt="o triângulo cheio em vermelho, chi 1" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

O não exemplo é a face 1-2-3 sem a aresta 1-3[^script_topologia].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_61f.svg" alt="em vermelho, não é complexo: a face cinza com um lado pontilhado faltando" loading="lazy"/>

</div>
</div>
</div>
</div>

Os números de Betti contam esses buracos: $\beta_0$ é o número de pedaços (componentes conexas), $\beta_1$ o de laços independentes, e $\beta_2$ o de cavidades. A conta do triângulo vale em qualquer dimensão. Um simplexo novo de dimensão $k$ ou cria um buraco de dimensão $k$, ou tapa um de dimensão $k - 1$, e nos dois casos a soma alternada dos $\beta$ muda de $(-1)^k$, como a dos $n_k$. Daí a fórmula de Euler-Poincaré:

$$\chi(K) = \sum_{p \geq 0} (-1)^p \beta_p \label{eq:topologia-2}$$

em que $\beta_p$ é o $p$-ésimo [número de Betti][w_betti]. Por ela, $\chi$ não depende de como o objeto foi dividido em peças, só dos buracos.

No triângulo oco, $\beta_0 = 1$ e $\beta_1 = 1$, e $\chi = 1 - 1 = 0$; no cheio, $1 - 0 = 1$. A superfície do tetraedro tem 1 pedaço, nenhum laço independente e 1 cavidade, o interior: $1 - 0 + 1 = 2$, o 2 de Euler. A superfície da moldura, cortada em triângulos, tem 1 pedaço, 2 laços independentes (um em volta do furo, outro em volta do aro) e 1 cavidade: $1 - 2 + 1 = 0$, a exceção de Lhuilier[^script_topologia].
{: .ilustracao}

Duas consequências servem adiante:

1. o simplexo cheio sobre $n$ vértices (todos os subconjuntos) tem $\chi = 1$, para todo $n$: um pedaço e nenhum buraco;
2. a característica soma em união disjunta (complexos sem vértice em comum), então $m$ blocos cheios e separados têm $\chi = m$, e $n$ vértices isolados têm $\chi = n$.

#### De uma matriz de correlação a um complexo

<div class="ilustracao" markdown="1">

Com as 2 variáveis dos 6 pontos, a matriz de correlação tem um só número fora da diagonal, 0.5. Ligando $x_1$ e $x_2$ quando a correlação passa de um limiar $t$, sai $\chi = 1$ para $t \leq 0.5$ e $\chi = 2$ acima: duas variáveis não formam triângulo nem laço.

A soma $x_1 + x_2$ e a diferença $x_1 - x_2$ das [combinações lineares](#média-covariância-e-combinações-lineares) dão mais duas variáveis, com valores 3, $-3$, 3, $-3$, 0 e 0 e 1, $-1$, $-1$, 1, 2 e $-2$ nos 6 pontos. A matriz de correlação das 4, na ordem $x_1$, $x_2$, $x_1 + x_2$ e $x_1 - x_2$, é

$$R = \begin{pmatrix} 1 & 0.5 & 0.866 & 0.5 \\ 0.5 & 1 & 0.866 & -0.5 \\ 0.866 & 0.866 & 1 & 0 \\ 0.5 & -0.5 & 0 & 1 \end{pmatrix} \label{eq:matriz-complexo-1}$$

em que 0.866 é $\sqrt{3}/2 = \cos 30^\circ$[^script_topologia].

</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Pela [correlação como cosseno](#correlação-é-cosseno), cada variável é uma seta, e a correlação de duas variáveis é o cosseno do ângulo entre as setas. As setas de $x_1$ e $x_2$ fazem 60°. A soma é a diagonal do paralelogramo delas, a 30° de cada uma, e a diferença é a outra diagonal, a 90° da soma. As 4 setas ficam num plano, porque a soma e a diferença são feitas de $x_1$ e $x_2$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_62a.svg" alt="r igual a cosseno de theta: as setas de x1 e x2 a 60 graus, a soma x1 mais x2 na diagonal do paralelogramo tracejado e a diferença x1 menos x2 em vermelho, perpendicular à soma" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Cada par de variáveis com $\lvert r \rvert \geq t$ ganha uma aresta, e todo trio ligado dois a dois ganha um triângulo. Em $t = 0.9$, nada se liga, e $\chi = 4$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_62b.svg" alt="as 4 variáveis como vértices em t 0.9: quatro pontos soltos e chi 4" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em $t = 0.7$, entram as 2 arestas de correlação 0.866, e $\chi = 4 - 2 = 2$: um pedaço com $x_1$, $x_2$ e a soma, e a diferença sozinha.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_62c.svg" alt="as 4 variáveis em t 0.7: duas arestas vermelhas ligando a soma a x1 e a x2, chi 2" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em $t = 0.5$, entram as 3 arestas de correlação $\pm 0.5$ e os 2 triângulos que elas fecham, e $\chi = 4 - 5 + 2 = 1$[^script_topologia].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_62d.svg" alt="as 4 variáveis em t 0.5: as arestas novas e dois triângulos vermelhos que dividem a aresta de x1 a x2, chi 1" loading="lazy"/>

</div>
</div>
</div>
</div>

Em geral, dada uma matriz de correlação $R$ com $d$ variáveis e um limiar $t \in [0, 1]$, o grafo $G_t$ liga $i$ e $j$ quando $\lvert r_{ij} \rvert \geq t$. O complexo de cliques de $G_t$ tem um simplexo para cada [clique][w_clique], um conjunto de vértices ligados dois a dois: uma clique de $k + 1$ vértices é um simplexo de dimensão $k$. Com a dissimilaridade $1 - \lvert r_{ij} \rvert$, ele é o [complexo de Vietoris-Rips][w_vietorisrips] de escala $1 - t$.

Subir $t$ só tira arestas e cliques, e a sequência de complexos encaixados é uma filtração. Cada clique $C$ com pelo menos 2 vértices existe enquanto $t \leq \min_{i, j \in C} \lvert r_{ij} \rvert$, e soma $(-1)^{\lvert C \rvert - 1}$ a $\chi$. Somando as cliques, sai a curva de Euler:

$$\chi(t) = d + \sum_{C : \lvert C \rvert \geq 2} (-1)^{\lvert C \rvert - 1} \, \mathbf{1}\left[ \min_{i, j \in C} \lvert r_{ij} \rvert \geq t \right] \label{eq:matriz-complexo-2}$$

em que $\mathbf{1}[\cdot]$ vale 1 quando a condição vale e 0 senão, e $d$ conta os vértices, presentes em todo $t$. A curva é uma escada, com degraus nos valores de $\lvert r_{ij} \rvert$[^dlotko2023].

Nas 4 variáveis, as cliques são 6 arestas (duas com mínimo 0.866, três com 0.5 e uma com 0), 4 triângulos (dois com mínimo 0.5 e dois com 0) e o tetraedro (mínimo 0). A $\eqref{eq:matriz-complexo-2}$ dá $\chi = 4$ acima de 0.866, $4 - 2 = 2$ entre 0.5 e 0.866, e $4 - 5 + 2 = 1$ de 0.5 para baixo. Em $t = 0$, entra a aresta de correlação zero, e o complexo é o simplexo cheio sobre 4 vértices, com $4 - 6 + 4 - 1 = 1$: a primeira consequência.
{: .ilustracao}

As 4 variáveis nunca formam laço: $x_1$ e $x_2$ se ligam a todas as outras, e o único ciclo de 4, soma, $x_1$, diferença, $x_2$, tem a diagonal $x_1$–$x_2$, que o divide em 2 triângulos. Um laço precisa de variáveis em ciclo sem ligação nas diagonais, e então puxa $\chi$ para baixo. Com mais laços que pedaços, $\chi$ fica negativo: um grafo de 6 vértices em dois grupos de 3, com cada vértice ligado aos 3 do outro grupo e a nenhum do seu, tem 9 arestas, nenhum triângulo e $\chi = 6 - 9 = -3$.

Com 4 variáveis em ciclo, cada uma com correlação 0.4 com a seguinte, a última com a primeira, e correlação zero nas diagonais, o complexo, para $0 < t \leq 0.4$, é um quadrado oco: 4 vértices, 4 arestas, 1 pedaço e 1 laço, e $\chi = 4 - 4 = 0$[^script_topologia].
{: .ilustracao}

#### Distância entre curvas de Euler

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Quatro variáveis independentes têm correlação zero fora da diagonal, e a curva delas, em cinza, fica em $\chi = 4$ para todo $t > 0$. A curva das 4 variáveis dos 6 pontos, em preto, fica 3 abaixo entre 0 e 0.5, e 2 abaixo entre 0.5 e 0.866. A área vermelha entre as duas é $3 \times 0.5 + 2 \times (0.866 - 0.5) = 2.23$[^script_topologia].

Acima de 0.866, nenhuma correlação passa do limiar, e as duas matrizes têm 4 vértices soltos: **a diferença entre as curvas fica toda nos limiares em que as 4 variáveis se ligam.**

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_63.svg" alt="gráfico em escada da característica de Euler contra o limiar t, de 0 a 1; a curva cinza das variáveis independentes fica em 4; a curva preta das 4 variáveis vale 1 até 0.5, 2 até 0.866 e 4 depois; a área vermelha entre as duas vale 2.23" loading="lazy"/>

</div>
</div>
</div>
</div>

Duas matrizes de correlação, $P$ e $Q$, com as mesmas variáveis se comparam pela área entre as curvas:

$$\boxed{D_\chi(P, Q) = \int_0^1 \lvert \chi_P(t) - \chi_Q(t) \rvert \, dt} \label{eq:distancia-euler-1}$$

em que $\chi_P$ e $\chi_Q$ são as curvas de Euler das duas. Como as curvas são escadas, a integral é uma soma finita sobre os degraus, e nas matrizes da figura ela dá 2.23. $D_\chi$ é simétrica e satisfaz a desigualdade triangular, e uma perturbação pequena dos dados muda pouco a curva[^dlotko2023]. Mas $D = 0$ não quer dizer estruturas iguais: $D_\chi$ é uma pseudométrica, uma distância em que objetos diferentes podem ficar a distância zero.

O não exemplo são 8 variáveis em ciclo contra dois ciclos de 4, com correlação 0.4 entre vizinhos e zero no resto. Para $0 < t \leq 0.4$, os dois complexos têm 8 vértices, 8 arestas e nenhum triângulo, e $\chi = 8 - 8 = 0$. Pela $\eqref{eq:topologia-2}$, $\chi = \beta_0 - \beta_1$.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

O octógono das 8 variáveis em ciclo tem 1 pedaço e 1 laço.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_64a.svg" alt="com o título t igual a 0.3, 8 menos 8 igual a 0, um octógono preto de 8 vértices, com beta 0 igual a 1 e beta 1 igual a 1" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Os dois quadrados dos dois ciclos de 4 têm 2 pedaços e 2 laços, e $1 - 1 = 2 - 2$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_64b.svg" alt="com o título t igual a 0.3, 8 menos 8 igual a 0, dois quadrados vermelhos separados, com beta 0 igual a 2 e beta 1 igual a 2" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

As duas curvas de Euler coincidem em todo $t$, e $D = 0$[^script_topologia].

**A curva só vê a soma alternada, e uma separação em grupos que preserve essa soma passa despercebida.**

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_64c.svg" alt="as duas curvas de Euler sobrepostas, a preta cheia e a vermelha tracejada, em 0 até t igual a 0.4 e em 8 depois" loading="lazy"/>

</div>
</div>
</div>
</div>

O custo cresce rápido. Em $t = 0$, o complexo tem todos os $2^d - 1$ subconjuntos não vazios: 255 com 8 variáveis, cerca de $1.27 \times 10^{30}$ com 100. Decidir se um grafo tem uma clique de tamanho $k$ é NP-completo[^karp1972] (está entre os problemas mais difíceis da classe NP, a dos problemas cuja solução se confere em tempo polinomial), e na prática se trunca a dimensão das cliques ou o intervalo de $t$.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 7</summary>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Duas matrizes de correlação com 8 variáveis e 300 observações: em $P$, dois blocos de 4 variáveis movidos por dois fatores, com $\lvert r \rvert$ de pelo menos $0.752$ dentro de cada bloco e no máximo $0.090$ entre blocos; em $Q$, variáveis independentes, com $\lvert r \rvert$ até $0.123$.

Em $t = 0.5$, $\chi_P = 2$, os dois blocos cheios da segunda consequência, e $\chi_Q = 8$, oito vértices isolados. A área entre as curvas é $4.2128$; uma soma de Riemann com 2 001 pontos dá $4.2109$[^script_euler].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_8.svg" alt="gráfico em escada da característica de Euler contra o limiar t, de 0 a 1: a curva de Q, sem estrutura, sobe rápido de 1 até 8 antes de t igual a 0.15; a curva de P, com dois blocos, fica em 2 de t igual a 0.1 até perto de 0.8 e só então sobe a 8; a área vermelha entre as duas vale 4.21" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>
