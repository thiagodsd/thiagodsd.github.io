### Probabilidade

#### Construção axiomática de Kolmogorov

Num dado, os resultados possíveis formam o espaço amostral (_sample space_) $$\Omega = \{1, 2, 3, 4, 5, 6\}$$. Um evento (_event_) é um subconjunto de $\Omega$, como "deu par", $$\{2, 4, 6\}$$, e dois eventos são disjuntos quando não têm resultado em comum. Dar probabilidade é atribuir um número a cada evento. [Andrei Kolmogorov][w_kolmogorov] fixou em 1933 as regras dessa atribuição[^kolmogorov1933grundbegriffe]: uma função $P$ que leva eventos em números é uma **medida de probabilidade** quando

1. $P(A) \geq 0$ para todo evento $A$;
2. $P(\Omega) = 1$;
3. $P\left(\bigcup_n A_n\right) = \sum_n P(A_n)$ para toda sequência $A_1, A_2, \dots$ de eventos disjuntos dois a dois.

No dado honesto, $P(A)$ é a fração das seis faces que estão em $A$, e $P(\text{par}) = 3/6$. A função que dá 1 a todo evento não vazio cumpre as duas primeiras regras e falha na terceira: $$P(\{1\}) + P(\{2\}) = 2$$, mas $$P(\{1, 2\}) = 1$$.
{: .ilustracao}

A terceira regra vale também para um número finito de eventos, completando a sequência com conjuntos vazios. Como $A$ e o complemento $A^c$ são disjuntos e a união deles é $\Omega$, a segunda e a terceira regras dão $P(A^c) = 1 - P(A)$, e com a primeira, $0 \leq P(A) \leq 1$. Se $A \subset B$, $B$ é a união disjunta de $A$ e $B \setminus A$, e então $P(A) \leq P(B)$.

Falta dizer quais subconjuntos são eventos. Eles formam uma coleção $\mathcal{A}$, a $\sigma$-álgebra (_sigma-algebra_), que contém $\Omega$ e é fechada para complemento e para união enumerável. No dado, $\mathcal{A}$ pode ter todos os $2^6 = 64$ subconjuntos. Na reta, não pode: nenhuma medida que dê a cada intervalo o seu comprimento e não mude com translações mede todos os subconjuntos, e o [conjunto de Vitali][w_vitali] é o contraexemplo.

#### Probabilidade condicional

Alguém joga o dado honesto e avisa que deu par. Restam três faces igualmente prováveis, e a chance de 6 passa de 1/6 para 1/3.
{: .ilustracao}

A conta restringe $\Omega$ ao evento observado $B$ e divide por $P(B)$, para que a nova medida volte a somar 1. Para $P(B) > 0$, a probabilidade de $A$ dado $B$ é

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}, \label{eq:probabilidade-condicional-1}$$

e no dado, $P(6 \mid \text{par}) = (1/6)/(3/6) = 1/3$. Em frequências, $P(A \mid B)$ é a fração das vezes em que $A$ ocorreu entre as vezes em que $B$ ocorreu. Multiplicada por $P(B)$, a definição vira a regra do produto, $P(A \cap B) = P(B)\, P(A \mid B)$.

Agora há dois dados, o honesto e um viciado que dá 6 metade das vezes, e alguém pega um deles ao acaso. A chance de sair 6 se calcula caso a caso: metade das vezes o dado é o honesto, e o 6 sai com 1/6; na outra metade, com 1/2. No total, $\frac{1}{2} \cdot \frac{1}{6} + \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{3}$.
{: .ilustracao}

Em geral, os casos são eventos $A_1, \dots, A_k$ que formam uma partição de $\Omega$: são disjuntos, e a união deles é $\Omega$. Então $B$ é a união disjunta dos pedaços $A_i \cap B$, e a terceira regra, com a do produto, dá a lei da probabilidade total (_law of total probability_):

$$P(B) = \sum_i P(A_i)\, P(B \mid A_i). \label{eq:probabilidade-condicional-2}$$

#### Fórmula de Bayes

Saiu 6. Qual dado foi? Em 120 rodadas, 60 com cada dado, o honesto dá 10 seis e o viciado dá 30. Dos 40 seis, 30 vieram do viciado, e $P(\text{viciado} \mid 6) = 3/4$.
{: .ilustracao}

A contagem inverte a condicional: os dados fixam $P(6 \mid \text{viciado})$, e a pergunta pede $P(\text{viciado} \mid 6)$. Na definição $\eqref{eq:probabilidade-condicional-1}$, a regra do produto no numerador e a probabilidade total $\eqref{eq:probabilidade-condicional-2}$ no denominador dão a fórmula de Bayes:

$$\boxed{P(A_i \mid B) = \frac{P(A_i)\, P(B \mid A_i)}{\sum_j P(A_j)\, P(B \mid A_j)}} \label{eq:formula-de-bayes-1}$$

[Thomas Bayes][w_bayes] resolveu um caso dela, o de inferir a chance de um evento a partir de quantas vezes ele ocorreu, num ensaio publicado em 1763, depois de sua morte[^bayes1763]. O Exemplo 1 é uma versão discreta desse problema.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Na figura, cada hipótese $A_i$ é uma coluna de largura $P(A_i)$, a _prior_, crença antes do dado. Ela é pintada até a altura $P(B \mid A_i)$, a _likelihood_ (verossimilhança), chance do dado se $A_i$ for verdade. A área pintada toda é $P(B)$, a _evidence_, e a fração vermelha dela é $P(A_i \mid B)$, a _posterior_, crença depois do dado. Com os dois dados, 3/4 da área pintada é do viciado.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_31a.svg" alt="quadrado de área 1 dividido em duas colunas, honesto e viciado, com largura 1/2 cada, pintadas até 1/6 em cinza e até 1/2 em vermelho, posterior 0.75" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Um teste acerta 95% dos doentes (a sensibilidade, _sensitivity_) e 95% dos saudáveis (a especificidade, _specificity_), numa doença que atinge 1% da população. A coluna dos doentes é quase toda pintada, mas estreita, e a faixa baixa dos saudáveis tem cinco vezes mais área: quem testa positivo está doente com probabilidade $0.0095/(0.0095 + 0.0495) = 0.16$[^script_bayes].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_31b.svg" alt="quadrado de área 1 dividido em uma coluna vermelha de 1% de largura pintada até 0.95 e uma faixa cinza de 99% de largura pintada até 0.05, posterior 0.16" loading="lazy"/>

</div>
</div>
</div>
</div>

Trocar $P(t = 1 \mid d = 1) = 0.95$, a chance de o doente testar positivo, por $P(d = 1 \mid t = 1)$ é a [falácia do promotor][w_promotor]. Pela definição $\eqref{eq:probabilidade-condicional-1}$, as duas só coincidem quando $P(d = 1) = P(t = 1)$, e aqui a primeira vale 0.01 e a segunda, 0.059.

<details class="exercicio" markdown="1" id="exemplo-1">
<summary markdown="span">Exemplo 1</summary>

Há 11 urnas, $u = 0, 1, \dots, 10$, cada uma com 10 bolas, das quais $u$ são pretas. Alguém escolhe uma urna ao acaso, tira $N$ bolas com reposição, e $n_B$ saem pretas. Qual é a probabilidade de cada urna?

<div markdown="1">
<img class="terco" src="/img/informacao-e-divergencia_1.png" alt="11 urnas de u=0 a u=10 com bolas pretas e brancas; uma urna desconhecida e N retiradas com reposição" loading="lazy"/>
</div>

As hipóteses são as urnas, com _prior_ $P(u) = 1/11$, e $N$ fica fixo e fora da notação. Numa retirada, a bola sai preta com probabilidade $u/10$. Uma sequência de $N$ retiradas com $n_B$ pretas tem probabilidade $(u/10)^{n_B}(1 - u/10)^{N - n_B}$, e há $\binom{N}{n_B}$ sequências assim, de modo que a _likelihood_ é

$$P(n_B \mid u) = \binom{N}{n_B} \left(\frac{u}{10}\right)^{n_B} \left(1 - \frac{u}{10}\right)^{N - n_B}. \label{eq:formula-de-bayes-2}$$

Na fórmula de Bayes $\eqref{eq:formula-de-bayes-1}$, a _prior_ $1/11$ e o coeficiente binomial aparecem no numerador e em cada termo do denominador, e se cancelam:

$$P(u \mid n_B) = \frac{(u/10)^{n_B} (1 - u/10)^{N - n_B}}{\sum_{v=0}^{10} (v/10)^{n_B} (1 - v/10)^{N - n_B}}. \label{eq:formula-de-bayes-3}$$

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com $N = 10$ sorteios e $n_B = 6$ bolas pretas, a urna mais provável é a $u = 6$, com probabilidade 0.276, e as urnas de 5 a 7 somam 0.722 (figura de cima). A figura de baixo mostra a distribuição para cada $n_B$ de 0 a 10, com $N = 10$: cada coluna é um resultado, cada linha é uma urna, e o ponto vermelho marca a urna mais provável. Ela é sempre $u = n_B$, porque o numerador de $\eqref{eq:formula-de-bayes-3}$ é máximo quando a fração de pretas da urna, $u/10$, iguala a da amostra, $n_B/N$[^script_urnas].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_2.svg" alt="gráfico de barras cinza da probabilidade de cada urna u, de 0 a 10, dados 6 bolas pretas em 10 sorteios, com a barra de u igual a 6 em vermelho, a mais alta, com 0.276" loading="lazy"/>

<img src="/img/informacao-e-divergencia_3.svg" alt="mapa em tons de cinza da probabilidade de cada urna u, nas linhas, para cada número de bolas pretas n_B de 0 a 10, nas colunas; a diagonal é a parte mais escura, e pontos vermelhos marcam a urna mais provável, sempre u igual a n_B" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>
