---
layout: text
title:  "informação e divergência"
description: probabilidade, teoria da informação, divergências entre distribuições, estatística multivariada e um pouco de topologia
date:   2026-12-12 08:00:00 -0300
tags: aprendizagem-estatistica notas
toc: true
math: true
---

Anotações sobre probabilidade, teoria da informação, divergências entre distribuições, estatística multivariada e um pouco de topologia.

## unidimensional

<p class="topico">uma variável</p>

Esta parte trata de variáveis aleatórias cujos valores são números: uma de cada vez, ou um par delas, como o dado escolhido e o número de 6. A parte [multidimensional](#multidimensional) refaz os mesmos objetos quando cada observação é um vetor.

### probabilidade

#### construção axiomática de kolmogorov

Num dado, o espaço amostral (_sample space_) $\Omega$ é o conjunto dos resultados possíveis, $$\{1, 2, 3, 4, 5, 6\}$$, e um evento (_event_) é um subconjunto dele, como "deu par", $$\{2, 4, 6\}$$. Dois eventos são disjuntos quando não têm resultado em comum. A $\sigma$-álgebra (_sigma-algebra_) $\mathcal{A}$ é a coleção dos eventos que recebem probabilidade: ela contém $\Omega$, o complemento de cada evento seu e a união de qualquer sequência de eventos seus. Num conjunto finito, como o do dado, ela pode ser a coleção de todos os subconjuntos; a exigência só pesa em conjuntos infinitos, como a reta, em que dar probabilidade a todo subconjunto leva a contradições.

Dados eventos $A_1, A_2, \dots ,A_n \in \mathcal{A}$, disjuntos, em que $\mathcal{A}$ é uma $\sigma$-álgebra do conjunto $\Omega$, denotando $P(A_i)$ a probabilidade de $A_i$, segue uma função $P$ definida em $\mathcal{A}$ satisfazendo

A1. $P(A) \geq 0$

A2. $P(\Omega) = 1$

A3. $P \left( \bigcup_{n=1}^{\infty} A_n \right) = \sum_{n=1}^{\infty} P(A_n)$

é chamada **medida de probabilidade** em $\mathcal{A}$ e satisfaz as seguintes propriedades

P1. $P(A^c) = 1 - P(A)$

P2. $0 \leq P(A) \leq 1$

P3. $A_1 \subset A_2 \Rightarrow P(A_1) \leq P(A_2)$

P4. $P \left( \bigcup_{i=1}^{\infty} A_i \right) \leq \sum_{i=1}^{\infty} P(A_i)$

P5. $A_n \uparrow A \Rightarrow P(A_n) \uparrow P(A)$ e $A_n \downarrow A \Rightarrow P(A_n) \downarrow P(A)$

<br/>

#### probabilidade condicional

A probabilidade condicional do evento $A$ dada observação de $B$ pode ser definida como

$$P(A  \mid  B) = \frac{P(A \cap B)}{P(B)} \label{eq:probabilidade-condicional-1} $$

A definição tem uma leitura por frequências. Em $n$ ensaios, com $n_{AB}$ ocorrências de $A$ e $B$ juntos e $n_B$ ocorrências de $B$, as frequências $n_{AB}/n$ e $n_B/n$ tendem a $P(A \cap B)$ e $P(B)$ quando $n \to \infty$, e o $n$ se cancela na razão:

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} \approx \frac{n_{AB}/n}{n_B/n} = \frac{n_{AB}}{n_B} \label{eq:probabilidade-condicional-2} $$

isto é, a fração das vezes em que $A$ ocorreu entre as vezes em que $B$ ocorreu.

Disso segue que

- $P(A \cap B) = P(B)P(A \mid B)$
- $P(A \cap B \cap C) =$ $P(A)P(B \mid A)P(C \mid A \cap B)$

esse segundo resultado podendo ser generalizado para o **teorema da probabilidade composta**, onde vale que

$$\boxed{P(A_1 \cap \dots \cap A_n) = P(A_1)P(A_2  \mid  A_1)P(A_3 \mid A_1 \cap A_2) \dots P(A_n  \mid  A_1 \cap \dots \cap A_{n-1})} \label{eq:probabilidade-condicional-3} $$

Se os $A_i$ formam uma partição de $\Omega$, isto é, são disjuntos e $\bigcup_i A_i = \Omega$, um evento $B \in \mathcal{A}$ pode ser representado como

$$B = \bigcup_i (A_i \cap B) \label{eq:probabilidade-condicional-4} $$

consequentemente

$$\boxed{P(B) = \sum_i P(A_i \cap B) = \sum_i P(A_i)P(B \mid A_i)} \label{eq:probabilidade-condicional-5} $$

<br/>

#### fórmula de bayes

Combinando os resultados anteriores segue a fórmula de Bayes

$$ \boxed{ P(A_i  \mid  B) = \frac{P(A_i \cap B)}{P(B)} = \frac{P(A_i)P(B \mid A_i)}{\sum_j P(A_j)P(B \mid A_j)} } \label{eq:formula-de-bayes-1} $$

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 1</summary>

Uma caixa contém duas moedas honestas e uma com duas caras. Lançando uma delas ao acaso e verificando que o resultado foi cara, qual é a probabilidade da moeda lançada ter sido a de duas caras?

Definindo

+ $A_1$ como moeda honesta
+ $A_2$ como moeda de duas caras
+ $B$ como resultado igual a cara

a probabilidade desejada é definida por $P(A_2  \mid  B)$. Pela fórmula de Bayes

$$P(A_2  \mid  B) = \frac{P(A_2)P(B \mid A_2)}{P(A_1)P(B \mid A_1) + P(A_2)P(B \mid A_2)} = \frac{\frac{1}{3}1}{\frac{2}{3}\frac{1}{2} + \frac{1}{3}1} = \frac{1}{2} \label{eq:formula-de-bayes-2} $$

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 2</summary>

Definindo o estado de saúde de uma pessoa como

+ $d=1$ a pessoa tem a doença $D$
+ $d=0$ a pessoa não tem a doença $D$

Um teste $T$ acerta 95% dos doentes, a _sensitivity_ (sensibilidade), e 95% dos saudáveis, a _specificity_ (especificidade).

Se 1% da população tem a doença $D$, qual a probabilidade de quem testou positivo estar doente?

Denotando por

+ $t=1$ o resultado do teste sendo positivo
+ $t=0$ o resultado do teste sendo negativo

seguem da sensibilidade e da especificidade que

+ $P(t=1  \mid  d=1) = 0.95$
+ $P(t=0  \mid  d=1) = 0.05$
+ $P(t=1  \mid  d=0) = 0.05$
+ $P(t=0  \mid  d=0) = 0.95$

e das informações da população mundial segue que

+ $P(d=1) = 0.01$
+ $P(d=0) = 0.99$

então a fórmula de Bayes mostra que

$$P(d=1  \mid  t=1) = \frac{P(t=1 \mid d=1)P(d=1)}{P(t=1 \mid d=1)P(d=1)+P(t=1 \mid d=0)P(d=0)} = 0.16 \label{eq:formula-de-bayes-3} $$

Em 10 000 pessoas, 100 estão doentes, e 95 delas testam positivo. Das 9 900 saudáveis, 495 testam positivo. Dos 590 positivos, só 95 estão doentes: 16%. O teste é bom, mas a doença é rara, e os falsos positivos dos saudáveis superam os verdadeiros positivos.

</details>

<details class="exercicio" markdown="1" id="exemplo-3">
<summary markdown="span">Exemplo 3</summary>

Dadas $11$ urnas $u=0, u=1, \dots, u={10}$, todas com $10$ bolas, sendo $u$ delas bolas pretas. Alguém escolhe uma das urnas ao acaso e realiza $N$ sorteios com reposição. Se após $N$ sorteios, $n_B$ bolas pretas foram obtidas, qual a probabilidade da urna $u$ ter sido a escolhida?

<div markdown="1">
<img class="terco" src="/img/informacao-e-divergencia_1.png" alt="11 urnas de u=0 a u=10 com bolas pretas e brancas; uma urna desconhecida e N retiradas com reposição" loading="lazy"/>
</div>

A probabilidade buscada é $$P(u  \mid  n_B, N)$$ ou seja, a probabilidade da urna $u$ ter sido escolhida, dado que das $N$ bolas, $n_B$ são pretas.

Pela fórmula de Bayes

$$P(u  \mid  n_B, N) = \frac{P(n_B  \mid  u, N)P(u  \mid  N)}{P(n_B  \mid  N)}. \label{eq:formula-de-bayes-4} $$

Cada termo tem um nome, e os de uso são os ingleses. $P(u \mid N)$ é a _prior_, a crença sobre a urna antes dos sorteios. $P(n_B \mid u, N)$ é a _likelihood_ (verossimilhança), a probabilidade dos dados se a urna fosse $u$. $P(u \mid n_B, N)$ é a _posterior_, a crença depois dos sorteios. $P(n_B \mid N)$ é a _evidence_, a probabilidade dos dados somada sobre todas as urnas; ela não depende de $u$ e só normaliza a posterior para que some 1.

$P(n_B  \mid  u, N)$ é a probabilidade de se obter $n_B$ bolas pretas dado que $N$ sorteios foram realizados na urna $u$. 
A probabilidade de sortear uma bola preta, na urna $u$, em um sorteio único é $$\frac{u}{10}$$ enquanto a probabilidade da bola sorteada não ser preta é $$\left(1 - \frac{u}{10} \right).$$

Em $N$ sorteios, a probabilidade de sortear $n_B$ bolas pretas é dada pelo produto

$$\left[ \left( \frac{u}{10} \right)\left( \frac{u}{10} \right) \dots \left(1 - \frac{u}{10} \right)\left(1 - \frac{u}{10} \right) \right]= \left( \frac{u}{10} \right)^{n_B}\left(1 - \frac{u}{10} \right)^{N-n_B}. \label{eq:formula-de-bayes-5} $$

Como a ordem não importa, segue que

$$P(n_B  \mid  u, N) = \frac{N!}{n_B!(N-n_B)!}\left( \frac{u}{10} \right)^{n_B}\left(1 - \frac{u}{10} \right)^{N-n_B}. \label{eq:formula-de-bayes-6} $$

$P(u  \mid  N)$ é a probabilidade de escolher a urna $u$, que não depende de $N$; portanto $$P(u  \mid  N)=P(u)=\frac{1}{11}.$$

$P(n_B  \mid  N)$ é a _evidence_, a probabilidade marginal de $n_B$. Reescrevendo a _evidence_ com a regra da soma, $P(a) = \sum_b P(a, b)$, e a regra do produto, $P(a, b) = P(b) P(a \mid b)$:

$$P(n_B  \mid  N) = \sum_{u} P(n_B, u  \mid  N) = \sum_{u} P(n_B  \mid  u, N)P(u  \mid  N). \label{eq:formula-de-bayes-7} $$

Então, finalmente

$$\boxed{ P(u  \mid  n_B, N) = \frac{1}{11}\frac{1}{P(n_B  \mid  N)} \frac{N!}{n_B!(N-n_B)!}\left( \frac{u}{10} \right)^{n_B}\left(1 - \frac{u}{10} \right)^{N-n_B}} \label{eq:formula-de-bayes-8} $$

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com $N = 10$ sorteios e $n_B = 6$ bolas pretas, a urna mais provável é a $u = 6$, com probabilidade 0.276, e as urnas de 5 a 7 somam 0.722 (figura de cima). A figura de baixo mostra a distribuição para cada $n_B$ de 0 a 10, com $N = 10$: cada coluna é um resultado, cada linha é uma urna, e o ponto vermelho marca a urna mais provável, que é sempre $u = n_B$[^script_urnas].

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

### informação

Jogar um dado honesto envolve três coisas: a face que saiu, as faces possíveis, de 1 a 6, e a chance de 1/6 de cada uma. Um ensemble $X$ é essa tripla, $$(x, \mathcal{A}_X, \mathcal{P}_X)$$, em que:

- $x$ é o resultado de uma variável aleatória;
- $$\mathcal{A}_X = \{a_1, \dots, a_I\}$$ é o conjunto dos valores possíveis (o $$\mathcal{A}$$ é de _alfabeto_);
- $$\mathcal{P}_X = \{p_1, \dots, p_I\}$$ são as probabilidades, com $P(x = a_i) = p_i$, $p_i \geq 0$ e soma 1.

A notação do MacKay distingue a variável, o valor $a_i$ que ela pode assumir e o evento $x = a_i$, e $P(x = a_i)$ é a probabilidade desse evento. Daqui em diante, $P(x)$ abrevia $P(x = a_i)$, como no MacKay[^mackay].

Um ensemble conjunto $XY$ tem como resultado o par ordenado $(x, y)$, com $x \in \mathcal{A}_X$ e $y \in \mathcal{A}_Y$, e probabilidade conjunta $P(x, y)$. As duas variáveis não precisam ser independentes. A marginal e a condicional saem da conjunta como na seção de [probabilidade condicional](#probabilidade-condicional):

$$P(x) = \sum_{y \in \mathcal{A}_Y} P(x, y), \qquad P(x \mid y) = \frac{P(x, y)}{P(y)} \label{eq:ensemble-1} $$

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 4</summary>

Há dois dados: um honesto e um viciado, que dá 6 metade das vezes e cada outra face uma vez em 10. Alguém pega um deles ao acaso e joga 10 vezes. O dado escolhido é o ensemble $X$, com $$\mathcal{A}_X = \{\text{honesto}, \text{viciado}\}$$ e $P(x) = 1/2$ para cada um. O número de 6 nas 10 jogadas é o ensemble $Y$, com alfabeto $$\{0, 1, \dots, 10\}$$, e o par $(x, n)$ forma o ensemble conjunto $XY$, com

$$P(x, n) = \frac{1}{2}\binom{10}{n} p_x^{\,n} (1 - p_x)^{10 - n} \label{eq:ensemble-2} $$

em que $p_x$ é a chance de sair 6 no dado $x$: 1/6 no honesto e 1/2 no viciado. Por exemplo, $P(\text{honesto}, n = 0) = 0.0808$ e $P(\text{viciado}, n = 0) = 0.0005$: nenhum 6 em 10 jogadas é comum com o honesto e raro com o viciado. As duas variáveis não são independentes, e é essa dependência que deixa adivinhar o dado pelos 6.

</details>

#### conteúdo de informação e entropia

Saber que o dado honesto deu 6 informa mais do que saber que ele deu um número par, porque o 6 sai uma vez em 6, e um par sai uma vez em 2. A medida construída abaixo dará 2.58 bits ao 6 e 1 bit ao par. Uma função $h$ da probabilidade $p = P(x)$ que meça quanto um resultado informa precisa de quatro propriedades:

1. um resultado certo não informa nada: $h(1) = 0$;
2. quanto mais raro o resultado, mais ele informa: $h$ decresce com $p$;
3. dois resultados independentes informam a soma do que cada um informa: $h(pq) = h(p) + h(q)$;
4. $h$ é contínua.

Dois dados honestos jogados juntos dão o par (6, 6) com probabilidade $1/36$. Saber o par deve informar o mesmo que saber as duas faces, e a propriedade 3 exige $h(1/36) = h(1/6) + h(1/6)$. Probabilidades de eventos independentes se multiplicam, e informações devem se somar. A função que transforma produto em soma é o logaritmo, e é a propriedade 3 que obriga $h$ a ser um logaritmo; as outras três só fixam o sinal e descartam funções patológicas.

A prova usa o expoente. Toda probabilidade $p \in (0, 1]$ se escreve como $p = e^{-t}$, com $t = \ln(1/p) \geq 0$, e um produto $pq$ vira a soma dos expoentes, $e^{-(s + t)}$. Definindo $g(t) = h(e^{-t})$, a propriedade 3 vira $g(s + t) = g(s) + g(t)$. Pela [equação funcional de Cauchy][w_cauchy], a única função contínua com essa propriedade é $g(t) = c\,t$. Voltando para $p = e^{-t}$:

$$h(p) = -c \ln p = c \ln \frac{1}{p} \label{eq:conteudo-de-informacao-1} $$

em que $c > 0$, porque $h$ decresce. Escolher $c$ é escolher a unidade. Com $c = 1/\ln 2$, uma moeda honesta, $p = 1/2$, vale exatamente 1, a unidade é o _bit_, e sai o conteúdo de informação de Shannon:

$$h(x) = \log_2 \frac{1}{P(x)} \label{eq:conteudo-de-informacao-3} $$

O conteúdo de informação também se chama surpresa; na literatura em inglês, _surprisal_ ou _self-information_.

Uma moeda honesta vale 1 bit, e um resultado com probabilidade 1/1024 vale 10 bits[^shannon]. Com $c = 1$ a unidade é o _nat_, e 1 nat vale $1/\ln 2 = 1.443$ bit.


No dado honesto, cada face vale $\log_2 6 = 2.58$ bits. No viciado, um 6, que sai metade das vezes, vale 1 bit, e um 1, que sai uma vez em 10, vale $\log_2 10 = 3.32$ bits.
{: .ilustracao}

Num target de classificação binária com 10% de positivos, um exemplo positivo vale $\log_2 \frac{1}{1/10} = 3.32$ bits e um negativo vale $\log_2 \frac{1}{9/10} = 0.15$ bit: a classe rara é a que mais informa. Com as duas classes meio a meio, cada rótulo vale 1 bit.
{: .ilustracao}

A entropia de um ensemble é a média do conteúdo de informação dos seus resultados:

$$H(X) = \sum_{x \in \mathcal{A}_X} P(x) \log_2 \frac{1}{P(x)} \label{eq:entropia-1} $$

com a convenção $0 \log_2 (1/0) = 0$. É a [entropia da informação][w_entropia], também chamada de incerteza de $X$, e fica entre dois limites:

$$\boxed{0 \leq H(X) \leq \log_2 \lvert \mathcal{A}_X \rvert} \label{eq:entropia-2} $$

O zero acontece só quando um resultado é certo, e o máximo só quando todos os resultados são igualmente prováveis; a prova do máximo sai da [divergência KL](#divergência-kl-e-informação-mútua), mais abaixo.

O dado honesto está no máximo, $\log_2 6 = 2.58$ bits. O viciado, que concentra metade da probabilidade no 6, fica em 2.16 bits.
{: .ilustracao}

Quantas perguntas de sim ou não são precisas, em média, para descobrir a face de um dado? Cada resposta é um dígito binário, e a sequência de respostas que leva a uma face é uma palavra de código para ela. O melhor esquema de perguntas gasta, em média, entre $H$ e $H + 1$ perguntas[^cover_20q]. Uma pergunta rende no máximo 1 bit, e só rende 1 bit quando as duas respostas são igualmente prováveis.

Com o dado honesto, um esquema ótimo separa primeiro {1, 2} das outras quatro faces. Duas faces saem em 2 perguntas e quatro em 3, e a média é $(2 \cdot 2 + 4 \cdot 3)/6 = 2.67$ perguntas, contra $H = 2.58$ bits. Separar 3 contra 3 na primeira pergunta dá a mesma média; a diferença de 0.08 vem de que 6 faces não se dividem ao meio em todas as perguntas.
{: .ilustracao}

A fórmula $\eqref{eq:entropia-1}$ já existia na mecânica estatística. Em nats, $k_B H$ é a entropia de Gibbs, $S = -k_B \sum_i p_i \ln p_i$, em que $p_i$ é a probabilidade de cada microestado e $k_B$ é a constante de Boltzmann. Com $W$ microestados igualmente prováveis, ela vira a entropia de Boltzmann, $S = k_B \ln W$, que é o teto da $\eqref{eq:entropia-2}$ com $W$ no lugar de $\lvert \mathcal{A}_X \rvert$[^wiki_entropia_termo].

Shannon chamou a sua medida de entropia por causa dessa semelhança de fórmula, e diz isso no artigo de 1948[^shannon]. Uma história mais conhecida atribui o nome a [John von Neumann][w_vonneumann_p], que teria dito a Shannon que usasse "entropia" porque "ninguém sabe o que a entropia realmente é, então num debate você sempre leva vantagem"; ela vem de um relato de Myron Tribus, de 1971[^tribus1971]. Numa entrevista publicada em 1984, Shannon disse ter certeza de que a conversa não aconteceu entre ele e von Neumann[^price1984].

Num target de classificação binária, a entropia é a entropia binária

$$H(p) = p \log_2 \frac{1}{p} + (1 - p) \log_2 \frac{1}{1 - p} \label{eq:entropia-3} $$

em que $p = P(y = 1)$ é a proporção de positivos.

Ela vale 1 bit com as classes meio a meio, o máximo, 0.47 bit com 10% de positivos e 0.08 bit com 1%. Num target de 5 classes, o máximo é $\log_2 5 = 2.32$ bits, com as classes balanceadas; com 60%, 20%, 10%, 5% e 5%, a entropia é 1.67 bit, e com 96% numa classe e 1% em cada outra, 0.32 bit.
{: .ilustracao}

Quanto mais desbalanceado o target, menor a incerteza sobre o rótulo de um exemplo sorteado. A entropia é a média do conteúdo de informação, então a média cai: o positivo vale 3.32 bits, mas o negativo, de 0.15 bit, aparece 9 vezes em 10, e $0.1 \times 3.32 + 0.9 \times 0.15 = 0.47$.
{: .ilustracao}

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 1</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

No desenho da entropia, cada resultado vira um retângulo de largura $P(x)$ e altura $\log_2 \frac{1}{P(x)}$, a surpresa dele, e a soma $\eqref{eq:entropia-1}$ é a área total. Com três resultados de probabilidades $1/2$, $1/4$ e $1/4$, as alturas são 1, 2 e 2 bits:

$$H = \tfrac{1}{2} \cdot 1 + \tfrac{1}{4} \cdot 2 + \tfrac{1}{4} \cdot 2 = 1.5 \text{ bit} \label{eq:entropia-4} $$

O resultado raro é alto e estreito; o comum é baixo e largo. A largura total é sempre 1, e a área só chega ao máximo, $\log_2 \lvert \mathcal{A}_X \rvert$, quando todos os retângulos têm a mesma largura.

As corridas de táxi de Nova York de janeiro a junho de 2016, uma base pública do Kaggle, somam 1 439 986 depois de tirar coordenadas fora da cidade, durações abaixo de 1 minuto ou acima de 4 horas e distâncias fora de 0.1 a 50 km[^lpc_kaggle_nyc_taxi]. A hora do embarque tem 24 resultados. A mais rara é a das 5h, com $P = 0.0102$ e 6.61 bits de surpresa; a mais comum, a das 18h, com $P = 0.0622$ e 4.01 bits. A área dá $H = 4.46$ bits, contra $\log_2 24 = 4.58$ da uniforme, e $2^H = 22.1$: a hora do embarque é tão incerta quanto um sorteio entre 22 horas igualmente prováveis[^script_taxi].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_9.svg" alt="dois painéis de retângulos com largura igual à probabilidade e altura igual à surpresa em bits; em cima, três resultados de probabilidades 1/2, 1/4 e 1/4, com alturas 1, 2 e 2 e área total 1.5 bit; embaixo, as 24 horas do embarque de táxi, com o retângulo estreito e alto das 5h e o largo e baixo das 18h em vermelho, e uma linha pontilhada na altura 4.58 da uniforme" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

#### entropia conjunta e condicional

A entropia conjunta de $X$ e $Y$ é a entropia do ensemble conjunto,

$$H(X, Y) = \sum_{x, y} P(x, y) \log_2 \frac{1}{P(x, y)} \label{eq:entropia-conjunta-e-1} $$

e vale $H(X) + H(Y)$ se, e só se, $X$ e $Y$ são independentes; a prova vem com a [informação mútua](#divergência-kl-e-informação-mútua).

A entropia condicional de $X$ dado um valor $y$ é a entropia da distribuição $P(x \mid y)$. A entropia condicional de $X$ dado $Y$ é a média disso sobre os valores de $y$,

$$H(X \mid Y) = \sum_{y} P(y) \, H(X \mid y) = \sum_{x, y} P(x, y) \log_2 \frac{1}{P(x \mid y)} \label{eq:entropia-conjunta-e-2} $$

e mede quanto de incerteza sobre $x$ sobra, em média, depois de conhecer $y$.

Da regra do produto $P(x, y) = P(x) P(y \mid x)$, tomando o logaritmo, sai a regra da cadeia para o conteúdo de informação, $h(x, y) = h(x) + h(y \mid x)$. Tirando a média, sai a regra da cadeia para a entropia:

$$\boxed{H(X, Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)} \label{eq:entropia-conjunta-e-3} $$

Em palavras, a incerteza do par é a de uma variável mais a que sobra da outra.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 5</summary>

Volta o Exemplo 4: um dado escolhido ao acaso entre o honesto e o viciado, e 10 jogadas. A escolha vale $H(X) = 1$ bit. A conta dá $H(X, Y) = 3.463$ e $H(Y) = 3.055$ bits[^script_numeros]. Pela regra da cadeia, $H(X \mid Y) = 3.463 - 3.055 = 0.408$ bit: as 10 jogadas derrubam a incerteza sobre o dado de 1 bit para 0.41, em média.

Para cada resultado, a queda é outra. Com nenhum 6, $H(X \mid n = 0) = 0.05$ bit: o dado é quase com certeza o honesto. Com três 6, $H(X \mid n = 3) = 0.99$ bit, porque três 6 em 10 são plausíveis nos dois dados. Com cinco 6, $H(X \mid n = 5) = 0.29$ bit, e o viciado tem 95% de chance.

</details>

Só a média tem queda garantida; um resultado isolado pode aumentar a incerteza. O exemplo abaixo é o exercício 8.2 do MacKay, que pede para mostrar isso.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 6</summary>

O exercício pede um caso em que $H(X \mid y)$ passa de $H(X)$ e a média $H(X \mid Y)$ não passa. A solução do MacKay usa a distribuição conjunta do exercício 8.6:

<br/>

| $P(x, y)$ | $x = 1$ | $x = 2$ | $x = 3$ | $x = 4$ | $P(y)$ |
|:--|:--|:--|:--|:--|:--|
| $y = 1$ | 1/8 | 1/16 | 1/32 | 1/32 | 1/4 |
| $y = 2$ | 1/16 | 1/8 | 1/32 | 1/32 | 1/4 |
| $y = 3$ | 1/16 | 1/16 | 1/16 | 1/16 | 1/4 |
| $y = 4$ | 1/4 | 0 | 0 | 0 | 1/4 |
| $P(x)$ | 1/2 | 1/4 | 1/8 | 1/8 | |

<br/>

A marginal $P(x) = (1/2, 1/4, 1/8, 1/8)$ dá

$$H(X) = \tfrac{1}{2} \log_2 2 + \tfrac{1}{4} \log_2 4 + 2 \cdot \tfrac{1}{8} \log_2 8 = \tfrac{7}{4} \text{ bits} \label{eq:entropia-conjunta-e-4} $$

Cada linha dividida por $P(y) = 1/4$ é a distribuição $P(x \mid y)$:

1. a linha 1 dá $(1/2, 1/4, 1/8, 1/8)$, com $H(X \mid y = 1) = 7/4$;
2. a linha 2 dá a mesma distribuição em outra ordem, com $H(X \mid y = 2) = 7/4$;
3. a linha 3 dá a uniforme, com $H(X \mid y = 3) = \log_2 4 = 2$ bits;
4. a linha 4 dá $x = 1$ com certeza, com $H(X \mid y = 4) = 0$.

Ver $y = 3$ aumenta a incerteza sobre $x$, de 7/4 para 2 bits. Na média, porém,

$$H(X \mid Y) = \tfrac{1}{4}\left(\tfrac{7}{4} + \tfrac{7}{4} + 2 + 0\right) = \tfrac{11}{8} \text{ bits} < \tfrac{7}{4} \text{ bits} \label{eq:entropia-conjunta-e-5} $$

porque a linha 4, que zera a incerteza, compensa a linha 3. A prova de que a média nunca sobe está na seção de [informação mútua](#divergência-kl-e-informação-mútua): $H(X \mid Y) \leq H(X)$ sai da desigualdade de Gibbs.

</details>

Um exemplo menor, com um dado só. A variável $X$ é a face, e a variável observada $Y$ diz se saiu 6 ou não. No viciado, $H(X) = 2.16$ bits. Saber que não saiu 6 deixa as faces 1 a 5 igualmente prováveis, e a incerteza sobe para $\log_2 5 = 2.32$ bits; saber que saiu 6 a zera. Cada caso ocorre metade das vezes, e a média é $H(X \mid Y) = 1.16$ bit, abaixo de 2.16. No honesto, saber que não saiu 6 deixa 2.32 bits, abaixo dos 2.58 iniciais: a incerteza do honesto já está no máximo e não tem como subir.
{: .ilustracao}

### divergência KL e informação mútua

O dado viciado dá 6 metade das vezes. Quem acha que o dado é honesto dá 1/6 a cada face. Para essa pessoa, cada 6 tem surpresa $\log_2 6 = 2.58$ bits, mas a surpresa de um 6 para quem conhece o dado é $\log_2 2 = 1$ bit: ela se surpreende demais com a face mais comum.

A [surpresa](#conteúdo-de-informação-e-entropia) $\log_2 \frac{1}{P(x)}$ depende da distribuição que dá a probabilidade, e duas distribuições entram na conta. A verdadeira, $P$, decide quantas vezes cada resultado aparece. O modelo, $Q$, decide a surpresa atribuída a cada resultado. A surpresa média de quem usa $Q$ diante de dados de $P$ é a entropia cruzada, a _cross-entropy_:

$$H(P, Q) = \sum_x P(x) \log_2 \frac{1}{Q(x)} \label{eq:divergencia-de-kullback-4} $$

Com o viciado no papel de $P$ e o honesto no de $Q$, toda face custa 2.58 bits, e $H(P, Q) = 2.58$ bits. Quem conhece o dado paga em média a entropia do viciado, $H(P) = 2.16$ bits. A diferença entre os dois é **o que se paga, em média, por usar o modelo errado**:

$$\sum_x P(x) \log_2 \frac{1}{Q(x)} - \sum_x P(x) \log_2 \frac{1}{P(x)} = \sum_x P(x) \log_2 \frac{P(x)}{Q(x)} \label{eq:divergencia-de-kullback-5} $$

Esse excesso é a entropia relativa (_relative entropy_), ou [divergência de Kullback-Leibler][w_kl] (KL), entre duas distribuições $P$ e $Q$ sobre o mesmo alfabeto:

$$D_{KL}(P \Vert Q) = \sum_x P(x) \log_2 \frac{P(x)}{Q(x)} \label{eq:divergencia-de-kullback-1} $$

Com o dado, $D_{KL}(\text{viciado} \Vert \text{honesto}) = 2.58 - 2.16 = 0.42$ bit.

Cada parcela da soma, $\log_2 \frac{P(x)}{Q(x)}$, tem uma leitura própria. Ela é o logaritmo da razão de verossimilhança (_log-likelihood ratio_) entre as hipóteses "os dados vêm de $P$" e "os dados vêm de $Q$" diante do resultado $x$: quantos bits de evidência $x$ dá a favor de $P$. A KL é a média dessa evidência quando os dados vêm de fato de $P$. [Solomon Kullback][w_kullback] e [Richard Leibler][w_leibler], criptoanalistas do governo americano que fizeram carreira na NSA (_National Security Agency_), a definiram em 1951 com essa leitura, como a informação média por observação para discriminar entre duas hipóteses[^kullback1951]. As duas leituras, bits a mais e evidência média, são a mesma conta, porque $\log_2 \frac{1}{Q(x)} - \log_2 \frac{1}{P(x)} = \log_2 \frac{P(x)}{Q(x)}$.

Em compressão, a leitura é literal: um código com palavras de $\log_2 \frac{1}{Q(x)}$ bits, montado para $Q$, gasta em média $H(P) + D_{KL}(P \Vert Q)$ bits por símbolo de $P$; arredondando as palavras para bits inteiros, gasta menos de 1 bit além disso[^cover_kl].

O código de Huffman montado para o dado viciado dá 1 bit ao 6, 3 bits a três faces e 4 bits às outras duas, e gasta em média 2.20 bits por jogada do viciado, contra a entropia de 2.16. Usado no dado honesto, o mesmo código gasta 3.00 bits por jogada, contra os 2.67 do melhor código para o honesto e os 2.58 da entropia dele. Com palavras de $\log_2 \frac{1}{Q(x)}$ bits, sem arredondar, o gasto seria exatamente $H(\text{honesto})$ $+ D_{KL}(\text{honesto} \Vert \text{viciado})$ $= 2.58 + 0.35 = 2.93$ bits[^script_ilustracoes].
{: .ilustracao}

<div class="ilustracao" markdown="1">

Num target binário com 10% de positivos, quem conhece a proporção paga 3.32 bits por positivo e 0.15 bit por negativo, e a média é a entropia, 0.47 bit. Um modelo que dá 50% a cada classe paga 1 bit por rótulo, qualquer que seja ele.

<br/>

| | positivo (10%) | negativo (90%) | média |
|:--|:--|:--|:--|
| surpresa com $P$ (10%) | 3.32 bits | 0.15 bit | $H(P) = 0.47$ bit |
| surpresa com $Q$ (50%) | 1 bit | 1 bit | $H(P, Q) = 1$ bit |
| diferença ponderada | $0.1 \times (1 - 3.32) = -0.23$ | $0.9 \times (1 - 0.15) = 0.76$ | $D_{KL} = 0.53$ bit |

<br/>

O modelo meio a meio ganha 2.32 bits em cada positivo, porque se surpreende menos com eles, e perde 0.85 bit em cada negativo. Os negativos são 9 vezes mais frequentes, e o saldo é uma perda de 0.53 bit por exemplo.

Em nats, essas médias são a _log loss_ de um classificador que prevê sempre a mesma probabilidade. O modelo de 50% tem _log loss_ $\ln 2 = 0.693$; o de 10% tem 0.325, a entropia do target em nats, e nenhum valor constante faz melhor. A KL é a diferença entre a _log loss_ do modelo e esse piso.

</div>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 2</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A figura mostra a _log loss_ média de todos os modelos constantes: a cross-entropy $H(p, q)$, em bits, contra a probabilidade $q$ que o modelo dá ao positivo, com 10% de positivos nos dados. O mínimo, 0.47 bit, fica em $q = 0.1$, a proporção verdadeira, e a altura de cada barra vermelha até a curva é a $D_{KL}$ daquele $q$.

A curva sobe mais depressa à esquerda do mínimo que à direita. Dar 1% aos positivos custa 0.21 bit de KL, e dar 30% custa 0.17, embora 30% esteja mais longe de 10% que 1%. Subestimar a classe rara é mais caro, porque cada positivo passa a custar $\log_2 100 = 6.64$ bits[^script_ilustracoes].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_23.svg" alt="curva preta da log loss média em bits contra a probabilidade q que o modelo dá ao positivo, de 0 a 0.8, com mínimo 0.47 em q igual a 0.1 marcado em vermelho; linha pontilhada cinza no mínimo; barras verticais vermelhas da linha até a curva, com KL de 0.21 em q igual a 0.01, 0.17 em 0.3 e 0.53 em 0.5" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

Na tabela do target binário, o modelo errado pagou menos que o certo nos positivos: 1 bit contra 3.32. Um modelo pode ganhar em alguns resultados, desde que dê a eles mais probabilidade que $P$. As probabilidades somam 1, e o que sobra para os outros resultados é menos probabilidade, logo mais surpresa. A [desigualdade de Gibbs][w_gibbs] diz que essa troca nunca compensa na média ponderada por $P$:

$$\boxed{D_{KL}(P \Vert Q) \geq 0} \label{eq:divergencia-de-kullback-2} $$

com igualdade só quando $Q = P$. Em palavras: **a cross-entropy $H(P, Q)$ nunca fica abaixo da entropia $H(P)$, e o único modelo que a atinge é o próprio $P$**. Minimizar a _log loss_ empurra $Q$ em direção a $P$, porque só a KL depende do modelo, e o mínimo dela está em $Q = P$. O MacKay a chama de provavelmente a desigualdade mais importante do livro[^mackay]. Ela prova o teto da entropia e $I(X; Y) \geq 0$.

A prova sai de $\ln t \leq t - 1$, que vale para todo $t > 0$, com igualdade só em $t = 1$: a reta $t - 1$ é a tangente do logaritmo em $t = 1$, e o logaritmo, côncavo, fica abaixo de todas as suas tangentes (uma função é côncava quando o gráfico fica acima de toda corda entre dois pontos dele; convexa, quando fica abaixo). Somando sobre os $x$ com $P(x) > 0$:

$$
\begin{aligned}
-D_{KL}(P \Vert Q) &= \sum_x P(x) \log_2 \frac{Q(x)}{P(x)} \\
&\leq \frac{1}{\ln 2} \sum_x P(x) \left( \frac{Q(x)}{P(x)} - 1 \right) \\
&= \frac{1}{\ln 2} \left( \sum_x Q(x) - 1 \right) \leq 0
\end{aligned} \label{eq:divergencia-de-kullback-3}
$$

A desigualdade de Gibbs prova o teto da entropia. Com $U$ a distribuição uniforme sobre $\mathcal{A}_X$, cada termo da KL tem $\log_2 \frac{P(x)}{1/\lvert \mathcal{A}_X \rvert} = \log_2 \lvert \mathcal{A}_X \rvert - \log_2 \frac{1}{P(x)}$, e a média dá

$$H(X) = \log_2 \lvert \mathcal{A}_X \rvert - D_{KL}(P \Vert U) \leq \log_2 \lvert \mathcal{A}_X \rvert \label{eq:divergencia-de-kullback-6} $$

com igualdade só na uniforme[^cover_kl]. A entropia é o teto menos a divergência até a uniforme.

**A divergência não é simétrica** e, por isso, não é uma distância: $D_{KL}(Q \Vert P)$ mede dados de $Q$ com o modelo $P$, outra pergunta.

No target binário, trocar os papéis muda o número: se os rótulos viessem meio a meio e o modelo dissesse 10% de positivos, o excesso seria $D_{KL} = 0.74$ bit, e não 0.53. Com os dois dados, $D_{KL}(\text{honesto} \Vert \text{viciado}) = 0.35$ bit e $D_{KL}(\text{viciado} \Vert \text{honesto}) = 0.42$ bit. Um dado adulterado, com dois 6 e nenhum 1, mostra o caso extremo. O honesto tira 1 uma vez em 6, e o adulterado diz que isso é impossível, então $D_{KL}(\text{honesto} \Vert \text{adulterado})$ é infinita: **um resultado que o modelo dá como impossível tem conteúdo de informação infinito**. A inversa vale 0.33 bit.
{: .ilustracao}

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 3</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

No desenho da divergência, as larguras continuam $P(x)$, porque os dados vêm de $P$, e as alturas passam a ser $\log_2 \frac{1}{Q(x)}$, a surpresa medida pelo modelo. A área nova é o conteúdo médio $\eqref{eq:divergencia-de-kullback-4}$, e o que ela tem a mais que a área de $H(P)$ é $D_{KL}(P \Vert Q)$.

Com $P = (1/2, 1/4, 1/4)$ e $Q = (1/8, 3/8, 1/2)$, as alturas de $Q$ são 3, 1.42 e 1 bits, contra 1, 2 e 2 de $P$. A sobra, retângulo a retângulo:

$$
\begin{aligned}
D_{KL}(P \Vert Q) &= \tfrac{1}{2}(3 - 1) + \tfrac{1}{4}(1.42 - 2) \\
&\quad + \tfrac{1}{4}(1 - 2) \\
&= 1 - 0.15 - 0.25 = 0.60 \text{ bit}
\end{aligned} \label{eq:divergencia-de-kullback-7}
$$

Trocar os papéis troca as larguras e as alturas ao mesmo tempo: as larguras passam a ser $Q$, e as alturas, as surpresas de $P$. A conta vira $\tfrac{1}{8}(1 - 3) + \tfrac{3}{8}(2 - 1.42)$ $+ \tfrac{1}{2}(2 - 1) = 0.47$ bit. **Cada direção pesa as diferenças de surpresa pelas larguras de um lado só, e por isso as duas dão números diferentes.** A parcela de um resultado é grande quando ele é largo no primeiro argumento e alto no segundo, isto é, comum em um e raro no outro.

No táxi, a hora do embarque dá $D_{KL}(\text{útil} \Vert \text{fds}) = 0.16$ bit e $D_{KL}(\text{fds} \Vert \text{útil}) = 0.18$ bit entre dias úteis e fins de semana. A figura mostra a parcela de cada hora. Na primeira direção, o rush das 6h às 9h soma 0.21 bit: às 7h saem 4.7% das corridas de dia útil e 1.6% das de fim de semana. Na segunda, a madrugada de 0h a 4h soma 0.31 bit, mais que o total: às 2h saem 4.0% das corridas de fim de semana e 1.1% das de dia útil. Em cada direção, as maiores parcelas vêm das horas comuns no primeiro argumento[^script_taxi].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_10.svg" alt="três painéis contra a hora do embarque: em cima, a fração das corridas por hora em dia útil, em preto, e no fim de semana, em vermelho, com o fim de semana mais alto de madrugada e o dia útil mais alto das 6h às 9h; no meio, as parcelas de D_KL(útil||fds), positivas em vermelho das 6h às 9h e, menores, das 17h às 22h; embaixo, as de D_KL(fds||útil), positivas em vermelho de 0h a 4h e, pequenas, das 11h às 16h" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 4</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A leitura da KL como evidência média vira um desenho. Rola-se o dado honesto, e a cada jogada soma-se $\log_2 \frac{P_\text{honesto}(x)}{P_\text{viciado}(x)}$: 0.74 bit quando sai de 1 a 5, e $-1.58$ bit quando sai 6. A soma é a evidência acumulada a favor de "honesto". Cada trajetória cinza é um sorteio de 100 jogadas. Elas tremem, mas sobem em média com a inclinação $D_{KL}(\text{honesto} \Vert \text{viciado}) = 0.35$ bit por jogada, a reta vermelha (a média das 20 trajetórias deu 0.39). Juntar 10 bits, uma razão de 1024 para 1, leva em média 28.6 jogadas.

Com os dados do viciado e a evidência a favor de "viciado", a inclinação é $D_{KL}(\text{viciado} \Vert \text{honesto}) = 0.42$ bit, e os 10 bits chegam em 23.6 jogadas. **A assimetria da KL é a diferença entre essas duas inclinações.** Com dados do viciado, a evidência cresce mais depressa, porque cada 6 dá 1.58 bit e o 6 sai metade das vezes.

Cover e Thomas tiram dessa taxa o lema de Chernoff-Stein: fixando em no máximo $\varepsilon$ a chance de rejeitar $P$ quando ela é verdadeira, a menor chance de aceitar $P$ quando os dados vêm de $Q$ cai como $2^{-n D_{KL}(P \Vert Q)}$, com $n$ observações[^cover_stein][^script_ilustracoes].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_22.svg" alt="dois painéis de evidência acumulada em bits contra o número de jogadas, de 0 a 100; em cima, com dados do dado honesto, 20 trajetórias cinza sobem tremendo em torno de uma reta vermelha de inclinação 0.35 bit por jogada; embaixo, com dados do viciado, as trajetórias sobem em torno de uma reta vermelha mais inclinada, 0.42 bit; uma linha pontilhada marca 10 bits" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 5</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Quando o modelo é mais simples que os dados, minimizar cada direção dá um modelo diferente. Aqui $P$ tem duas corcovas, gaussianas de desvio 0.6 centradas em $-2$ e $2$, com metade da massa cada, e $Q$ é uma gaussiana só, ajustada de dois jeitos[^script_ilustracoes]:

1. minimizando $D_{KL}(P \Vert Q)$, sai $\mathcal{N}(0, 2.09^2)$, a gaussiana com a média e a variância de $P$. Os pesos são de $P$, e onde $P$ tem massa e $Q$ dá densidade baixa, a parcela explode; $Q$ se espalha para cobrir as duas corcovas, mesmo pondo massa no vale;
2. minimizando $D_{KL}(Q \Vert P)$, sai $\mathcal{N}(2.00, 0.61^2)$, sobre uma corcova só. Agora os pesos são de $Q$: pôr massa no vale, onde $p(0) = 0.0026$, custa caro, e ignorar a outra corcova não custa nada.

A primeira é a _forward KL_, e o ajuste por ela tende a cobrir toda a massa de $P$, o comportamento chamado _mass-covering_. A segunda é a _reverse KL_, e o ajuste tende a se fixar num modo de $P$, o _mode-seeking_; Tom Minka, seguindo Frey et al., chama as duas de _inclusive_ e _exclusive_[^minka2005]. A figura repete, em uma dimensão, a 10.3 do livro de [Christopher Bishop][w_bishop][^bishop2006]. Cada ajuste é ruim na régua do outro: a gaussiana larga tem $D_{KL}(Q \Vert P) = 1.27$ nats, e a estreita, $D_{KL}(P \Vert Q) = 10.2$ nats.

Um classificador de risco de crédito treinado com _log loss_ está na primeira direção. A _log loss_ média, em nats, é a cross-entropy $\eqref{eq:divergencia-de-kullback-4}$, isto é, $H(P) + D_{KL}(P \Vert Q)$, com $P$ a frequência dos rótulos e $Q$ o modelo, e só a KL depende do modelo[^cover_kl]. Um único mau pagador a quem o modelo dá probabilidade zero leva a log loss ao infinito.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_11.svg" alt="densidade de P com duas corcovas cinza em -2 e 2; uma gaussiana larga tracejada, centrada em 0, que cobre as duas corcovas e o vale, ajustada por min D_KL(P||Q); e uma gaussiana estreita e alta em vermelho, sobre a corcova da direita, ajustada por min D_KL(Q||P)" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

A [informação mútua][w_im] entre $X$ e $Y$ é **quanto a incerteza sobre $x$ cai, em média, quando se conhece $y$**:

$$I(X; Y) = H(X) - H(X \mid Y) \label{eq:informacao-mutua-1} $$

Pela regra da cadeia, $H(X) - H(X \mid Y) = H(X) + H(Y) - H(X, Y)$, expressão simétrica em $X$ e $Y$. Logo $I(X; Y) = I(Y; X)$: **o que $y$ conta sobre $x$ é o mesmo que $x$ conta sobre $y$**.

Escrevendo as três entropias como médias sobre a conjunta:

$$
\begin{aligned}
I(X; Y) &= H(X) + H(Y) - H(X, Y) \\
&= \sum_{x, y} P(x, y) \left[ \log_2 \frac{1}{P(x)} + \log_2 \frac{1}{P(y)} - \log_2 \frac{1}{P(x, y)} \right] \\
&= \sum_{x, y} P(x, y) \log_2 \frac{P(x, y)}{P(x) P(y)}
\end{aligned} \label{eq:informacao-mutua-2}
$$

isto é,

$$\boxed{I(X; Y) = D_{KL}\big(P(x, y) \,\Vert\, P(x) P(y)\big)} \label{eq:informacao-mutua-3} $$

A informação mútua é **a divergência entre a distribuição conjunta e a que haveria se $X$ e $Y$ fossem independentes**. Pela desigualdade de Gibbs, $I(X; Y) \geq 0$, com zero só na independência, e daí $H(X \mid Y) \leq H(X)$: observar $Y$ não aumenta a incerteza em média, como no dado viciado.

Escrevendo $P(x, y) = P(y) P(x \mid y)$, o $P(y)$ se cancela dentro do logaritmo:

$$\sum_{x, y} P(x, y) \log_2 \frac{P(x, y)}{P(x) P(y)} = \sum_y P(y) \sum_x P(x \mid y) \log_2 \frac{P(x \mid y)}{P(x)} \label{eq:informacao-mutua-5} $$

A soma de dentro é a KL entre a posterior $P(x \mid y)$, a crença sobre $x$ depois de ver $y$, e a prior $P(x)$, a crença antes,, e a informação mútua é **quanto, em média, a posterior se afasta da prior**:

$$\boxed{I(X; Y) = \sum_y P(y) \, D_{KL}\big(P(x \mid y) \,\Vert\, P(x)\big)} \label{eq:informacao-mutua-4} $$

<div class="ilustracao" markdown="1">

O MacKay resume essas relações numa figura de áreas (figura 8.1). Com os dois dados e 10 jogadas:

<img class="terco" src="/img/informacao-e-divergencia_5.svg" alt="seis barras horizontais em bits: no alto, H(X, Y) com 3.46; abaixo, H(X) com 1.00, alinhada à esquerda; depois, H(Y) com 3.06, alinhada à direita; na última linha, três trechos lado a lado que somam 3.46: H(X | Y) com 0.41, I(X; Y) com 0.59, onde H(X) e H(Y) se sobrepõem, e H(Y | X) com 2.46" loading="lazy"/>

As três barras de baixo somam $H(X, Y) = 3.46$ bits: $H(X \mid Y) = 0.41$, $I(X; Y) = 0.59$ e $H(Y \mid X) = 2.46$. A informação mútua é o trecho em que $H(X)$ e $H(Y)$ se sobrepõem.

</div>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 6</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

No desenho da $\eqref{eq:informacao-mutua-4}$, cada valor de $y$ dá uma coluna, a posterior $P(x \mid y)$; sem dependência, toda coluna seria igual à prior $P(x)$; a informação mútua é a média ponderada de quanto cada coluna se afasta dela.

No táxi, a velocidade média de uma corrida, a distância em linha reta dividida pela duração, depende da hora do embarque. A mediana é 22.8 km/h às 5h, 10.8 km/h ao meio-dia e 15.3 km/h às 23h. A correlação de Pearson entre hora e velocidade é $-0.11$, porque a velocidade desce de madrugada para a tarde e volta a subir à noite, e a correlação só mede a inclinação de uma reta.

Na figura, a velocidade está cortada em 20 faixas, cada uma com 5% das corridas, então a prior é a uniforme, 0.05 por faixa, e sem dependência a imagem seria um cinza liso. As colunas da madrugada concentram as corridas nas faixas rápidas: a das 5h se afasta 0.94 bit da uniforme, e a do meio-dia, 0.08 bit. Ponderando pelas horas, $I = 0.100$ bit[^script_taxi].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_12.svg" alt="em cima, mapa de cinza da distribuição das faixas de velocidade em cada hora do embarque, com as faixas rápidas escuras de 0h a 6h e uma linha vermelha da velocidade mediana em forma de U, alta de madrugada, baixa das 8h às 18h; embaixo, barras vermelhas da divergência entre a coluna de cada hora e a uniforme, com pico de 0.94 bit às 5h e média de 0.100 bit" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 7</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com 10 jogadas, $I(X; Y) = 1 - 0.408 = 0.592$ bit. A divergência entre a conjunta e o produto das marginais dá o mesmo valor, e a média das divergências entre posterior e prior também[^script_numeros]. Quanto mais jogadas, mais o número de 6 conta sobre o dado.

A informação mútua sobe de 0.09 bit com 1 jogada para 0.59 com 10 e 0.92 com 30, e encosta em $H(X) = 1$ bit com 100 jogadas. **A informação que as jogadas dão sobre o dado nunca passa da que a escolha do dado tem**[^script_informacao].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_4.svg" alt="gráfico em bits contra o número de jogadas N, de 1 a 100 em escala logarítmica: a informação mútua I(X; Y) sobe de 0.09 até encostar na linha pontilhada de H(X), em 1 bit; a entropia condicional H(X | Y) desce de 0.91 até zero; as duas curvas se cruzam entre 7 e 10 jogadas, perto de 0.5 bit" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

### variáveis contínuas

Tudo até aqui usou alfabetos finitos. Para uma variável contínua $X$, a probabilidade de um valor exato é zero, e quem descreve $X$ é a densidade (_probability density_) $f$: a probabilidade de $X$ cair num intervalo pequeno de largura $\Delta$ em torno de $x$ é perto de $f(x)\,\Delta$. A fórmula natural troca a soma da entropia pela integral. O problema é que $f(x)$ não é uma probabilidade: ela pode passar de 1, e $\ln f(x)$ pode ser positivo. Para ver o que a integral mede, aproxima-se $X$ por uma variável discreta e acompanha-se a entropia quando a aproximação melhora.

Fatiando a reta em intervalos de largura $\Delta$, a variável fatiada $X^\Delta$ cai no intervalo $i$ com probabilidade $p_i \approx f(x_i) \, \Delta$, em que $x_i$ é um ponto do intervalo. A entropia dela é uma entropia discreta comum:

$$H(X^\Delta) = -\sum_i f(x_i) \Delta \ln \big( f(x_i) \Delta \big) = -\sum_i f(x_i) \Delta \ln f(x_i) - \ln \Delta \sum_i f(x_i) \Delta \label{eq:informacao-em-variaveis-5} $$

A primeira soma é uma soma de Riemann e tende a uma integral; na segunda, $\sum_i f(x_i) \Delta \to 1$. Sobra

$$H(X^\Delta) \approx -\int f(x) \ln f(x) \, dx - \ln \Delta \label{eq:informacao-em-variaveis-6} $$

e o segundo termo explode quando $\Delta \to 0$. Faz sentido: dizer exatamente qual número real saiu exige infinitos dígitos, e cada vez que $\Delta$ cai pela metade a entropia ganha um bit (seção 11.3 do MacKay).

O termo que explode não depende de $f$, só da régua. A saída é jogá-lo fora e ficar com o resto, a [entropia diferencial][w_hdif][^cover2006]:

$$\boxed{h(X) = -\int f(x) \ln f(x) \, dx} \label{eq:informacao-em-variaveis-1} $$

A mecânica estatística clássica tem o mesmo problema. Contar microestados exige fatiar o espaço de fase em células de volume arbitrário, e a entropia fica definida a menos de uma constante que depende do tamanho da célula; a termodinâmica não sente a constante, porque só usa diferenças e derivadas da entropia[^fitzpatrick_entropia]. A mecânica quântica fixa a célula, com $\delta q \, \delta p$ igual à constante de Planck por grau de liberdade, e é assim que Sackur e Tetrode chegaram, em 1912, à entropia absoluta do gás ideal monoatômico[^grimus2013]. Para uma variável aleatória qualquer não existe essa célula natural, e $h(X)$ fica presa à régua.

Daqui em diante troco $\log_2$ por $\ln$. A base do logaritmo só escolhe a unidade (bits com $\log_2$, nats com $\ln$, e 1 nat vale 1.443 bit, como na seção de [conteúdo de informação](#conteúdo-de-informação-e-entropia)), e o $\ln$ simplifica as contas com densidades da forma $e^{(\cdot)}$, como a gaussiana logo abaixo. É também a unidade dos livros de estatística e das bibliotecas numéricas.

O preço de jogar fora $-\ln \Delta$ é que $h$ herdou a régua. Duas consequências:

1. $h$ pode ser negativa. Para $X \sim \mathcal{N}(\mu, \sigma^2)$, o logaritmo da densidade é $$\ln f(x) = -\tfrac{1}{2} \ln (2 \pi \sigma^2) - \tfrac{(x - \mu)^2}{2 \sigma^2}$$, e a esperança do segundo termo (_expected value_, a média ponderada pela densidade) é $1/2$, porque $\mathbb{E}[(X - \mu)^2] = \sigma^2$. Juntando, $h(X) = \tfrac{1}{2} \ln (2 \pi e \sigma^2)$, negativa para $\sigma < 1/\sqrt{2 \pi e} = 0.242$. Não é informação negativa. A uniforme num intervalo de comprimento $L$ tem $h = \ln L$, e $e^{h}$ é o comprimento da uniforme com a mesma entropia (seção 8.2 do Cover e Thomas). Para $\mathcal{N}(0, 1)$, $e^{h} = \sqrt{2 \pi e} = 4.13$, e o intervalo de $-2.07$ a $2.07$ guarda 96% da massa. Com $\sigma < 0.242$, esse comprimento fica abaixo de 1, a unidade da régua, e $h$ fica negativa.
2. $h$ muda com a unidade. Se $Y = g(X)$, com $g$ bijetora e diferenciável, a mudança de variável dá $f_Y(g(x)) = f_X(x) / \lvert \det J_g(x) \rvert$, e o jacobiano fica dentro do logaritmo:

   $$h(Y) = h(X) + \mathbb{E}\left[ \ln \lvert \det J_g(X) \rvert \right] \label{eq:informacao-em-variaveis-2} $$

   em que $J_g$ é a matriz jacobiana de $g$, a tabela das derivadas parciais $\partial g_i / \partial x_j$. Em uma dimensão, $\lvert \det J_g \rvert$ é só $\lvert g'(x) \rvert$, o fator pelo qual $g$ estica comprimentos perto de $x$; o determinante de uma matriz é o assunto da seção [de uma variável a várias](#de-uma-variável-a-várias).

   Uma altura medida em metros, $X$, vira $Y = 100X$ em centímetros. A derivada de $g(x) = 100x$ vale 100 em todo ponto, e a fórmula dá $h(Y) = h(X) + \ln 100 = h(X) + 4.61$ nats. A altura é a mesma, com a mesma incerteza, e a entropia diferencial subiu 4.61 nats só pela troca de unidade.
   {: .ilustracao}

Com a divergência KL a história é outra. O mesmo truque dos intervalos, aplicado a duas densidades $p$ e $q$, dá

$$D_{KL}(P^\Delta \Vert Q^\Delta) = \sum_i p(x_i) \Delta \ln \frac{p(x_i) \Delta}{q(x_i) \Delta} \to \int p(x) \ln \frac{p(x)}{q(x)} \, dx \label{eq:informacao-em-variaveis-7} $$

O $\Delta$ aparece em cima e embaixo e cancela: nada explode, e nada precisa ser jogado fora. Pelo mesmo motivo a KL não depende da régua. Com a mesma bijeção $g$ aplicada às duas distribuições, $\tilde{p}(g(x)) = p(x) / \lvert \det J_g(x) \rvert$ e $\tilde{q}(g(x)) = q(x) / \lvert \det J_g(x) \rvert$; o jacobiano também cancela na razão, e

$$\boxed{D_{KL}(\tilde{p} \Vert \tilde{q}) = D_{KL}(p \Vert q)} \label{eq:informacao-em-variaveis-3} $$

A informação mútua, que é uma KL, herda as duas propriedades; não por acaso o MacKay diz que é ela a quantidade que importa (seção 11.3).

Por fim, uma ferramenta para as [divergências entre gaussianas](#divergências-entre-gaussianas). Para a gaussiana em $d$ dimensões, $X \sim \mathcal{N}(\mu, \Sigma)$, a mesma conta do item 1 dá

$$\boxed{h(X) = \tfrac{1}{2} \ln \left( (2 \pi e)^d \det \Sigma \right)} \label{eq:informacao-em-variaveis-4} $$

em que $\Sigma$ é a matriz de covariância, construída na seção [de uma variável a várias](#de-uma-variável-a-várias), e $\det \Sigma$ é o seu determinante. A média não entra.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 8</summary>

Um script refaz o caminho da seção[^script_continua]:

1. fatiando $\mathcal{N}(0, 1)$ com $\Delta = 1$, $1/4$, $1/16$ e $1/256$, a entropia discreta sobe de $1.46$ para $6.96$ nats, sem limite, enquanto $H(X^\Delta) + \ln \Delta$ vai de $1.4590$ para $1.4189$, o valor de $h$;
2. a entropia diferencial de $\mathcal{N}(0, \sigma^2)$ vale $1.42$ nats com $\sigma = 1$, zero com $\sigma = 0.242$ e $-1.58$ com $\sigma = 0.05$, igual pela fórmula e pela integral numérica;
3. duas gaussianas em $\mathbb{R}^2$ transformadas pela mesma $y = Ax + b$, com $\lvert \det A \rvert = 0.1$, mantêm a KL em $0.658291$, enquanto a entropia de cada uma cai exatamente $\ln 0.1 = -2.302585$ nats.

</details>

A KL entre duas gaussianas de uma variável tem forma fechada, e é o modelo do caso multidimensional. Sejam $P = \mathcal{N}(\mu_P, \sigma_P^2)$ e $Q = \mathcal{N}(\mu_Q, \sigma_Q^2)$. O logaritmo da razão das densidades é

$$\ln \frac{p(x)}{q(x)} = \ln \frac{\sigma_Q}{\sigma_P} - \frac{(x - \mu_P)^2}{2 \sigma_P^2} + \frac{(x - \mu_Q)^2}{2 \sigma_Q^2} \label{eq:informacao-em-variaveis-8} $$

e a KL é a média disso sob $P$. A média de $(x - \mu_P)^2$ é $\sigma_P^2$, e a de $(x - \mu_Q)^2$ é $\sigma_P^2 + (\mu_P - \mu_Q)^2$, a variância mais o quadrado do deslocamento. Juntando:

$$\boxed{D_{KL}(P \Vert Q) = \ln \frac{\sigma_Q}{\sigma_P} + \frac{\sigma_P^2 + (\mu_P - \mu_Q)^2}{2 \sigma_Q^2} - \frac{1}{2}} \label{eq:informacao-em-variaveis-9} $$

O deslocamento das médias entra medido em desvios de $Q$, $(\mu_P - \mu_Q)^2 / \sigma_Q^2$, e as larguras entram pela razão de variâncias $\lambda = \sigma_P^2 / \sigma_Q^2$: com as médias iguais, a KL vale $\tfrac{1}{2}(\lambda - \ln \lambda - 1)$. As duas peças, o deslocamento medido na régua de $Q$ e a razão de variâncias, são as que a seção [de uma variável a várias](#de-uma-variável-a-várias) transforma em matrizes.

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 7</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com $P = \mathcal{N}(0, 1)$ e $Q = \mathcal{N}(0.5, 0.6^2)$, a $\eqref{eq:informacao-em-variaveis-9}$ dá

$$
\begin{aligned}
D_{KL}(P \Vert Q) &= \ln 0.6 + \frac{1 + 0.25}{2 \cdot 0.36} - \frac{1}{2} \\
&= -0.511 + 1.736 - 0.5 = 0.725 \text{ nat}
\end{aligned} \label{eq:informacao-em-variaveis-10}
$$

e, na outra direção, $\ln \frac{1}{0.6} + \frac{0.36 + 0.25}{2} - \frac{1}{2} = 0.316$ nat. A integral numérica dá os mesmos valores[^script_ilustracoes].

A figura mostra o integrando de cada direção. Em $p \ln \frac{p}{q}$, a maior parte da área vem da cauda esquerda de $P$, perto de $x = -1.2$, onde $P$ ainda tem massa e $Q$, estreita e deslocada para a direita, quase não tem. Em $q \ln \frac{q}{p}$, a massa de $Q$ fica dentro da de $P$, e a área é menor. A parte cinza, negativa, é onde o segundo argumento tem mais densidade que o primeiro; a área total nunca fica negativa, pela desigualdade de Gibbs.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_24.svg" alt="três painéis contra x, de -4 a 4; em cima, a densidade de P, cinza e larga, e a de Q, vermelha, mais estreita e deslocada para a direita; no meio, o integrando p ln(p/q), com uma área vermelha grande à esquerda, perto de x igual a -1.2, e uma área cinza negativa à direita, total 0.73 nat; embaixo, o integrando q ln(q/p), com uma área vermelha à direita e uma cinza à esquerda, total 0.32 nat" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

### comparar duas amostras: jeffreys, PSI, KS e JSD

A KL pede um lado de referência. Para comparar duas amostras sem que nenhuma seja a verdade, soma-se a KL nas duas direções, e sai a divergência de Jeffreys. [Harold Jeffreys][w_jeffreys] a usou em 1946, ao procurar uma distribuição a priori que não mudasse com a troca de parâmetros[^jeffreys1946], e Kullback e Leibler chamaram de "divergência" essa soma[^kullback1951]:

$$J(P, Q) = D_{KL}(P \Vert Q) + D_{KL}(Q \Vert P) = \int (p - q) \ln \frac{p}{q} \label{eq:jeffreys-e-a-soma-das-duas-1} $$

O PSI (_population stability index_, índice de estabilidade da população) é a medida que o crédito usa para ver se a população mudou. Ele compara a distribuição do score, ou de uma variável, na amostra em que o modelo foi desenvolvido com a distribuição na produção: se o público mudou, o modelo pode estar fora do domínio em que foi treinado. O nome aparece em Karakoulas (2004), e o livro de _scorecards_ de Siddiqi o popularizou, para o score e para cada variável[^taplin2019]. **O PSI é a Jeffreys calculada sobre bins:**

$$\boxed{\mathrm{PSI} = \sum_i (p_i - q_i) \ln \frac{p_i}{q_i} = D_{KL}(p \Vert q) + D_{KL}(q \Vert p)} \label{eq:jeffreys-e-a-soma-das-duas-3} $$

em que $p_i$ e $q_i$ são as frações de cada conjunto no bin $i$. Cada parcela é $\geq 0$, porque $p_i - q_i$ e $\ln(p_i / q_i)$ têm o mesmo sinal, e um bin vazio de um lado só dá PSI infinito.

Os cortes usuais (abaixo de 0.1, nenhuma mudança relevante; de 0.1 a 0.25, mudança pequena; acima de 0.25, mudança grande) vêm de livros de crédito como o de Lewis, sem justificativa estatística[^dupisanie2023]. Yurdakul e Naranjo mostram que, sem _drift_ nenhum, $(1/n + 1/m)^{-1} \, \mathrm{PSI}$ segue aproximadamente uma qui-quadrado com $B - 1$ graus de liberdade, com $n$ e $m$ os tamanhos das amostras e $B$ o número de bins. A média do PSI sem drift é então $(1/n + 1/m)(B - 1)$, e o corte certo depende dos três números[^lpc_yurdakul].

A mesma fórmula, com bons e maus pagadores no lugar de desenvolvimento e produção, é o IV (_information value_, valor de informação), a medida do poder de separação de uma variável num scorecard[^siddiqi2005]. O fator logarítmico de cada parcela, $\ln(p_i / q_i)$, é o WOE (_weight of evidence_, peso da evidência), nome do logaritmo da razão de verossimilhança que [Alan Turing][w_turing] e [I. J. Good][w_good] usaram em Bletchley Park, em 1941, contra as cifras alemãs; Turing mostrou a Good que o WOE esperado nunca é negativo, a desigualdade de Gibbs com outro nome[^good1979].

O valor do PSI depende dos bins. Com bins de largura $\Delta$, o PSI é a Jeffreys da variável fatiada, como na seção de [variáveis contínuas](#variáveis-contínuas): o $\Delta$ cancela na razão, mas a contagem em cada bin, com uma amostra finita, não. Dois métodos clássicos escolhem quantos bins um histograma de $n$ pontos deve ter:

1. **Sturges** (1926)[^sturges1926]: $k = 1 + \log_2 n$ classes. O original fixa a largura em $C = R / (1 + 3.322 \log_{10} n)$, com $R$ a amplitude, e o arredondamento para cima é convenção posterior;
2. **Freedman e Diaconis** (1981)[^freedman1981]: largura $\Delta = 2 \cdot \mathrm{IQR} \cdot n^{-1/3}$, com $\mathrm{IQR}$ (_interquartile range_) a amplitude interquartil, a distância entre os quantis de 25% e 75%.

Sturges só depende de $n$ e supõe uma forma perto da normal; Freedman-Diaconis olha a dispersão e cresce como $n^{1/3}$. Uma combinação comum fica com a menor das duas larguras, isto é, com mais bins.

Para 500 pontos de uma normal padrão, Sturges dá 10 bins, Freedman-Diaconis dá largura $0.3758$ e 16 bins, e a combinação fica com 16.
{: .ilustracao}

O teste de [Kolmogorov-Smirnov][w_ks] (KS) de duas amostras dispensa os bins. [Andrei Kolmogorov][w_kolmogorov] propôs em 1933 a comparação de uma amostra com uma distribuição dada[^kolmogorov1933], e [Nikolai Smirnov][w_smirnov], em 1939, a de duas amostras entre si[^smirnov1939]. O teste de duas amostras compara as funções de distribuição empíricas pelo maior afastamento vertical, $\sup_z \lvert F_m(z) - G_n(z) \rvert$, sem forma paramétrica, para distribuições contínuas[^lehmann2005]. Ele olha uma variável de cada vez.

O PSI herda o defeito da KL: um bin vazio de um lado só o leva ao infinito. A [divergência de Jensen-Shannon][w_jsd] (JSD), que Lin propôs em 1991 para ter uma divergência sempre finita[^lin1991], evita isso comparando cada distribuição com a mistura $M = \tfrac{1}{2}(P + Q)$, que tem massa onde $P$ ou $Q$ têm:

$$\mathrm{JSD}(P, Q) = \tfrac{1}{2} D_{KL}(P \Vert M) + \tfrac{1}{2} D_{KL}(Q \Vert M) \label{eq:jensen-shannon-e-limitada-por-1} $$

Por isso ela é sempre finita, e tem até um teto, que sai da informação mútua. Seja $Z$ uma moeda honesta que escolhe de qual distribuição $X$ é sorteado. A marginal de $X$ é $M$, e pela média das divergências entre posterior e prior da seção de [informação mútua](#divergência-kl-e-informação-mútua),

$$I(X; Z) = \tfrac{1}{2} D_{KL}(P \Vert M) + \tfrac{1}{2} D_{KL}(Q \Vert M) = \mathrm{JSD}(P, Q) \label{eq:jensen-shannon-e-limitada-por-2} $$

Como a informação mútua não passa da entropia de nenhuma das duas variáveis, e $H(Z) = \ln 2$:

$$\boxed{0 \leq \mathrm{JSD}(P, Q) \leq \ln 2} \label{eq:jensen-shannon-e-limitada-por-3} $$

O nome e as cotas são de Lin[^lin1991], embora a mesma quantidade apareça antes com outros nomes, e $\sqrt{\mathrm{JSD}}$ é uma métrica[^endres2003]. O nome junta Jensen, da desigualdade que prova $\mathrm{JSD} \geq 0$ (a entropia é côncava, e a da mistura não fica abaixo da média das entropias), e Shannon, da entropia.

Entre gaussianas, a JSD não tem forma fechada: $M$ é uma mistura, e a entropia de uma mistura de gaussianas não tem fórmula. Um limitante superior sai da [desigualdade de Jensen][w_jensen] aplicada à função convexa $\operatorname{softplus}(u) = \ln(1 + e^u)$:

1. a definição de $M$ dá

   $$D_{KL}(P \Vert M) = \mathbb{E}_P\left[ \ln \frac{2p}{p + q} \right] = \ln 2 - \mathbb{E}_P\left[ \operatorname{softplus}(\ln q - \ln p) \right] \label{eq:jensen-shannon-e-limitada-por-4} $$

2. a softplus é convexa, então $$\mathbb{E}_P[\operatorname{softplus}(U)] \geq \operatorname{softplus}(\mathbb{E}_P U)$$, e $$\mathbb{E}_P[\ln q - \ln p] = -D_{KL}(P \Vert Q)$$;
3. logo $$D_{KL}(P \Vert M) \leq \ln 2 - \ln\left(1 + e^{-D_{KL}(P \Vert Q)}\right)$$, e o mesmo vale trocando $P$ e $Q$.

Tirando a média dos dois lados:

$$\mathrm{JSD}(P, Q) \leq \ln 2 - \tfrac{1}{2} \ln\left(1 + e^{-D_{KL}(P \Vert Q)}\right) - \tfrac{1}{2} \ln\left(1 + e^{-D_{KL}(Q \Vert P)}\right) \label{eq:jensen-shannon-e-limitada-por-5} $$

O limitante vale para quaisquer $P$ e $Q$, e é útil entre gaussianas porque as duas KL têm forma fechada.[^durrieu2012] Com deslocamento pequeno, o limitante vale cerca de $J/4$, e a JSD verdadeira, cerca de $J/8$: o limitante superestima por um fator 2. Com deslocamento grande, os dois encostam em $\ln 2$.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 9</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Seja $P = \mathcal{N}(0, 1)$ e $Q = \mathcal{N}(\mu, 1)$, com $\mu$ de 0 a 6. As duas KL valem $\mu^2 / 2$, a Jeffreys vale $\mu^2$, a JSD sai por integração numérica, e o limitante, da fórmula $\eqref{eq:jensen-shannon-e-limitada-por-5}$.

Com $\mu = 1$, a JSD vale $0.1114$ e o limitante, $0.2191$. Com $\mu = 0.1$, a JSD vale $0.0012$ e o limitante, $0.0025$, o dobro. Com $\mu = 6$, a JSD vale $0.6893$ e o limitante, $0.6931$, enquanto a KL já está em $18$ e a Jeffreys em $36$[^script_divergencias].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_6.svg" alt="gráfico em nats contra o deslocamento mu, de 0 a 6: a KL e a Jeffreys sobem como parábolas e saem do gráfico antes de mu igual a 2; o limitante softplus, tracejado, e a JSD numérica sobem e encostam na linha pontilhada de ln 2, com o limitante sempre acima da JSD" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 8</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Um modelo de risco de crédito dá a cada cliente um score; aqui, 20 mil clientes de desenvolvimento com média 600 e desvio 50. A produção chega de quatro jeitos, e o PSI usa os 10 decis do desenvolvimento como bins, exceto no último cenário, com bins fixos de 20 pontos[^script_ilustracoes]:

<br/>

| Cenário da produção | PSI | JSD | KS | p-valor do KS |
|:--|:--|:--|:--|:--|
| média 15 pontos acima, 20 mil clientes | 0.083 | 0.0103 | 0.121 | $4 \times 10^{-129}$ |
| sem drift, 200 clientes | 0.041 | 0.0051 | 0.056 | 0.54 |
| média 2 pontos acima, 1 milhão de clientes | 0.0021 | 0.0003 | 0.019 | $1 \times 10^{-6}$ |
| 3% dos clientes entre 320 e 340, bin vazio no desenvolvimento | $\infty$ | 0.0109 | 0.030 | $3 \times 10^{-8}$ |

<br/>

Uma leitura por linha da tabela:

1. um deslocamento de 0.3 desvio fica abaixo de 0.1, o corte de alerta do PSI, enquanto o teste KS o rejeita com p-valor de $10^{-129}$;
2. 200 clientes sem drift nenhum dão PSI de 0.041, metade do deslocamento real. É o piso de ruído de Yurdakul e Naranjo: $(1/200 + 1/20\,000) \times 9 = 0.045$;
3. com 1 milhão de clientes, 2 pontos de deslocamento, irrelevantes para qualquer decisão, saem com p-valor de $10^{-6}$;
4. a cauda nova leva ao infinito o PSI e a $D_{KL}(\text{produção} \Vert \text{desenvolvimento})$, enquanto a JSD fica em 0.0109, num teto de $\ln 2 = 0.69$, e o KS em 0.030, num teto de 1.

O resumo de cada medida:

<br/>

| Medida | Vê | Ponto fraco |
|:--|:--|:--|
| PSI | mudança de massa entre bins, nas duas direções | depende dos bins; bin vazio dá infinito; piso de ruído com amostra pequena |
| KL | o mesmo, com uma referência fixa | assimétrica; infinita com valor novo |
| JSD | o mesmo, sempre finita, teto $\ln 2$ | depende dos bins; perto do teto, deixa de separar mudança forte de extrema |
| KS | maior distância entre as funções de distribuição, sem bins | uma variável por vez; pouco sensível às caudas; p-valor sempre pequeno com amostra grande |

<br/>

As fraquezas da JSD e do KS estão na comparação de métodos de drift do NannyML[^nannyml_drift]; as do PSI, em Yurdakul e Naranjo[^lpc_yurdakul].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_16.svg" alt="quatro histogramas de score de 300 a 850, desenvolvimento em cinza e produção em contorno vermelho: média 15 pontos acima, com PSI 0.083 e KS 0.121; sem drift com 200 clientes, contorno serrilhado, PSI 0.041; média 2 pontos acima com 1 milhão de clientes, curvas sobrepostas, PSI 0.002; e 3% dos clientes numa barra isolada entre 320 e 340, com PSI infinito e JSD 0.0109" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 9</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

O táxi dá um caso real. Cada dia de janeiro a junho de 2016 é comparado com janeiro inteiro pela distribuição da hora do embarque, em 24 bins. A mediana é de 7 986 corridas por dia, e a do PSI, 0.062. Dos 26 domingos, 25 passam de 0.1 sem que nada tenha mudado, contra 1 dos 130 dias úteis, porque janeiro mistura dias úteis e fins de semana, e o domingo tem outro perfil de hora, o da Ilustração 3.

Em 23 de janeiro, um sábado, uma nevasca levou o governo do estado a proibir a circulação de veículos na cidade por volta do meio-dia[^wiki_nevasca2016]. Saíram 1 617 corridas, nenhuma depois das 18h: 6 bins vazios. Para não dividir por zero, soma-se um $\varepsilon$ às frações, e o PSI do dia passa a depender dele: 5.33 com $\varepsilon = 10^{-6}$, 3.78 com $10^{-4}$ e 1.88 com $10^{-2}$. A JSD do mesmo dia é 0.42 bit, sem $\varepsilon$ nenhum, num teto de 1 bit[^script_taxi].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_17.svg" alt="dois painéis contra a data, de janeiro a julho de 2016; em cima, o PSI diário da hora do embarque em escala logarítmica, a maioria dos dias entre 0.02 e 0.3, com linhas pontilhadas em 0.1 e 0.25 e dois pontos vermelhos isolados, 5.33 e 1.42, nos dias 23 e 24 de janeiro da nevasca; embaixo, a JSD diária em bits, quase zero em todos os dias, com os mesmos dois pontos vermelhos em 0.42 e 0.11, abaixo da linha do teto de 1 bit" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

## multidimensional

<p class="topico">vetores e matrizes</p>

Até aqui, cada observação era um número. Um cliente de crédito chega com renda, idade, dívida e score ao mesmo tempo, e uma corrida de táxi, com distância, duração e hora. A observação passa a ser um vetor, e a variância passa a ser uma matriz.

### de uma variável a várias

Cada objeto da parte unidimensional tem uma versão para vetores. A tabela dá a correspondência, e o resto da seção constrói cada linha.

<br/>

| Uma variável | Várias variáveis |
|:--|:--|
| média $\mu = \mathbb{E}[x]$ | vetor de médias $\mu = \mathbb{E}[x]$ |
| variância $\sigma^2$ | matriz de covariância $\Sigma$ |
| padronização $(x - \mu)/\sigma$ | _whitening_ $L^{-1}(x - \mu)$ |
| $(x - \mu)^2 / \sigma^2$ | distância de Mahalanobis ao quadrado |
| intervalo $\mu \pm \sigma$ | elipsoide de 1 desvio |
| fator $\lvert a \rvert$ de $y = a x$ | fator $\lvert \det A \rvert$ de $y = A x$ |
| $h = \tfrac{1}{2} \ln (2 \pi e \sigma^2)$ | $h = \tfrac{1}{2} \ln ((2 \pi e)^d \det \Sigma)$ |
| razão de variâncias | autovalores de $\Sigma_Q^{-1} \Sigma_P$ |
| correlação | cosseno entre vetores |

<br/>

#### média, covariância e combinações lineares

Com uma variável, a variância é a média do quadrado do desvio, $\sigma^2 = \mathbb{E}[(x - \mu)^2]$, em que $\mathbb{E}$ é a esperança (_expectation_), a média ponderada pelas probabilidades. Com um vetor $x = (x_1, \dots, x_d)$, o desvio $x - \mu$ é um vetor, e o "quadrado" que guarda tudo é o produto externo (_outer product_) $(x - \mu)(x - \mu)^\top$, uma matriz $d \times d$ cuja entrada $(i, j)$ é $(x_i - \mu_i)(x_j - \mu_j)$. A média dessas matrizes é a covariância:

$$\Sigma = \mathbb{E}\big[(x - \mu)(x - \mu)^\top\big], \qquad \Sigma_{ij} = \operatorname{Cov}(x_i, x_j) \label{eq:de-uma-variavel-a-varias-1} $$

em que $^\top$ é a transposta, que troca linhas por colunas. A diagonal tem a variância de cada variável, e fora dela ficam as covariâncias entre pares. A matriz é simétrica, $\Sigma_{ij} = \Sigma_{ji}$.

Um ponto com desvio $(1, 2)$ dá a matriz de linhas $(1, 2)$ e $(2, 4)$: variância 1 na primeira variável, 4 na segunda e covariância 2. A covariância de uma nuvem é a média dessas matrizes, uma por ponto.
{: .ilustracao}

Uma combinação linear $a^\top x = a_1 x_1 + \dots + a_d x_d$ é de novo uma variável de um número só. O desvio dela é $a^\top (x - \mu)$, o quadrado do desvio é $a^\top (x - \mu)(x - \mu)^\top a$, e a média dá

$$\operatorname{Var}(a^\top x) = a^\top \Sigma a, \qquad \operatorname{Cov}(A x + b) = A \Sigma A^\top \label{eq:de-uma-variavel-a-varias-2} $$

em que $A$ é uma matriz qualquer e $b$ um vetor fixo; e a segunda repete a conta com duas linhas $a_i$ e $a_j$ de $A$: a entrada $(i, j)$ é $a_i^\top \Sigma a_j$.

Com $\Sigma$ de linhas $(4, 2)$ e $(2, 3)$ e $a = (1, -1)$, $\operatorname{Var}(x_1 - x_2) = 4 - 2 \cdot 2 + 3 = 3$, menos que $4 + 3 = 7$, porque as duas variáveis andam juntas e a diferença cancela parte do movimento.
{: .ilustracao}

Uma variância nunca é negativa, então $a^\top \Sigma a \geq 0$ para todo $a$. Uma matriz simétrica com essa propriedade se chama semidefinida positiva (_positive semidefinite_, PSD); com $a^\top \Sigma a > 0$ para todo $a \neq 0$, definida positiva. Toda covariância é PSD, e a Ilustração 11 mostra o que acontece com uma matriz que não é.

#### padronização, whitening e Mahalanobis

Com uma variável, $z = (x - \mu)/\sigma$ tem média 0 e variância 1. Com um vetor, dividir por $\sigma$ vira multiplicar pela inversa de uma "raiz" de $\Sigma$: uma matriz $L$ com $L L^\top = \Sigma$. Pela $\eqref{eq:de-uma-variavel-a-varias-2}$, $z = L^{-1}(x - \mu)$ tem covariância $L^{-1} \Sigma L^{-\top} = I$, a identidade: variáveis sem correlação e de variância 1. A operação é o _whitening_, e a escolha mais barata de $L$ é o fator da [decomposição de Cholesky][w_cholesky], triangular inferior (zeros acima da diagonal). [André-Louis Cholesky][w_alcholesky], oficial de artilharia e geodesista francês, criou a fatoração para resolver à mão as equações de mínimos quadrados dos levantamentos de terreno, com menos contas que a eliminação de Gauss; ele morreu em combate em 1918, e um colega, o comandante Benoît, publicou o método em 1924[^benoit1924]. Há infinitas outras raízes, e cada uma dá um _whitening_ diferente, todos com covariância $I$[^kessy2018].

Depois do _whitening_, a distância euclidiana ao centro é a [distância de Mahalanobis][w_mahal]:

$$\lVert z \rVert^2 = (x - \mu)^\top L^{-\top} L^{-1} (x - \mu) = (x - \mu)^\top \Sigma^{-1} (x - \mu) \label{eq:de-uma-variavel-a-varias-3} $$

o análogo de $(x - \mu)^2 / \sigma^2$. [Prasanta Chandra Mahalanobis][w_pcmahal], fundador do Instituto Indiano de Estatística, a propôs nos anos 1930 para comparar medidas antropométricas de populações da Índia, numa forma que não depende das unidades de cada medida; a versão geral é de 1936[^mahalanobis1936].

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com $\Sigma$ de diagonal 1 e fora da diagonal 0.8, o fator de Cholesky tem linhas $(1, 0)$ e $(0.8, 0.6)$. Na figura, os três pontos vermelhos estão perto do centro em distância euclidiana, entre 1.34 e 1.41, mas a nuvem os mede de outro jeito:

1. $(1, 1)$, ao longo da nuvem, está a 1.05 desvio;
2. $(1, -1)$, atravessado à nuvem, está a 3.16 desvios;
3. $(-1.2, -0.6)$ está a 1.34.

Depois de $L^{-1}$, a elipse vira um círculo, e a distância euclidiana de cada ponto passa a ser o número ao lado dele[^script_multidimensional].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_27.svg" alt="dois painéis; à esquerda, nuvem cinza correlacionada inclinada para cima, com a elipse de 1 desvio e três pontos vermelhos rotulados 1.05, 3.16 e 1.34; à direita, a mesma nuvem depois de L inverso, redonda, com o círculo de raio 1 e os mesmos três pontos nas distâncias 1.05, 3.16 e 1.34 do centro" loading="lazy"/>

</div>
</div>
</div>
</div>

#### a gaussiana em várias dimensões

A densidade de várias variáveis sai da de uma em três passos[^deisenroth2020]:

1. a gaussiana padronizada de uma variável tem densidade $(2 \pi)^{-1/2} e^{-z^2/2}$;
2. com $d$ cópias independentes, a densidade conjunta é o produto, $(2 \pi)^{-d/2} e^{-\lVert z \rVert^2 / 2}$, e as curvas de nível são esferas, porque só $\lVert z \rVert$ aparece;
3. fazendo $x = \mu + L z$, a $\eqref{eq:de-uma-variavel-a-varias-3}$ troca $\lVert z \rVert^2$ pela Mahalanobis, e a mudança de variável divide a densidade por $\lvert \det L \rvert = \sqrt{\det \Sigma}$, o fator de volume da próxima subseção.

Juntando:

$$\boxed{p(x) = \frac{1}{(2 \pi)^{d/2} \sqrt{\det \Sigma}} \exp\left( -\tfrac{1}{2} (x - \mu)^\top \Sigma^{-1} (x - \mu) \right)} \label{eq:de-uma-variavel-a-varias-4} $$

Com $d = 1$ e $\Sigma = \sigma^2$, é a gaussiana de sempre. As esferas de $z$ viram elipsoides em $x$ (hiperelipsoides, com $d > 3$), com eixos nas direções que a [teoria espectral](#teoria-espectral) encontra.

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em cima, a gaussiana padrão de uma variável: o intervalo $\mu \pm \sigma$ guarda 68.3% da massa. Embaixo, a de duas variáveis com variâncias 1 e correlação 0.8, como superfície. A altura máxima é $1/(2 \pi \sqrt{0.36}) = 0.265$, e as curvas de nível projetadas no chão são as elipses de 1 desvio, em vermelho, e de 2 desvios, em cinza. A elipse é estreita porque a correlação de 0.8 deixa pouca variância na direção $(1, -1)$: 0.2, contra 1.8 na direção $(1, 1)$[^script_multidimensional].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_25.svg" alt="em cima, a densidade gaussiana de uma variável com a faixa de mu menos sigma a mu mais sigma em vermelho, 68.3 por cento; embaixo, a densidade de duas variáveis correlacionadas como superfície tridimensional em tons de cinza, em forma de crista inclinada, com duas elipses projetadas no chão, a de 1 desvio em vermelho e a de 2 desvios em cinza" loading="lazy"/>

</div>
</div>
</div>
</div>

#### o determinante é um volume

Com uma variável, $y = a x$ estica comprimentos pelo fator $\lvert a \rvert$. Com vetores, $y = A x$ leva o cubo de lado 1 num paralelepípedo, e o volume dele é $\lvert \det A \rvert$: o determinante de uma matriz quadrada é o volume, com sinal, do paralelepípedo formado pelas colunas dela[^deisenroth2020]. É por isso que a densidade da $\eqref{eq:de-uma-variavel-a-varias-4}$ é dividida por $\sqrt{\det \Sigma}$: a probabilidade se conserva, e se os volumes crescem por esse fator, a densidade cai pelo mesmo fator. O mesmo $\lvert \det A \rvert$ é o $\lvert \det J_g \rvert$ da mudança de variável da seção de [variáveis contínuas](#variáveis-contínuas), com $g(x) = A x$.

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Para uma covariância $3 \times 3$ com variâncias 2, 1 e 0.5, o fator de Cholesky $A$ leva o cubo cinza no paralelepípedo vermelho, de volume $\det A = 0.78 = \sqrt{\det \Sigma}$, com $\det \Sigma = 0.61$. O elipsoide de 1 desvio dessa gaussiana é a imagem da esfera de raio 1 e tem volume $\tfrac{4}{3} \pi \cdot 0.7785 = 3.26$[^script_multidimensional].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_28.svg" alt="cubo unitário cinza translúcido em três dimensões e, sobre ele, um paralelepípedo vermelho translúcido, mais comprido no eixo x1 e achatado no x3, de volume 0.78" loading="lazy"/>

</div>
</div>
</div>
</div>

#### muitas dimensões

A massa dentro do elipsoide de $k$ desvios é a probabilidade de $\lVert z \rVert^2 \leq k^2$. A soma de $d$ quadrados de gaussianas padronizadas segue a qui-quadrado com $d$ graus de liberdade (_chi-squared_), e a conta muda com a dimensão:

<br/>

| $d$ | 1 desvio | 2 desvios | 3 desvios |
|:--|:--|:--|:--|
| 1 | 0.683 | 0.954 | 0.997 |
| 2 | 0.393 | 0.865 | 0.989 |
| 3 | 0.199 | 0.739 | 0.971 |
| 5 | 0.037 | 0.451 | 0.891 |
| 10 | 0.0002 | 0.053 | 0.468 |
| 100 | 0 | 0 | 0 |

<br/>

**A regra 68-95-99.7 só vale em uma dimensão.** Com 10 variáveis, o elipsoide de 3 desvios guarda 47% da massa. O comprimento típico de $z$ é $\sqrt{d}$, e quase toda a massa de uma gaussiana em muitas dimensões fica numa casca fina nesse raio, longe do centro, que é onde a densidade é máxima[^bishop_casca]. Num modelo de crédito com 100 variáveis, quase nenhum cliente está perto da média em todas ao mesmo tempo.

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em cima, o elipsoide de 1 desvio da covariância $3 \times 3$ da subseção anterior, com os três eixos principais em vermelho; os semieixos são as raízes dos autovalores, 1.58, 0.75 e 0.66. Embaixo, a massa dentro dos elipsoides de 1, 2 e 3 desvios contra a dimensão: a curva vermelha, de 1 desvio, cai de 0.68 a quase zero antes de $d = 10$[^script_multidimensional].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_26.svg" alt="em cima, elipsoide em malha cinza em três dimensões, alongado e inclinado, com três eixos vermelhos; embaixo, três curvas da massa de probabilidade contra a dimensão d de 1 a 30: dentro de 1 desvio, em vermelho, cai de 0.68 a quase zero antes de d igual a 10; dentro de 2 desvios, preta, e de 3 desvios, cinza tracejada, caem mais devagar" loading="lazy"/>

</div>
</div>
</div>
</div>

#### entropia e KL de gaussianas

A entropia diferencial da gaussiana de uma variável, $\tfrac{1}{2} \ln (2 \pi e \sigma^2)$, vira $\tfrac{1}{2} \ln ((2 \pi e)^d \det \Sigma)$, a $\eqref{eq:informacao-em-variaveis-4}$: a variância vira o determinante, o volume da nuvem.

A KL de uma variável, a $\eqref{eq:informacao-em-variaveis-9}$, tem duas peças, e cada uma ganha uma versão com matrizes na [KL entre gaussianas](#a-kl-entre-gaussianas):

1. o deslocamento medido em desvios de $Q$, $(\mu_P - \mu_Q)^2 / \sigma_Q^2$, vira a Mahalanobis do deslocamento na régua de $Q$, $\delta^\top \Sigma_Q^{-1} \delta$;
2. a razão de variâncias $\lambda$ vira uma razão por direção: os autovalores de $\Sigma_Q^{-1} \Sigma_P$, que a teoria espectral interpreta adiante.

Com as médias iguais, a KL entre gaussianas é a soma de KLs de uma variável, uma por direção, $\tfrac{1}{2} \sum_i (\lambda_i - \ln \lambda_i - 1)$. Com $\Sigma_Q$ de linhas $(2, 1)$ e $(1, 1)$ e $\Sigma_P$ de linhas $(4.25, 0.25)$ e $(0.25, 0.25)$, as razões são 4 e 0.25, e a KL vale $0.807 + 0.318 = 1.125$ nats.

#### correlação é cosseno

Centrando e padronizando cada variável, as $n$ observações dela formam um vetor de $\mathbb{R}^n$, e a correlação de Pearson entre duas variáveis é o cosseno do ângulo entre os dois vetores. Correlação 1 é ângulo zero; correlação zero, ângulo reto. A matriz de correlação é a tabela desses cossenos, uma [matriz de Gram][w_gram], e por isso é semidefinida positiva; a Ilustração 14 mostra uma tabela de "correlações" que nenhum conjunto de vetores realiza.

### teoria espectral

A matriz simétrica $S$ de linhas $(2, 1)$ e $(1, 2)$, que pode ser uma covariância, dá a forma quadrática (_quadratic form_) $x^\top S x$ $= 2 x_1^2 + 2 x_1 x_2 + 2 x_2^2$, um número para cada vetor $x$. O termo cruzado $2 x_1 x_2$ mistura as duas direções. Girando os eixos 45°, com $u = (x_1 + x_2)/\sqrt{2}$ e $v = (x_2 - x_1)/\sqrt{2}$, a forma vira $3 u^2 + v^2$, sem termo cruzado: duas direções independentes, cada uma com a sua escala. A pergunta da teoria espectral é se sempre existe uma rotação assim. Para toda matriz simétrica real, existe.

As direções que a matriz não gira, só estica, são os autovetores (_eigenvectors_): $S u = \lambda u$, em que o fator $\lambda$ é o autovalor (_eigenvalue_). O _eigen_ vem do alemão, "próprio". No exemplo, $(1, 1)$ sai multiplicado por 3, e $(-1, 1)$, por 1.

A teoria nasceu da mecânica, não das matrizes. [Euler][w_leuler] mostrou, em trabalho lido em 1751 e publicado em 1760, que todo corpo rígido tem eixos principais de rotação, e [Lagrange][w_lagrange] viu que esses eixos são os autovetores da matriz de inércia. Lagrange e Laplace levaram a mesma conta às pequenas oscilações dos planetas, e a estabilidade do sistema solar passou a depender de as raízes de uma equação algébrica serem reais. [Cauchy][w_acauchy] provou em 1829 que elas são reais para toda matriz simétrica e que uma rotação a deixa diagonal; o problema dele era maximizar $x^\top A x$ com $x^\top x = 1$[^hawkins1975].

Lord [Rayleigh][w_rayleigh], em _The Theory of Sound_ (1877), estimou frequências de vibração com o quociente que leva o nome dele[^rayleigh1877]. [David Hilbert][w_hilbert] chamou os autovalores de _Eigenwerte_ em 1904 e usou _Spektrum_ em 1906, para formas quadráticas em infinitas variáveis[^mactutor_eigen][^hilbert1906]. Ele pensava no teorema dos eixos principais de um elipsoide em dimensão infinita; uns vinte anos depois, a mecânica quântica mostrou que as linhas espectrais do átomo são autovalores de um operador, e o nome coincidiu por sorte[^wiki_spectral]. John von Neumann estendeu a teoria aos operadores e a fez a base matemática da mecânica quântica, por volta de 1930[^wiki_spectral]. A ordem histórica é o inverso da dos cursos: primeiro a equação das frequências, no século XVIII; depois os determinantes, por volta de 1830; e só no fim do século XIX a álgebra de matrizes[^mactutor_eigen].

Os resultados abaixo usam a mesma $S$ de linhas $(2, 1)$ e $(1, 2)$, com autovalores 3 e 1 e autovetores $u_1 = (1, 1)/\sqrt{2}$ e $u_2 = (-1, 1)/\sqrt{2}$.

#### autovalores, autovetores e a decomposição

Se $S$ é simétrica e real, todo autovalor é real, e autovetores de autovalores diferentes são perpendiculares. A segunda parte tem prova de uma linha: $\lambda_1 \, u_2^\top u_1 = u_2^\top S u_1 = (S u_2)^\top u_1 = \lambda_2 \, u_2^\top u_1$, e com $\lambda_1 \neq \lambda_2$ sobra $u_2^\top u_1 = 0$. Em $2 \times 2$, os autovalores são as raízes de $\det(S - \lambda I) = 0$, e o discriminante dessa equação de grau 2, para $S$ de linhas $(a, b)$ e $(b, c)$, é $(a - c)^2 + 4 b^2$, que nunca é negativo: as raízes são sempre reais. Uma matriz simétrica estica o plano ao longo de duas direções perpendiculares e não gira nada; uma rotação por um ângulo que não seja 0° nem 180° não tem direção parada, e os autovalores dela são complexos.

Juntando os autovetores nas colunas de uma matriz $U$, ortogonal (colunas de comprimento 1, perpendiculares entre si, de modo que $U^\top U = I$), sai o [teorema espectral][w_espectral] (_spectral theorem_):

$$\boxed{S = U \Lambda U^\top = \sum_i \lambda_i \, u_i u_i^\top} \label{eq:teoria-espectral-1} $$

em que $\Lambda = \operatorname{diag}(\lambda_i)$. Cada $u_i u_i^\top$ é a projeção sobre a reta de $u_i$: aplicada a um vetor, devolve só a componente dele nessa direção. Para aplicar $S$ a um vetor, decompõe-se o vetor nas direções $u_i$, multiplica-se cada pedaço por $\lambda_i$ e soma-se. Lida da direita para a esquerda, a fatoração faz o mesmo em três passos: $U^\top$ gira o vetor até os eixos de $S$, $\Lambda$ estica cada eixo, e $U$ gira de volta. O círculo de raio 1 vira uma elipse com eixos nas colunas de $U$ e semieixos $\lambda_i$; numa covariância, a elipse de 1 desvio tem os mesmos eixos e semieixos $\sqrt{\lambda_i}$, porque cada autovalor é a variância ao longo do seu eixo.

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

As duas peças de $S$ são $3 u_1 u_1^\top$, de linhas $(1.5, 1.5)$ e $(1.5, 1.5)$, e $u_2 u_2^\top$, de linhas $(0.5, -0.5)$ e $(-0.5, 0.5)$, e a soma dá $S$. Cada peça leva o círculo pontilhado num segmento vermelho, de meio-comprimento 3 ao longo de $u_1$ e 1 ao longo de $u_2$; a soma leva o círculo na elipse preta. Com $v = (1, 0)$, as peças dão $(1.5, 1.5)$ e $(0.5, -0.5)$, e a soma é $S v = (2, 1)$[^script_multidimensional].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_30.svg" alt="círculo pontilhado cinza de raio 1 e elipse preta inclinada a 45 graus com semieixos 3 e 1; dois segmentos vermelhos, um longo ao longo da diagonal (1, 1) e um curto ao longo de (-1, 1); setas do vetor v igual a (1, 0) em cinza, das peças 3 u1 u1 transposto v e u2 u2 transposto v em vermelho e da soma S v igual a (2, 1) em preto" loading="lazy"/>

</div>
</div>
</div>
</div>

#### o quociente de Rayleigh e o sinal dos autovalores

O quociente de Rayleigh (_Rayleigh quotient_) $R(v) = v^\top S v / v^\top v$ é a altura da forma quadrática ao longo da direção $v$. Escrevendo $v$ na base dos autovetores, com coordenadas $y_i$, ele vira $\sum_i \lambda_i y_i^2 / \sum_i y_i^2$, uma média ponderada dos autovalores com pesos $y_i^2$. Média ponderada não passa do maior termo nem fica abaixo do menor: o máximo de $R$ é o maior autovalor, atingido no autovetor dele, e o mínimo é o menor. Com $v = (1, 0)$, os pesos são $\tfrac{1}{2}$ e $\tfrac{1}{2}$, e $R = 2$; com $v = (2, 1)$, os pesos são 0.9 e 0.1, e $R = 2.8$; com $v = u_1$, $R = 3$. É o problema de Cauchy de 1829 e o princípio de Rayleigh de 1877.

O sinal dos autovalores decide a forma de $z = x^\top S x$. Nos eixos principais, $z = \lambda_1 u^2 + \lambda_2 v^2$, e cada $\lambda$ diz se a superfície sobe ou desce ao longo do seu eixo. Com todos os autovalores positivos, a superfície é uma tigela e a matriz é definida positiva; com autovalores de sinais opostos, é uma sela; com algum negativo, há direções em que a forma é negativa. **Uma matriz simétrica é semidefinida positiva se, e só se, todos os autovalores são $\geq 0$.** Uma covariância nunca é sela; se for singular, com um autovalor zero, a tigela vira uma calha.

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em cima, $z = x^\top S x$ para a $S$ desta seção, com autovalores 3 e 1: uma tigela. Embaixo, a matriz de linhas $(1, 2)$ e $(2, 1)$, com autovalores 3 e $-1$ e os mesmos autovetores: uma sela, que sobe ao longo de $(1, 1)$ e desce ao longo de $(-1, 1)$. A curva vermelha é a forma sobre o círculo de raio 1, isto é, o quociente de Rayleigh; os pontos pretos, nos autovetores, são o máximo e o mínimo dela, os autovalores[^script_multidimensional].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_29.svg" alt="duas superfícies tridimensionais em cinza; em cima, uma tigela, z igual a x transposto S x com autovalores 3 e 1; embaixo, uma sela, com autovalores 3 e -1; em cada uma, a curva vermelha da forma quadrática sobre o círculo unitário e quatro pontos pretos nos autovetores, onde a curva atinge o máximo e o mínimo" loading="lazy"/>

</div>
</div>
</div>
</div>

#### traço, determinante e funções de matriz

O traço, a soma da diagonal, e o determinante não mudam quando se giram os eixos, e na base dos autovetores a matriz é diagonal. Logo $\operatorname{Tr} S = \sum_i \lambda_i$ e $\det S = \prod_i \lambda_i$: com a $S$ desta seção, $4 = 3 + 1$ e $3 = 3 \times 1$. O círculo de raio 1 vira uma elipse de semieixos 3 e 1, de área $3 \pi$: o determinante é o fator de área.

Para $A$ simétrica, $A = U \Lambda U^\top$, e uma função de matriz é $f(A) = U \operatorname{diag}(f(\lambda_i)) U^\top$: a raiz quadrada, o logaritmo (que exige todo $\lambda_i > 0$) e a exponencial são todas assim. Com o determinante como produto dos autovalores,

$$\boxed{\ln \det A = \sum_i \ln \lambda_i = \operatorname{Tr} \ln A = 2 \sum_i \ln L_{ii}} \label{eq:funcoes-de-matriz-agem-nos-1} $$

em que $L$ é o fator de Cholesky de $A$ definida positiva. A última forma é a usada na prática, porque evita o produto dos autovalores, que transborda ou zera em dimensão alta.

Como $\det A = \det L \det L^\top$ e o determinante de uma triangular é o produto da diagonal, $\det A = \prod_i L_{ii}^2$, e daí a última forma da $\eqref{eq:funcoes-de-matriz-agem-nos-1}$.

Com $A$ de linhas $(4, 2)$ e $(2, 2)$, as colunas formam um paralelogramo de área $4 \cdot 2 - 2 \cdot 2 = 4$. O fator de Cholesky tem linhas $(2, 0)$ e $(1, 1)$, e $2(\ln 2 + \ln 1) = \ln 4$. Os autovalores, $3 \pm \sqrt{5}$, isto é, 5.236 e 0.764, têm produto 4.
{: .ilustracao}

Com a $S$ desta seção, $S^{1/2} = \sqrt{3} \, u_1 u_1^\top + u_2 u_2^\top$ tem linhas $(1.366, 0.366)$ e $(0.366, 1.366)$, e o quadrado dela devolve $S$. A inversa, $\tfrac{1}{3} u_1 u_1^\top + u_2 u_2^\top$, tem linhas $(0.667, -0.333)$ e $(-0.333, 0.667)$, e o logaritmo, $\ln 3 \, u_1 u_1^\top$, tem todas as entradas 0.549, com traço $\ln 3 = \ln \det S$. A raiz entrada por entrada, de linhas $(\sqrt{2}, 1)$ e $(1, \sqrt{2})$, não serve: o quadrado dela tem linhas $(3, 2.83)$ e $(2.83, 3)$.
{: .ilustracao}

#### a lei de inércia e os autovalores generalizados

A [lei de inércia de Sylvester][w_sylvester], de 1852[^sylvester1852], diz que trocar $S$ por $C^\top S C$, com $C$ inversível, muda os autovalores, mas não quantos são positivos, negativos ou nulos. Uma mudança linear de coordenadas pode esticar e entortar a tigela, mas não a vira do avesso: tigela continua tigela, e sela continua sela.

Com $C$ de linhas $(1, 1)$ e $(0, 2)$, a sela de linhas $(1, 2)$ e $(2, 1)$ vira a matriz de linhas $(1, 5)$ e $(5, 13)$, com autovalores $-0.81$ e $14.81$: ainda um de cada sinal. A tigela $S$ vira uma matriz com autovalores 0.79 e 15.21, os dois positivos.
{: .ilustracao}

Duas formas quadráticas ao mesmo tempo, como as covariâncias $\Sigma_P$ e $\Sigma_Q$ de duas gaussianas, também se diagonalizam juntas. O _whitening_ de $Q$ transforma o elipsoide dela numa esfera; depois, uma rotação alinha o elipsoide de $P$ aos eixos, e a rotação não estraga a esfera. Nos eixos finais, $P$ é a esfera de $Q$ esticada por $\sqrt{\lambda_i}$ em cada eixo, e os $\lambda_i$ são os autovalores de $\Sigma_Q^{-1} \Sigma_P$, chamados autovalores generalizados (_generalized eigenvalues_) do par: as razões entre a variância de $P$ e a de $Q$ em cada direção, com o maior e o menor sendo o máximo e o mínimo dessa razão.

Com o par da seção anterior, os autovalores generalizados são 4 e 0.25: numa direção, $P$ tem variância 4 vezes a de $Q$ (desvio 2 vezes); na outra, um quarto. São as razões que deram a KL de 1.125 nats em [entropia e KL de gaussianas](#entropia-e-kl-de-gaussianas).
{: .ilustracao}

#### componentes principais

[Karl Pearson][w_kpearson] procurou, em 1901, a reta mais próxima de uma nuvem de pontos[^pearson1901], e [Harold Hotelling][w_hotelling] chamou de componentes principais, em 1933, as direções que ela define[^hotelling1933]. A [análise de componentes principais][w_pca] (PCA, _principal component analysis_) procura a direção unitária $v$ que maximiza a variância da projeção, $\operatorname{Var}(v^\top x) = v^\top \Sigma v$. Pelo quociente de Rayleigh, é o autovetor do maior autovalor, e a variância capturada é esse autovalor. A segunda componente maximiza a mesma coisa entre as direções perpendiculares à primeira, e assim por diante. Maximizar a variância ao longo da reta é o mesmo que minimizar a soma dos quadrados das distâncias até ela, pelo teorema de Pitágoras, e por isso Pearson e Hotelling chegaram à mesma direção.

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 10</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

No táxi, o logaritmo da distância (em km) e o da duração (em s) têm covariância

$$S = \begin{pmatrix} 0.752 & 0.502 \\ 0.502 & 0.529 \end{pmatrix} \label{eq:dados-faltantes-e-regularizacao-2} $$

e correlação 0.80. O autovalor maior, 1.155, tem o autovetor $(0.780, 0.626)$, a 38.7° do eixo da distância; o menor, 0.126, fica no eixo perpendicular. As setas vermelhas têm comprimento $\sqrt{1.155} = 1.07$ e $\sqrt{0.126} = 0.35$, os semieixos da elipse de 1 desvio, numa razão de 3 para 1[^script_taxi].

A elipse é a régua da [distância de Mahalanobis](#distância-de-mahalanobis). Os pontos A e B estão à mesma distância euclidiana do centro, 1, mas A está no eixo longo e B no curto: em desvios, A está a $1/\sqrt{1.155} = 0.93$, e B, a $1/\sqrt{0.126} = 2.82$. A é uma corrida mais longa e mais demorada que a típica, na proporção da nuvem; B percorre mais e demora menos que a típica, e é ela que destoa.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_13.svg" alt="nuvem cinza de 4 mil corridas de táxi com ln distância no eixo horizontal e ln duração no vertical, inclinada para cima; elipses pretas de 1 e 2 desvios; duas setas vermelhas a partir do centro, a longa a 38.7 graus e a curta perpendicular; o ponto A no eixo longo, com Mahalanobis 0.93, e o ponto B no eixo curto, com 2.82" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

### estatística multivariada

As divergências entre gaussianas, na seção seguinte, só veem os dados pela média e pela covariância estimadas. Esta seção junta o que é preciso saber dessas estimativas: como a covariância se calcula, quando ela deixa de ser uma covariância e como consertá-la.

#### covariância e correlação

Com $n$ observações $x_1, \dots, x_n \in \mathbb{R}^p$ de média $\bar{x}$, a covariância amostral é

$$S = \frac{1}{n - \text{ddof}} \sum_{k=1}^{n} (x_k - \bar{x})(x_k - \bar{x})^\top \label{eq:covariancia-e-correlacao-1} $$

em que ddof (_delta degrees of freedom_, o nome do parâmetro no NumPy) é o que se tira de $n$ no denominador, 0 ou 1. Tirar 1 compensa a média: $\bar{x}$ sai dos mesmos dados, os desvios $x_k - \bar{x}$ somam zero, e só $n - 1$ deles variam livremente. Com ddof = 0 sai o estimador de máxima verossimilhança sob um modelo normal, cuja média é $(n - 1)/n$ vezes a variância verdadeira; com ddof = 1 (correção de Bessel), o estimador é não viesado para amostras iid (independentes e identicamente distribuídas). O padrão muda entre bibliotecas: `np.var` divide por $n$, e `np.cov` e o pandas (`.var()`, `.cov()`) dividem por $n - 1$.

A [correlação de Pearson][w_pearson] é $r_{ij} = S_{ij} / \sqrt{S_{ii} S_{jj}}$, e o ddof se cancela. Com $D = \operatorname{diag}(\sqrt{S_{11}}, \dots, \sqrt{S_{pp}})$ e $R$ a matriz de correlações, $S = D R D$.

A covariância é semidefinida positiva porque, para qualquer vetor $v$,

$$\boxed{v^\top S v = \frac{1}{n - \text{ddof}} \sum_{k} \left( v^\top (x_k - \bar{x}) \right)^2 \geq 0} \label{eq:covariancia-e-correlacao-2} $$

isto é, $v^\top S v$ é a variância amostral da combinação $v^\top x$.

A [correlação de Spearman][w_spearman] é a de Pearson calculada sobre os postos, e capta qualquer relação monótona. Para a normal bivariada, ela vale $\rho_S = \frac{6}{\pi} \arcsin(\rho / 2)$, que difere de $\rho$ em até $0.018$, perto de $\rho = 0.594$[^lu2024].

#### dados faltantes e regularização

Com dados faltantes, a deleção por pares calcula cada $S_{ij}$ só com as linhas em que $i$ e $j$ foram observados. Cada entrada sai de um conjunto de linhas diferente, não há uma única matriz de dados centrada por trás de $S$, e a conta acima deixa de valer: $S$ pode ter autovalor negativo[^higham2002].

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 10</summary>

Três variáveis em três blocos de 200 linhas: o primeiro observa só $(x, y)$, com correlação $0.9$; o segundo, só $(x, z)$, com $-0.9$; o terceiro, só $(y, z)$, com $0.9$. Nenhuma matriz de correlação aceita esses três valores juntos, e a covariância por pares sai com autovalores $-0.7076$, $1.5393$ e $1.891$. A decomposição de Cholesky falha. Um piso de autovalores em $0.0091$ (1% da variância média) a torna definida positiva, mas muda as variâncias da diagonal de $(0.964, 0.833, 0.926)$ para $(1.215, 1.063, 1.162)$[^script_multivariada].

</details>

Com $S = U \Lambda U^\top$, a decomposição da [teoria espectral](#teoria-espectral), três regularizações comuns mexem só nos autovalores e mantêm os autovetores:

1. **ridge**, $S + \lambda I$, soma $\lambda$ a todos os autovalores;
2. **encolhimento de Ledoit e Wolf**[^ledoit2004], uma média ponderada entre $S$ e $m I$, com $m = \operatorname{Tr}(S)/p$: cada autovalor vira $\alpha m + (1 - \alpha) \lambda_i$, com a intensidade $\alpha \in [0, 1]$ escolhida pelos dados. Ledoit e Wolf trabalhavam com carteiras de ações, em que a covariância amostral de centenas de ativos tem erro grande[^ledoit2004honey]. O peso $\alpha$ é a fração do quadrado da distância entre $S$ e $m I$ que se atribui a ruído amostral, e o ruído se mede pela dispersão das matrizes $x_k x_k^\top$ de uma observação só em torno de $S$;
3. **piso de autovalores**, $U \operatorname{diag}(\max(\lambda_i, \varepsilon)) U^\top$, que só muda os autovalores abaixo de $\varepsilon$; com $\varepsilon = 0$, é a matriz semidefinida mais próxima na norma de Frobenius[^higham2002].

No Exemplo 10, o ridge que leva o menor autovalor ao mesmo piso soma $0.7167$ a todos: os autovalores $1.5393$ e $1.891$ viram $2.256$ e $2.6077$. O piso deixa esses dois como estavam. Nos três casos as entradas da matriz mudam, inclusive as variâncias da diagonal.
{: .ilustracao}

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 11</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Uma matriz simétrica só é uma covariância possível se $v^\top S v \geq 0$ para todo $v$, porque $v^\top S v$ seria a variância da combinação $v^\top x$, como na $\eqref{eq:covariancia-e-correlacao-2}$. O painel de baixo mostra essa variância para cada direção $v = (\cos \theta, \sin \theta)$.

A matriz de diagonal 1 e fora da diagonal 1.2 diz que $x_1$ e $x_2$ têm variância 1 e covariância 1.2, uma correlação de 1.2, impossível. Os autovalores são 2.2, na direção $(1, 1)$, e $-0.2$, na direção $(1, -1)$: a combinação $(x_1 - x_2)/\sqrt{2}$ teria variância $-0.2$, o mergulho da curva vermelha em 135°.

O painel de cima mostra a curva $x^\top A x = 1$ para $A = S$ e para as três regularizações. Para uma matriz definida positiva, ela é uma elipse de semieixos $1/\sqrt{\lambda_i}$; com um autovalor negativo, a equação na direção dele não tem solução, e a curva se abre numa hipérbole. As três regularizações levam o autovalor negativo a 0.1 e fecham a hipérbole[^script_ilustracoes]:

1. o ridge soma 0.3 aos dois autovalores, que vão a 2.5 e 0.1, e a diagonal vai a 1.3;
2. Ledoit-Wolf, com $\alpha = 0.25$ e $m = 1$, leva os autovalores a $0.25 + 0.75 \cdot 2.2 = 1.9$ e 0.1, e mantém a diagonal em 1, porque preserva o traço;
3. o piso só troca o $-0.2$ por 0.1, e a diagonal vai a 1.15.

O eixo longo depende só do autovalor menor, igual nas três, e as três elipses quase coincidem. Elas diferem no eixo curto e, mais visivelmente, na diagonal.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_14.svg" alt="dois painéis; em cima, no plano x1 por x2, a hipérbole vermelha de x transposto S x igual a 1 e três elipses quase coincidentes, alongadas na direção (1, -1), das regularizações ridge, Ledoit-Wolf e piso; embaixo, a variância v transposto A v contra a direção de 0 a 180 graus, com a curva vermelha de S abaixo de zero perto de 135 graus e as três curvas regularizadas acima de zero" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

#### distância de mahalanobis

A [distância de Mahalanobis][w_mahal], apresentada na seção [de uma variável a várias](#de-uma-variável-a-várias), é o primeiro termo da KL entre gaussianas. Ela mede o afastamento de $x$ em relação a uma nuvem de média $\mu$ e covariância $\Sigma$:

$$d_M^2(x) = (x - \mu)^\top \Sigma^{-1} (x - \mu) = \sum_{i=1}^{p} \frac{y_i^2}{\lambda_i}, \qquad y_i = u_i^\top (x - \mu) \label{eq:distancia-de-mahalanobis-1} $$

em que $u_i$ e $\lambda_i$ são os autovetores e autovalores de $\Sigma$. Cada direção é medida em unidades do seu desvio-padrão; com $\Sigma = I$, é a distância euclidiana. Uma direção de variância quase zero na referência faz qualquer desvio nela valer muito, e é isso que vai fazer a KL entre gaussianas explodir, [mais adiante](#a-kl-entre-gaussianas). Com o fator de Cholesky, $d_M^2$ é a norma ao quadrado do vetor depois do _whitening_, a $\eqref{eq:de-uma-variavel-a-varias-3}$, calculada sem inverter $\Sigma$.

### divergências entre gaussianas

Quando um conjunto de dados é resumido por média e covariância, a gaussiana $\mathcal{N}(\mu, \Sigma)$ é a escolha que menos supõe: entre todas as distribuições com média e covariância dadas, ela é a de maior entropia diferencial, a $\eqref{eq:informacao-em-variaveis-4}$[^cover_maxent]. Qualquer outra forma acrescentaria informação que os dois resumos não têm. Comparar dois conjuntos vira, então, comparar duas gaussianas. A KL entre elas tem forma fechada, e cada termo tem uma leitura; traço e determinante estão na [teoria espectral](#teoria-espectral), e a distância de Mahalanobis, em [de uma variável a várias](#de-uma-variável-a-várias).

#### a KL entre gaussianas

Sejam $P = \mathcal{N}(\mu_P, \Sigma_P)$ e $Q = \mathcal{N}(\mu_Q, \Sigma_Q)$ em $\mathbb{R}^d$, com $\delta = \mu_Q - \mu_P$ e $A = \Sigma_Q^{-1}$. O logaritmo da razão das densidades é

$$\ln p(x) - \ln q(x) = \tfrac{1}{2} (x - \mu_Q)^\top A (x - \mu_Q) - \tfrac{1}{2} (x - \mu_P)^\top \Sigma_P^{-1} (x - \mu_P) + \tfrac{1}{2} \ln \frac{\det \Sigma_Q}{\det \Sigma_P} \label{eq:a-kl-entre-gaussianas-tem-1} $$

e a KL é a esperança disso sob $P$. Termo a termo, usando que $z^\top B z = \operatorname{Tr}(B z z^\top)$ e que $\mathbb{E}_P[(x - \mu_P)(x - \mu_P)^\top] = \Sigma_P$. A primeira identidade é a propriedade cíclica do traço: $z^\top B z$ é um número, isto é, uma matriz 1 por 1 igual ao próprio traço, e $\operatorname{Tr}(z^\top (B z)) = \operatorname{Tr}((B z) z^\top)$. O ganho é que $z$ sai do meio do produto e se junta em $z z^\top$, e a esperança passa a agir só nesse fator, cuja média é a covariância.

Com $B$ de linhas $(2, 1)$ e $(1, 3)$ e $z = (1, 2)$, $z^\top B z = 18$. Do outro lado, $B z z^\top$ tem linhas $(4, 8)$ e $(7, 14)$, e o traço é $4 + 14 = 18$.
{: .ilustracao}

Os três termos:

1. o segundo termo tem esperança $\operatorname{Tr}(\Sigma_P^{-1} \Sigma_P) = d$;
2. no primeiro, $x - \mu_Q = (x - \mu_P) - \delta$, o termo cruzado tem média zero, e sobra $\operatorname{Tr}(A \Sigma_P) + \delta^\top A \delta$;
3. o log-determinante é constante.

Juntando:

$$\boxed{D_{KL}(P \Vert Q) = \tfrac{1}{2} \left[ \delta^\top \Sigma_Q^{-1} \delta + \operatorname{Tr}(\Sigma_Q^{-1} \Sigma_P) + \ln \frac{\det \Sigma_Q}{\det \Sigma_P} - d \right]} \label{eq:a-kl-entre-gaussianas-tem-2} $$

O primeiro termo é o quadrado da distância de Mahalanobis entre as médias, medida na métrica de $Q$. Os outros três só dependem das covariâncias: com $\lambda_1, \dots, \lambda_d$ os autovalores de $\Sigma_Q^{-1} \Sigma_P$, eles somam $\tfrac{1}{2} \sum_i (\lambda_i - \ln \lambda_i - 1)$, e cada parcela é $\geq 0$, com zero só em $\lambda_i = 1$. A KL é assimétrica porque a métrica é a de $Q$.

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 12</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em duas dimensões, $P = \mathcal{N}(0, I)$, e $Q$ tem média $\delta = (0, 1)$ e desvios 1 em $x_1$ e 0.5 em $x_2$. O deslocamento é o mesmo nas duas direções da KL, mas a régua muda:

1. em $D_{KL}(P \Vert Q)$, $\delta$ é medido nas elipses de $Q$, em vermelho, e o centro de $P$ cai na elipse de 2 desvios de $Q$: $\delta^\top \Sigma_Q^{-1} \delta = 4$;
2. em $D_{KL}(Q \Vert P)$, a régua é a de $P$, em cinza, e o centro de $Q$ cai na elipse de 1 desvio: $\delta^\top \Sigma_P^{-1} \delta = 1$.

Com os termos de covariância, $D_{KL}(P \Vert Q) = 2.81$ nats e $D_{KL}(Q \Vert P) = 0.82$[^script_ilustracoes].

A covariância tem a mesma assimetria, escrita na parcela $\lambda - \ln \lambda - 1$, em que $\lambda$ é a razão entre a variância de $P$ e a de $Q$ numa direção. A parcela é a distância vertical entre a reta $\lambda - 1$ e a curva $\ln \lambda$, a mesma tangente da prova da desigualdade de Gibbs. Ela é zero em $\lambda = 1$ e cresce dos dois lados, mas não por igual: $Q$ estreito demais, com $\lambda = 4$, dá parcela 1.61, e $Q$ largo demais, com $\lambda = 1/4$, dá 0.64; com o fator $\tfrac{1}{2}$ da KL, 0.81 e 0.32 nats. Com $\lambda = 10$ e $1/10$, as parcelas são 6.70 e 1.40. Em $D_{KL}(P \Vert Q)$, um modelo estreito que deixa dados de fora custa mais que um largo que sobra, a mesma preferência da Ilustração 5.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_15.svg" alt="dois painéis; em cima, círculos cinza de 1 e 2 desvios de P centrados na origem e elipses vermelhas achatadas de 1 e 2 desvios de Q centradas em (0, 1), com uma seta delta da origem ao centro de Q; o centro de P cai na elipse de 2 desvios de Q e o centro de Q cai no círculo de 1 desvio de P; embaixo, a curva lambda menos ln lambda menos 1 em escala logarítmica de lambda, com mínimo zero em 1 e pontos vermelhos de 0.64 em 1/4 e 1.61 em 4" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

A pergunta prática seguinte é qual variável mudou, e para respondê-la é preciso repartir a KL entre as variáveis. Os termos de média e de traço são somas sobre elas:

$$\delta^\top A \delta = \sum_i \delta_i (A \delta)_i, \qquad \operatorname{Tr}(A \Sigma_P) = \sum_i (A \Sigma_P)_{ii} \label{eq:so-dois-termos-se-dividem-por-1} $$

Essa divisão é natural, mas não única: outras divisões somam o mesmo total. O log-determinante nem isso tem. Ele é o logaritmo do produto dos autovalores, os autovalores misturam as variáveis, e qualquer divisão dele por variável é uma convenção. Repartir igualmente soma a mesma constante a todas as variáveis e não diz nada sobre qual mudou. As parcelas de cada variável podem ser negativas, embora a soma seja $\geq 0$.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 11</summary>

Em 3 variáveis, $P$ tem média zero e covariância com correlações $0.6$, $0.3$ e $0.5$. $Q$ desloca a média da variável 1 em $0.5$, perde a correlação entre as variáveis 2 e 3 e tem desvio-padrão $1.5$ vezes maior na variável 3. Com $c_i$ igual à soma das três parcelas da variável $i$ menos $1/2$ (a parte do $-d$):

<br/>

| Variável | Média | Traço | Log-det (repartido) | $c_i$ |
|:--|:--|:--|:--|:--|
| 1 | 0.2273 | 0.5273 | 0.1578 | 0.4124 |
| 2 | 0 | 0.5545 | 0.1578 | 0.2124 |
| 3 | 0 | 0.2586 | 0.1578 | $-0.0836$ |

<br/>

A soma dá $0.541208$, igual à forma fechada; Monte Carlo com 400 mil pontos dá $0.5395 \pm 0.0015$. A variável 3, a única com variância mudada, tem parcela negativa, e a variável 2, que não mudou nada sozinha, tem parcela positiva, porque perdeu a correlação com a 3. O termo de média da variável 1 vale $0.4545 / 2 = 0.2273$, e não $\tfrac{1}{2} \cdot 0.25 = 0.125$, a conta que ignora as correlações ($0.25 = \delta_1^2 / \Sigma_{Q,11}$): a métrica de $Q$ leva as correlações em conta[^script_decomposicao_kl].

</details>

Se $\Sigma_Q$ é singular, como quando uma variável é constante na referência, $Q$ vive num subespaço de medida zero, e se $P$ põe massa fora dele a KL é infinita, como no caso discreto da seção de [divergência de kullback-leibler](#divergência-kl-e-informação-mútua). Na base dos autovetores $v_j$ de $\Sigma_Q$, com autovalores $\lambda_j$:

$$D_{KL}(P \Vert Q) = \tfrac{1}{2} \sum_j \left[ \frac{(v_j^\top \delta)^2 + v_j^\top \Sigma_P v_j}{\lambda_j} + \ln \lambda_j \right] - \tfrac{1}{2} \ln \det \Sigma_P - \tfrac{d}{2} \label{eq:a-kl-explode-quando-a-1} $$

Um piso, $\lambda_j \to \max(\lambda_j, \lambda_{\min})$, torna a conta finita, mas a direção cortada ainda contribui com $\frac{(v_j^\top \delta)^2 + v_j^\top \Sigma_P v_j}{2 \lambda_{\min}}$: o deslocamento de média e a variância atual entram juntos, e o valor cresce como $1/\lambda_{\min}$.

No script do Exemplo 11, com a variável 3 zerada na referência, a média deslocada em 0.5 nessa variável e $\lambda_{\min} = 0.0067$, a KL vai a $90.89$; o termo de média da variável 3 dá $18.75$ e o de traço, $75.00$.
{: .ilustracao}

Para gaussianas, os log-determinantes das duas direções têm sinais opostos e se cancelam. A Jeffreys fica só com médias e traços, que se repartem por variável, e perde o termo que não se reparte:

$$\boxed{J(P, Q) = \tfrac{1}{2} \delta^\top (\Sigma_P^{-1} + \Sigma_Q^{-1}) \delta + \tfrac{1}{2} \operatorname{Tr}\left( \Sigma_Q^{-1} \Sigma_P + \Sigma_P^{-1} \Sigma_Q - 2 I \right)} \label{eq:jeffreys-e-a-soma-das-duas-2} $$

Na definição de 1946, $J$ é a soma, sem fator $1/2$; há textos que chamam de Jeffreys a média $J/2$, e aí os coeficientes viram $1/4$. Uma fórmula de Jeffreys com coeficientes 1/4 usa a média.

No Exemplo 11, $J = 1.429656$ pela soma das duas KL e pela forma sem log-determinante.
{: .ilustracao}

### informação mútua estimada

A correlação de Pearson só vê dependência linear. Com $X \sim \mathcal{N}(0, 1)$ e $Y = X^2 + Z$, em que $Z$ é um ruído, ela dá $-0.0082$, embora $Y$ seja quase função de $X$; a informação mútua, estimada pelo KSG mais abaixo, dá $0.8106$ nats.
{: .ilustracao}

Para variáveis contínuas, a informação mútua é a KL entre a densidade conjunta e o produto das marginais:

$$I(X; Y) = \iint f(x, y) \ln \frac{f(x, y)}{f(x) f(y)} \, dx \, dy = h(X) + h(Y) - h(X, Y) \label{eq:informacao-mutua-estimada-1} $$

Como a KL, ela é invariante a qualquer reparametrização inversível e suave de cada marginal: os jacobianos se cancelam[^cover2006].

Para a gaussiana bivariada com correlação $\rho$, a entropia da gaussiana multivariada dá $h(X) = \tfrac{1}{2} \ln (2 \pi e \sigma_X^2)$, o mesmo para $Y$, e $h(X, Y) = \tfrac{1}{2} \ln\left( (2 \pi e)^2 \sigma_X^2 \sigma_Y^2 (1 - \rho^2) \right)$, porque $\det \Sigma = \sigma_X^2 \sigma_Y^2 (1 - \rho^2)$. A diferença é

$$\boxed{I(X; Y) = -\tfrac{1}{2} \ln (1 - \rho^2)} \label{eq:informacao-mutua-estimada-2} $$

que não depende das variâncias. Invertendo, [Edward Linfoot][w_linfoot], matemático britânico que passou a maior parte da carreira em óptica[^wiki_linfoot], propôs em 1957 o coeficiente de correlação informacional[^linfoot1957][^shevlyakov2017]

$$r = \sqrt{1 - e^{-2 I(X; Y)}} \label{eq:informacao-mutua-estimada-3} $$

que leva $I \in [0, \infty)$ a $r \in [0, 1)$. Três propriedades:

1. na gaussiana, $r = \lvert \rho \rvert$ exatamente;
2. $r$ não tem sinal: dependências positiva e negativa de mesma intensidade dão o mesmo $r$;
3. perto de zero, $r \approx \sqrt{2 I}$, o que amplifica qualquer erro de $I$.

#### vizinhos mais próximos estimam a informação mútua

Com dados, a densidade não é conhecida. O estimador de Kraskov, Stögbauer e Grassberger[^kraskov2004] (KSG), de 2004, a estima ponto a ponto; os autores queriam conferir se as componentes de uma análise de componentes independentes eram de fato independentes, e partiram do estimador de entropia por vizinhos de Kozachenko e Leonenko, de 1987[^kozachenko1987]. A bola em volta de um ponto que vai até o seu $k$-ésimo vizinho guarda cerca de $k$ dos $N$ pontos, então sua massa de probabilidade é $\approx k/N$, e massa dividida por volume é a densidade local. A conta exata com a distribuição dessa massa troca $\ln(k/N)$ por $\psi(k) - \psi(N)$, em que $\psi$ é a [função digama][w_digama], a derivada de $\ln \Gamma$. A massa $p$ da bola tem [distribuição beta][w_beta] de parâmetros $k$ e $N - k$, com média $k/N$, mas o estimador precisa da média de $\ln p$, e o logaritmo é côncavo: pela desigualdade de Jensen, $\mathbb{E}[\ln p] < \ln \mathbb{E}[p]$. A digama é a correção exata, $\mathbb{E}[\ln p] = \psi(k) - \psi(N)$ (eq. 17 do artigo).

Com $k = 1$ e $N = 2$, só há um outro ponto, e a massa até ele é uniforme em $[0, 1]$. Então $\mathbb{E}[\ln p] = -1 = \psi(1) - \psi(2)$, enquanto $\ln(1/2) = -0.69$.
{: .ilustracao}

Com $N$ pontos $z_i = (x_i, y_i)$:

1. em cada $z_i$, achar a distância $\epsilon_i$ ao $k$-ésimo vizinho no espaço conjunto, com a norma do máximo, $\lVert z - z' \rVert = \max(\lvert x - x' \rvert, \lvert y - y' \rvert)$;
2. contar $n_x(i)$, os pontos com $\lvert x_j - x_i \rvert < \epsilon_i$, e $n_y(i)$, o mesmo em $y$;
3. calcular

$$\hat{I}(X; Y) = \psi(k) + \psi(N) - \left\langle \psi(n_x + 1) + \psi(n_y + 1) \right\rangle \label{eq:vizinhos-mais-proximos-1} $$

em que $\langle \cdot \rangle$ é a média sobre os pontos. Usar o mesmo $\epsilon_i$ no espaço conjunto e nas marginais faz os erros das três entropias se cancelarem em boa parte. A resolução se adapta: é fina onde há muitos pontos e grossa onde há poucos. Os autores recomendam $k$ entre 2 e 4, exceto para testar independência, caso em que um $k$ maior reduz a variância.

Para uma variável discreta $X$ e uma contínua $Y$, Ross[^ross2014] troca as contagens: o raio sai do $k$-ésimo vizinho entre os pontos com o mesmo rótulo de $x_i$, e $m_i$ conta os pontos de todo o conjunto dentro desse raio, com $\hat{I} = \psi(N) - \langle \psi(N_x) \rangle + \psi(k) - \langle \psi(m) \rangle$, em que $N_x$ é o número de pontos com o rótulo de $x_i$. O scikit-learn implementa os dois estimadores em `mutual_info_regression` e `mutual_info_classif`, com $k = 3$, e troca estimativas negativas por zero.

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 13</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Seis pontos, $k = 1$ e a norma do máximo. Para o ponto 3, em $(1.7, 1.5)$, o vizinho mais próximo é o ponto 2, em $(0.9, 1.1)$, a $\max(0.8, 0.4) = 0.8$, e o quadrado vermelho tem meio-lado $\epsilon_3 = 0.8$. Na faixa vertical $\lvert x - 1.7 \rvert < 0.8$ cai só o ponto 4, $n_x = 1$; na horizontal $\lvert y - 1.5 \rvert < 0.8$, só o ponto 2, $n_y = 1$. O ponto 2 fica fora da faixa vertical, porque está a exatamente 0.8 e a contagem é estrita[^script_ilustracoes].

<br/>

| Ponto | $\epsilon_i$ | $n_x$ | $n_y$ | $\psi(n_x + 1)$ | $\psi(n_y + 1)$ |
|:--|:--|:--|:--|:--|:--|
| 1 | 0.9 | 0 | 1 | $-0.5772$ | 0.4228 |
| 2 | 0.8 | 0 | 1 | $-0.5772$ | 0.4228 |
| 3 | 0.8 | 1 | 1 | 0.4228 | 0.4228 |
| 4 | 0.9 | 1 | 1 | 0.4228 | 0.4228 |
| 5 | 0.9 | 0 | 1 | $-0.5772$ | 0.4228 |
| 6 | 1.3 | 1 | 1 | 0.4228 | 0.4228 |

<br/>

Com $\psi(1) = -0.5772$, $\psi(2) = 0.4228$ e $\psi(6) = 1.7061$, a média da soma das duas últimas colunas é 0.3456, e

$$
\begin{aligned}
\hat{I} &= -0.5772 + 1.7061 - 0.3456 \\
&= 0.7833 \text{ nats}
\end{aligned} \label{eq:vizinhos-mais-proximos-2}
$$

A correlação de Pearson dos seis pontos é 0.95, e uma gaussiana com essa correlação teria $I = 1.17$ nats: com seis pontos, o estimador fica 33% abaixo. O desenho mostra o que a $\eqref{eq:vizinhos-mais-proximos-1}$ mede. O quadrado vem do espaço conjunto, e as faixas, das marginais; quanto menos pontos caem nas faixas em relação ao quadrado, menores os $n$, menores as digamas, e maior a informação mútua.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_18.svg" alt="seis pontos pretos numerados no plano x por y, subindo da esquerda para a direita; o ponto 3 em vermelho com um quadrado vermelho de meio-lado 0.8 em volta, uma faixa vertical e uma horizontal cinza com a largura do quadrado; o ponto 4, dentro da faixa vertical, e o ponto 2, dentro da horizontal, circulados em vermelho; n_x igual a 1 e n_y igual a 1" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 12</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Gaussianas bivariadas com $\rho$ de 0 a 0.95 e $n = 1000$, estimadas com o KSG e convertidas no $r$ de Linfoot.

Com $\rho = 0.5$, o KSG dá $0.1470$ nats, igual ao do scikit-learn, contra $0.1438$ exatos. Com $\rho = 0.05$, a informação mútua exata é $0.0013$, a estimativa dá $0.0376$, e o $r$ de Linfoot sai $0.27$: o erro pequeno de $I$ vira um erro grande de $r$, como no item 3[^script_informacao_mutua].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_7.svg" alt="gráfico contra rho verdadeiro, de 0 a 0.95: a informação mútua exata, em linha preta, sobe devagar e acelera até 1.16; os círculos cinza do estimador KSG seguem a curva com pequenos desvios; os quadrados vermelhos do r de Linfoot seguem a diagonal r igual a rho, mas ficam acima dela, perto de 0.2 a 0.3, quando rho está abaixo de 0.3" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

Esse viés não é acaso de uma amostra. Em 300 réplicas com $\rho = 0$, a estimativa cortada em zero tem viés de $+0.0083$ nats com $n = 1000$, e o $r$ médio fica em $0.0793$[^script_ksg_vies]. Variáveis independentes aparecem com "correlação" perto de $0.08$.
{: .ilustracao}

#### a matriz de coeficientes pode não ser uma covariância

Com o $r$ de Linfoot em mãos, a tentação é montar com ele uma matriz, par a par, e usá-la onde se usaria a matriz de correlação, por exemplo na KL entre gaussianas. Uma matriz de covariância é sempre semidefinida positiva, porque $v^\top \Sigma v$ é a variância de $v^\top X$. Uma matriz montada par a par com coeficientes de Linfoot não tem essa garantia.

Para quatro gaussianas com correlações $R_{ij} = 0.9 \cos(\theta_i - \theta_j) + 0.1 \, [i = j]$ e $\theta = 0^\circ, 45^\circ, 90^\circ, 135^\circ$, a matriz $R$ tem autovalores $0.1$, $0.1$, $1.9$ e $1.9$, e a matriz de Linfoot, que é $\lvert R \rvert$, tem autovalor $1 - 0.9 \sqrt{2} = -0.2728$; estimada pelo KSG com $n = 2000$, $-0.2683$.
{: .ilustracao}

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 14</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Como em [correlação é cosseno](#correlação-é-cosseno), a matriz de correlação é a tabela dos produtos internos de vetores de comprimento 1, e por isso é semidefinida positiva: $v^\top R v$ é o comprimento ao quadrado do vetor $\sum_i v_i u_i$, com $u_i$ o vetor da variável $i$.

Quatro variáveis cujos vetores fazem 0°, 45°, 90° e 135° com a primeira, num plano, têm $r_{14} = \cos 135° = -0.71$. A matriz de Linfoot troca isso por $\lvert r_{14} \rvert = 0.71$, que pede $x_4$ a 45° de $x_1$, como a seta vermelha. Nessa posição, porém, $x_4$ fica a 135° de $x_3$, e a matriz pede 45° também ali.

Nenhuma arrumação dos quatro vetores, em nenhuma dimensão, atende a todos os pares. Pela matriz de Linfoot, a combinação $(x_1 - x_2 + x_3 - x_4)/2$ teria variância $1 - \sqrt{2} = -0.41$, e um vetor não tem comprimento ao quadrado negativo[^script_ilustracoes]. É o mesmo caso do $-0.2728$ acima, sem o fator 0.9.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_19.svg" alt="quatro setas pretas a partir da origem, x1 a 0 grau, x2 a 45, x3 a 90 e x4 a 135, com um arco cinza marcando os 135 graus e r igual a -0.71 entre x1 e x4; uma seta vermelha tracejada a -45 graus mostra onde |r| igual a 0.71 poria x4" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

Multiplicar pelos desvios-padrão dos dois lados não conserta, porque a [lei de inércia](#a-lei-de-inércia-e-os-autovalores-generalizados) preserva o número de autovalores negativos[^higham2002].

A informação mútua vê dependências que a covariância não vê, mas não todas.

No caso $Y = X^2 + Z$ do começo da seção, trocar $Y$ por $-Y$, ou por $2 - Y$ para manter a média, não muda a informação mútua, porque a troca é inversível (estimativa: $0.8099$).
{: .ilustracao}

Uma medida feita só de informação mútua par a par não distingue os dois casos, nem vê dependência que só aparece em três ou mais variáveis juntas.

### entropia relativa quântica

A KL entre gaussianas mistura três coisas: a média, a escala e a forma da covariância. Às vezes interessa só a forma, isto é, se os eixos principais e a fração da variância em cada eixo mudaram. A mecânica quântica já tem a ferramenta. Uma covariância dividida pelo traço é uma [matriz densidade][w_matdens] $\rho$, simétrica, semidefinida positiva e de traço 1, e pelo teorema espectral, $\rho = \sum_i p_i \, x_i x_i^\top$, os autovalores $p_i$ formam uma distribuição de probabilidade[^carlen2010]. Funções de matriz agem nos autovalores, como na [teoria espectral](#teoria-espectral), e a [entropia de von Neumann][w_vonneumann] é a de Shannon dos autovalores:

$$S(\rho) = -\operatorname{Tr} \rho \ln \rho = -\sum_i p_i \ln p_i \label{eq:entropia-relativa-quantica-1} $$

A entropia relativa de Umegaki[^umegaki1962][^vedral2002] é a versão de matrizes da KL:

$$S(\rho \Vert \sigma) = \operatorname{Tr}\left[ \rho (\ln \rho - \ln \sigma) \right] \label{eq:entropia-relativa-quantica-2} $$

Com $\sigma = \sum_j q_j \, y_j y_j^\top$, a mesma conta na base dos autovetores dá

$$S(\rho \Vert \sigma) = \sum_{i, j} W_{ij} \left( p_i \ln p_i - p_i \ln q_j \right), \qquad W_{ij} = (x_i^\top y_j)^2 \label{eq:entropia-relativa-quantica-3} $$

em que $W$ é duplamente estocástica: linhas e colunas somam 1. Daí saem quatro propriedades:

1. **desigualdade de Klein**, $S(\rho \Vert \sigma) \geq 0$, com zero só em $\rho = \sigma$: como $\ln$ é côncava, $\sum_j W_{ij} \ln q_j \leq \ln r_i$, com $r_i = \sum_j W_{ij} q_j$, e então $S \geq \sum_i p_i \ln (p_i / r_i) = D_{KL}(p \Vert r) \geq 0$, porque $r$ também é uma distribuição;
2. se $\rho$ e $\sigma$ comutam (diagonais na mesma base), $W$ é a identidade e $S(\rho \Vert \sigma)$ é a KL entre os autovalores, pareados pelo autovetor comum;
3. $S(\rho \Vert \sigma) = \infty$ se $\sigma$ tem uma direção nula em que $\rho$ põe peso, como a KL entre gaussianas;
4. rodar as duas matrizes juntas não muda nada: $S(Q \rho Q^\top \Vert Q \sigma Q^\top) = S(\rho \Vert \sigma)$ para $Q$ ortogonal.

A fatoração $\Sigma = (\operatorname{Tr} \Sigma) \, \rho$ separa um número, a variância total, de uma forma: os eixos principais e a fração da variância total em cada eixo. A entropia relativa entre $\rho_P$ e $\rho_Q$ só vê a forma, e por isso ignora:

1. a média, que não entra na covariância;
2. qualquer fator comum, porque $\rho(c \Sigma) = \rho(\Sigma)$;
3. a variância total;
4. tudo além do segundo momento.

Ela não é invariante, porém, a mudar a unidade de uma variável só: $\Sigma \to D \Sigma D$, com $D$ diagonal, muda as frações.

Como a soma da diagonal é o traço, a matriz $M = \rho (\ln \rho - \ln \sigma)$ dá uma decomposição exata, $S(\rho \Vert \sigma) = \sum_j M_{jj}$. Os termos $M_{jj}$, porém, dependem da base: rodar as variáveis troca a diagonal e mantém o traço. Eles podem ser negativos, e o logaritmo de matriz mistura as variáveis, de modo que cada $M_{jj}$ carrega as correlações da variável $j$ com as outras.

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 15</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em duas dimensões, $\rho = \operatorname{diag}(0.75, 0.25)$ é uma elipse com 75% da variância no eixo horizontal. Deslocar a nuvem não muda a covariância, e multiplicar os dados por 2 muda $\Sigma$ mas não $\rho$: nos dois casos, $S = 0$. Girar muda: $\sigma_\theta$ tem os mesmos autovalores e os eixos girados de $\theta$.

O autovetor $i$ de $\rho$ e o $j$ de $\sigma_\theta$ fazem ângulo $\theta$ ou $90° - \theta$, e os quadrados dos cossenos formam

$$W = \begin{pmatrix} \cos^2 \theta & \sin^2 \theta \\ \sin^2 \theta & \cos^2 \theta \end{pmatrix} \label{eq:entropia-relativa-quantica-4} $$

cujas linhas e colunas somam 1. Com $p = q = (0.75, 0.25)$, a $\eqref{eq:entropia-relativa-quantica-3}$ dá

$$
\begin{aligned}
S(\rho \Vert \sigma_\theta) &= \sin^2 \theta \, (0.75 - 0.25) \ln 3 \\
&= 0.549 \sin^2 \theta \text{ nats}
\end{aligned} \label{eq:entropia-relativa-quantica-5}
$$

Com $\theta = 90°$, os eixos trocam de lugar, $W$ vira a troca e $S = 0.549$ é a KL entre os autovalores pareados, $(0.75, 0.25)$ contra $(0.25, 0.75)$; com $\theta = 60°$, $S = 0.41$[^script_ilustracoes].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_20.svg" alt="em cima, quatro elipses pequenas: a referência, achatada na horizontal; a mesma deslocada; a mesma com o dobro do tamanho; todas com S igual a 0; e a mesma girada de 60 graus, em vermelho, com S igual a 0.41; embaixo, a curva vermelha de S contra o giro theta, de 0 em 0 grau a 0.549 em 90 graus, com uma linha pontilhada em meio ln 3" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 13</summary>

Três variáveis, 5 mil pontos de uma normal com covariância $\Sigma$, e $\rho$ calculada da covariância amostral[^script_quantica]:

<br/>

| Mudança no segundo conjunto | $S(\rho \Vert \sigma)$ |
|:--|:--|
| média deslocada em $(5, -3, 10)$ | 0 |
| dados multiplicados por 2 ($\Sigma \times 4$) | 0 |
| correlação entre as variáveis 1 e 2 de $0.21$ para $-0.64$, mesmas variâncias | $0.2513$ |

<br/>

O valor populacional do último caso é $0.2867$; com 5 mil pontos, o erro típico é $\pm 0.011$, e esta amostra caiu baixo. A direção inversa dá $0.2127$. Na base original, as parcelas da diagonal são $(0.1145, 0.1452, -0.0084)$; numa base rodada, $(0.4173, -0.1276, -0.0384)$, com a mesma soma $0.251294$.

</details>

### topologia

As divergências até aqui veem a matriz de correlação entrada por entrada. A estrutura da dependência, quais variáveis andam juntas em blocos e onde há laços, pede outra ferramenta: contar, para cada limiar de correlação, quantos pedaços e buracos o grafo das correlações tem.

Um triângulo cheio tem 3 vértices, 3 arestas e 1 face, e a soma alternada $3 - 3 + 1$ dá 1. Essa conta, feita sobre o objeto certo, é a ferramenta.
{: .ilustracao}

Um [complexo simplicial][w_complexo] abstrato é uma coleção finita $K$ de conjuntos fechada para subconjuntos: se $\sigma \in K$ e $\tau \subseteq \sigma$, então $\tau \in K$. Cada elemento é um simplexo, de dimensão $\lvert \sigma \rvert - 1$: vértice (0), aresta (1), triângulo (2), tetraedro (3)[^edelsbrunner2010]. A [característica de Euler][w_euler] é a soma alternada do número $n_k$ de simplexos de cada dimensão:

$$\boxed{\chi(K) = \sum_{k \geq 0} (-1)^k n_k} \label{eq:caracteristica-de-euler-1} $$

Para a superfície de um poliedro convexo, com $V$ vértices, $A$ arestas e $F$ faces, isso é a fórmula de Euler, $V - A + F = 2$.

O cubo dá $8 - 12 + 6 = 2$. Um toro poliédrico dá 0.
{: .ilustracao}

A fórmula de Euler-Poincaré explica por que o número não depende da triangulação:

$$\chi(K) = \sum_{p \geq 0} (-1)^p \beta_p \label{eq:caracteristica-de-euler-2} $$

em que $\beta_p$ é o $p$-ésimo [número de Betti][w_betti]: $\beta_0$ conta componentes conexas, $\beta_1$ conta laços independentes, $\beta_2$ conta cavidades. Duas consequências servem adiante:

1. o simplexo cheio sobre $n$ vértices (todos os subconjuntos) tem $\chi = 1$, para todo $n$;
2. a característica é aditiva em união disjunta, então $m$ blocos cheios e separados têm $\chi = m$, e $n$ vértices isolados têm $\chi = n$.

#### de uma matriz de correlação a um complexo

Dada uma matriz de correlação $R$ com $p$ variáveis e um limiar $t \in [0, 1]$, o grafo $G_t$ liga $i$ e $j$ quando $\lvert r_{ij} \rvert \geq t$. O complexo de cliques de $G_t$ tem como simplexos os conjuntos de vértices ligados dois a dois: um $k$-simplexo é uma [clique][w_clique] de $k + 1$ vértices. É o complexo de Vietoris-Rips da dissimilaridade $1 - \lvert r_{ij} \rvert$, com diâmetro $1 - t$.

Subir $t$ só tira arestas e cliques, então os complexos formam uma filtração. Cada clique $S$ com $\lvert S \rvert \geq 2$ existe enquanto $t \leq \min_{i, j \in S} \lvert r_{ij} \rvert$, e contribui $\pm 1$ para $\chi$. A curva de Euler é

$$\chi(t) = p + \sum_{S : \lvert S \rvert \geq 2} (-1)^{\lvert S \rvert - 1} \, \mathbf{1}\left[ \min_{i, j \in S} \lvert r_{ij} \rvert \geq t \right] \label{eq:de-uma-matriz-de-correlacao-a-1} $$

uma escada com degraus nos valores $\lvert r_{ij} \rvert$[^dlotko2023]. Em $t = 0$ o grafo é completo e $\chi(0) = 1$; em $t = 1$ sobram $p$ vértices isolados e $\chi(1) = p$. No meio, a curva pode ficar negativa, porque laços puxam $\chi$ para baixo.

#### distância entre curvas de euler

Duas matrizes $P$ e $Q$ com as mesmas variáveis se comparam pela área entre as curvas:

$$\boxed{D(P, Q) = \int_0^1 \lvert \chi_P(t) - \chi_Q(t) \rvert \, dt} \label{eq:distancia-entre-curvas-de-1} $$

Como as curvas são escadas, a integral é uma soma finita sobre os pontos de corte. $D$ é simétrica e satisfaz a desigualdade triangular, e uma perturbação pequena dos dados muda pouco a curva[^dlotko2023]. Mas $D = 0$ não quer dizer estruturas iguais: é uma pseudométrica.

Um anel de variáveis é um ciclo no grafo das correlações, e não o anel da álgebra: cada variável correlaciona com a seguinte, e a última com a primeira, como as horas de um relógio. Um anel de 8 variáveis e dois anéis de 4, com correlação $0.4$ entre vizinhos e zero no resto, têm a mesma curva, com $\chi = 0$ entre $t = 0.2$ e $t = 0.4$, embora um tenha $\beta_0 = 1$ e $\beta_1 = 1$ e o outro, $\beta_0 = 2$ e $\beta_1 = 2$[^script_euler_checagens].
{: .ilustracao}

A curva só vê a soma alternada, e uma separação em grupos que preserve essa soma passa despercebida.

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 16</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com o limiar $t = 0.3$, o anel de 8 vira um octógono: 8 vértices, 8 arestas e nenhum triângulo, porque nenhum trio de variáveis se correlaciona dois a dois, e $\chi = 8 - 8 = 0$. Os dois anéis de 4 também têm 8 vértices, 8 arestas e $\chi = 0$. Pela $\eqref{eq:caracteristica-de-euler-2}$, $\chi = \beta_0 - \beta_1$: o octógono tem 1 pedaço e 1 laço, os dois quadrados têm 2 pedaços e 2 laços, e $1 - 1 = 2 - 2$.

A fileira de baixo é a filtração de uma matriz 5 por 5 em anel: cada variável correlaciona com a seguinte (0.6, 0.55, 0.5, 0.45 e 0.4, este fechando o anel), duas cordas valem 0.3 e 0.25, e o resto, 0.1. Descendo o limiar[^script_ilustracoes]:

1. $t = 0.7$: nenhuma aresta, 5 pedaços, $\chi = 5$;
2. $t = 0.55$: as arestas 1-2 e 2-3, 3 pedaços, $\chi = 5 - 2 = 3$;
3. $t = 0.4$: o anel fecha, 1 pedaço e 1 laço, $\chi = 5 - 5 = 0$;
4. $t = 0.05$: todos os pares, e o complexo é o simplexo cheio, com 10 triângulos, 5 tetraedros e 1 simplexo de dimensão 4, $\chi = 5 - 10 + 10 - 5 + 1 = 1$.

A curva de Euler dessa matriz é constante entre esses limiares e muda de valor em cada um.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_21.svg" alt="em cima, um octógono de 8 vértices vermelhos e, ao lado, dois quadrados separados, ambos com V menos A igual a 8 menos 8 e chi igual a 0; embaixo, quatro pentágonos de uma filtração: 5 pontos soltos com chi 5 em t 0.7, duas arestas com chi 3 em t 0.55, o anel fechado com chi 0 em t 0.4 e o pentágono cheio com todas as diagonais e triângulos cinza, chi 1, em t 0.05" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

O custo cresce rápido. Em $t = 0$ o complexo tem todos os $2^p - 1$ subconjuntos: 255 com 8 variáveis, cerca de $1.27 \times 10^{30}$ com 100. Decidir se um grafo tem uma clique de tamanho $k$ é NP-completo[^karp1972] (está entre os problemas mais difíceis da classe NP, a dos problemas cuja solução se confere em tempo polinomial), e na prática se trunca a dimensão das cliques ou o intervalo de $t$.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 14</summary>

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Duas matrizes de correlação com 8 variáveis e 300 observações: em $P$, dois blocos de 4 variáveis movidos por dois fatores, com $\lvert r \rvert$ de pelo menos $0.752$ dentro de cada bloco e no máximo $0.090$ entre blocos; em $Q$, variáveis independentes, com $\lvert r \rvert$ até $0.123$.

Em $t = 0.5$, $\chi_P = 2$, os dois blocos cheios, e $\chi_Q = 8$, oito vértices isolados. A área entre as curvas é $4.2128$; uma soma de Riemann com 2001 pontos dá $4.2109$[^script_euler].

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

## glossário

<p class="topico">termos</p>

Os termos técnicos do texto, em ordem alfabética, com o nome em inglês e uma definição curta.

<br/>

| Termo | Em inglês | Definição |
|:--|:--|:--|
| $\sigma$-álgebra | _sigma-algebra_ | É a coleção dos eventos aos quais se dá probabilidade; contém $\Omega$ e é fechada para complemento e para união enumerável. |
| aditividade enumerável, axioma A3 | _countable additivity_ | A probabilidade de uma união de infinitos eventos disjuntos é a soma das probabilidades de cada um. |
| $A_n \uparrow A$, continuidade da probabilidade | _continuity of probability measure_ | $A_n \uparrow A$ diz que cada $A_n$ contém o anterior e a união de todos é $A$; então $P(A_n)$ sobe até $P(A)$. |
| análise de componentes independentes | _independent component analysis, ICA_ | A ICA separa sinais misturados em fontes independentes; o exemplo clássico separa vozes gravadas juntas por vários microfones. |
| autovalor | _eigenvalue_ | É o fator $\lambda$ de $S u = \lambda u$: quanto a matriz estica o autovetor $u$. A matriz de linhas $(2, 1)$ e $(1, 2)$ tem autovalores 3 e 1. |
| autovalor generalizado | _generalized eigenvalue_ | É um autovalor de $\Sigma_Q^{-1}\Sigma_P$: a razão entre a variância de $P$ e a de $Q$ numa direção em que as duas ficam diagonais. Com o par da teoria espectral, são 4 e 0.25. |
| autovetor | _eigenvector_ | É a direção $v$ que a matriz não gira, só estica: $Av = \lambda v$. Com $A$ de linhas $(2, 1)$ e $(1, 2)$, $(1, 1)$ sai multiplicado por 3. |
| base de autovetores | _eigenbasis_ | Uma base é um conjunto de vetores em que todo vetor se escreve como combinação única. Na base dos autovetores, a matriz fica diagonal. |
| bijetora | _bijective_ | $g$ é bijetora quando leva cada $x$ a um $y$ diferente e cobre todos os $y$, então tem inversa; metros para centímetros é bijetora, e $x \mapsto x^2$ em $\mathbb{R}$ não é. |
| bin | _bin_ | Um bin é um intervalo do histograma, como "score de 600 a 620"; a fração de clientes em cada bin vira uma distribuição discreta. |
| bit | _bit_ | 1 bit é a informação de uma escolha entre 2 opções igualmente prováveis, como uma moeda honesta. |
| cardinalidade $\lvert \mathcal{A}_X \rvert$ | _cardinality_ | É o número de elementos do conjunto; para um dado, 6. |
| carteira de ações | _stock portfolio_ | É um conjunto de ações com pesos; o risco dela é $w^\top \Sigma w$, uma forma quadrática da covariância dos retornos. |
| caudas | _tails_ | As caudas são as regiões extremas da distribuição, com valores raros; num score de média 600 e desvio 50, abaixo de 450 ou acima de 750. |
| código binário, código de Huffman | _binary code, Huffman code_ | Um código binário troca cada resultado por uma sequência de 0 e 1. O de Huffman (1952) é o código de prefixo de menor comprimento médio. No dado viciado, gasta 2.20 bits por jogada, contra a entropia de 2.16. |
| coeficiente binomial e fatorial | _binomial coefficient, factorial_ | $N! = 1 \cdot 2 \cdots N$, e o coeficiente conta de quantas ordens $n_B$ pretas cabem em $N$ sorteios; com $N = 4$ e $n_B = 2$, são 6. |
| colchete de Iverson $[i = j]$ | _Iverson bracket_ | Vale 1 se a condição é verdadeira e 0 se é falsa; aqui soma 0.1 só na diagonal. |
| complemento $A^c$ | _complement_ | $A^c$ são os resultados fora de $A$; o complemento de "par" é {1, 3, 5}. |
| complexo de Vietoris-Rips | _Vietoris-Rips complex_ | Para uma escala $r$, todo conjunto de pontos a até $r$ uns dos outros, dois a dois, vira um simplexo. |
| complexo simplicial, simplexo | _simplicial complex, simplex_ | Um complexo simplicial é uma coleção de conjuntos de vértices que contém todo subconjunto de cada membro: se o triângulo de vértices 1, 2 e 3 está nela, as três arestas e os três vértices também estão. Cada membro é um simplexo, de dimensão igual ao número de vértices menos 1. |
| componente conexa, laço, cavidade | _connected component, cycle / 1-hole, void / 2-hole_ | Componente conexa é um pedaço separado; laço é um buraco cercado por arestas, como o de um anel; cavidade é um vazio fechado por faces, como o interior de uma bola oca. |
| congruência $D S D$ | _congruence transformation_ | $S \mapsto B^\top S B$ é uma congruência. A lei de Sylvester vale para toda $B$ inversível, e não só para a diagonal. |
| constante de Planck, grau de liberdade | _Planck constant, degree of freedom_ | $h = 6.63 \times 10^{-34}$ J·s é a menor área de célula que a mecânica quântica permite no plano $(q, p)$. Um grau de liberdade é cada coordenada independente do movimento; na qui-quadrado e no ddof, é cada quantidade que varia livremente, como os $n - 1$ desvios $x_k - \bar{x}$ que sobram depois de fixar a média. |
| conteúdo de informação, surpresa | _information content, surprisal, self-information_ | $h(x) = \log_2 \frac{1}{P(x)}$: quanto um resultado informa. Uma moeda honesta dá 1 bit, e o 6 de um dado honesto, 2.58 bits. |
| convenção $0 \log (1/0) = 0$ | _convention_ | Ela vem de um limite: $p \log_2 (1/p)$ vale 0.066 com $p = 0.01$ e 0.0013 com $p = 0.0001$, e tende a 0. |
| covariância, matriz de covariância | _covariance, covariance matrix_ | $\Sigma = \mathbb{E}[(x - \mu)(x - \mu)^\top]$: variâncias na diagonal e covariâncias fora dela. Um desvio $(1, 2)$ contribui com a matriz de linhas $(1, 2)$ e $(2, 4)$. |
| decis | _deciles_ | São os 9 cortes que dividem os dados em 10 faixas de 10% cada. |
| decomposição de Cholesky | _Cholesky decomposition_ | Escreve uma matriz definida positiva como $L L^\top$, com $L$ triangular inferior. Com diagonal 1 e fora da diagonal 0.8, $L$ tem linhas $(1, 0)$ e $(0.8, 0.6)$. |
| definida positiva | _positive definite_ | $\Sigma$ é definida positiva quando $v^\top \Sigma v > 0$ para todo vetor $v \neq 0$: toda combinação das variáveis tem variância maior que zero. Equivale a todos os autovalores positivos. |
| derivada | _derivative_ | É a taxa de variação de $g$ num ponto: quantas unidades de saída por unidade de entrada. |
| desigualdade de Gibbs | _Gibbs' inequality_ | $D_{KL}(P \Vert Q) \geq 0$, com igualdade só em $Q = P$: nenhum código feito para um modelo $Q$ comprime os dados de $P$, em média, melhor que o feito para $P$. Com o dado viciado, o código do honesto gasta 0.42 bit a mais por jogada. |
| desigualdade de Jensen | _Jensen's inequality_ | Para $\varphi$ convexa, $\mathbb{E}[\varphi(X)] \geq \varphi(\mathbb{E}[X])$. Com $X$ igual a 0 ou 2 e $\varphi(x) = x^2$, a média dos quadrados é 2 e o quadrado da média é 1. |
| desigualdade triangular, pseudométrica, estabilidade | _triangle inequality, pseudometric, stability_ | Desigualdade triangular: $D(a, c) \leq D(a, b) + D(b, c)$. Uma pseudométrica é uma métrica que pode dar $D = 0$ entre objetos diferentes. Estabilidade quer dizer que uma perturbação de tamanho $\epsilon$ nos dados move a curva em no máximo uma quantidade proporcional a $\epsilon$. |
| desvio-padrão | _standard deviation_ | É a raiz da variância, na unidade dos dados; mede a distância típica de um valor até a média. |
| determinante | _determinant_ | $\lvert \det A \rvert$ é o volume do paralelepípedo formado pelas colunas de $A$ e é o produto dos autovalores. A matriz de linhas $(4, 2)$ e $(2, 2)$ tem determinante 4. |
| diagonalizar | _diagonalize_ | É escrever $A = Q\Lambda Q^{-1}$ com $\Lambda$ diagonal: na base dos autovetores, a matriz só estica cada eixo. |
| disjuntos | _disjoint / mutually exclusive_ | Dois eventos são disjuntos quando não têm resultado em comum, como {1, 2} e {5, 6}. |
| dissimilaridade, diâmetro | _dissimilarity, diameter_ | A dissimilaridade é uma "distância" que pode não cumprir a desigualdade triangular, e o diâmetro é a maior dissimilaridade dentro do conjunto. |
| distância de Mahalanobis | _Mahalanobis distance_ | $\sqrt{(x - \mu)^\top \Sigma^{-1} (x - \mu)}$, a distância ao centro em desvios da nuvem. Com correlação 0.8, $(1, -1)$ está a 3.16 desvios, e $(1, 1)$, a 1.05. |
| distância euclidiana | _Euclidean distance_ | É a distância da régua, $\sqrt{\sum_i (x_i - y_i)^2}$; de $(0, 0)$ a $(3, 4)$ vale 5. |
| distância, métrica | _metric, distance function_ | Uma métrica $d$ cumpre $d(a, b) \geq 0$, $d(a, b) = 0$ só se $a = b$, $d(a, b) = d(b, a)$ e $d(a, c) \leq d(a, b) + d(b, c)$. A KL falha a simetria e a desigualdade triangular. |
| distribuição beta | _beta distribution_ | É uma distribuição em $[0, 1]$ para uma proporção. Beta(1, 1) é a uniforme, e Beta$(a, b)$ tem média $a/(a+b)$. |
| distribuição qui-quadrado | _chi-squared distribution_ | É a distribuição da soma dos quadrados de $k$ normais padrão independentes. Ela tem média $k$, e com $k = 9$ passa de 16.9 em só 5% das vezes. |
| divergência KL, entropia relativa | _Kullback-Leibler divergence, relative entropy_ | $D_{KL}(P \Vert Q) = \sum_x P(x) \log_2 \frac{P(x)}{Q(x)}$: a surpresa média a mais de quem usa o modelo $Q$ com dados de $P$. $D_{KL}(\text{viciado} \Vert \text{honesto}) = 0.42$ bit. |
| drift | _data drift, distribution shift_ | Drift é a mudança da distribuição dos dados entre a amostra em que o modelo foi desenvolvido e a produção, os clientes que chegam depois. Na Ilustração 8, um score com média 15 pontos acima dá PSI 0.083. |
| elipse, semieixos | _ellipse, semi-axes_ | Os semieixos são as metades dos dois diâmetros perpendiculares da elipse: o maior e o menor. |
| encolhimento | _shrinkage_ | Encolher é puxar uma estimativa ruidosa na direção de um alvo simples, trocando um pouco de viés por muito menos variância. |
| entropia | _entropy_ | $H(X) = \sum_x P(x) \log_2 \frac{1}{P(x)}$: a surpresa média de um resultado. O dado honesto tem 2.58 bits, e o viciado, 2.16. |
| entropia cruzada | _cross-entropy_ | $H(P, Q) = \sum_x P(x) \log_2 \frac{1}{Q(x)}$: a surpresa média de quem usa o modelo $Q$ com dados de $P$; vale $H(P) + D_{KL}(P \Vert Q)$. Com dados do viciado e o modelo honesto, 2.58 bits. |
| $\mathbb{E}_P$ | _expectation under P_ | O índice diz qual distribuição pondera a média: $\mathbb{E}_P[g] = \int p(x) g(x)\,dx$. |
| equação de Sackur-Tetrode, gás ideal monoatômico | _Sackur-Tetrode equation, monatomic ideal gas_ | Num gás ideal monoatômico, como o hélio, os átomos não interagem; a equação dá a sua entropia sem constante arbitrária. |
| equação funcional de Cauchy | _Cauchy's functional equation_ | É a equação $g(s + t) = g(s) + g(t)$; entre as funções contínuas, só as retas pela origem, $g(t) = ct$, a resolvem. |
| $\pm$, erro-padrão | _standard error_ | É o desvio-padrão da estimativa entre amostras repetidas. |
| espaço amostral $\Omega$ | _sample space_ | $\Omega$ é o conjunto de todos os resultados possíveis; num dado, {1, 2, 3, 4, 5, 6}. |
| espaço de fase | _phase space_ | Cada ponto do espaço de fase é um estado mecânico completo: posição $q$ e momento $p$ de cada partícula. Com $N$ partículas em 3D, ele tem $6N$ dimensões. |
| esperança $\mathbb{E}$ | _expectation, expected value_ | $\mathbb{E}[g(X)] = \sum_x P(x) g(x)$, ou $\int f(x) g(x)\,dx$, é a média de $g$ ponderada pelas probabilidades. No dado honesto, $\mathbb{E}[X] = 3.5$. O índice diz qual distribuição pondera: $\mathbb{E}_P[g] = \int p(x) g(x)\,dx$. |
| estimador de máxima verossimilhança | _maximum likelihood estimator, MLE_ | A verossimilhança é a probabilidade dos dados vista como função do parâmetro. O EMV é o parâmetro que a maximiza; 7 caras em 10 lançamentos dão $\hat{p} = 0.7$. |
| estimativa, estimador | _estimate, estimator_ | Um estimador é uma fórmula aplicada à amostra para adivinhar um parâmetro da população, como $\bar{x}$ para $\mu$; o número que sai é a estimativa. |
| evento | _event_ | Um evento é um conjunto de resultados, como "o dado deu par" = {2, 4, 6}. |
| evidência | _evidence, marginal likelihood_ | O denominador da fórmula de Bayes, $P(\text{dados}) = \sum_h P(h) P(\text{dados} \mid h)$; não depende da hipótese e só faz a posterior somar 1. No Exemplo 2, $P(t = 1) = 0.059$. |
| filtração | _filtration_ | É uma sequência de complexos encaixados, cada um contido no seguinte; descer $t$ só acrescenta arestas e cliques. |
| forma quadrática $v^\top S v$ | _quadratic form_ | É o número $\sum_{i,j} v_i S_{ij} v_j$. Com $S$ de linhas $(2, 1)$ e $(1, 2)$ e $v = (1, 1)$, vale 6. |
| forward KL | _forward KL_ | Ajustar o modelo $Q$ minimizando $D_{KL}(P \Vert Q)$, com os pesos de $P$; o ajuste cobre toda a massa de $P$. Na Ilustração 5, sai $\mathcal{N}(0, 2.09^2)$, sobre as duas corcovas. Bishop e Murphy trocam os nomes _forward_ e _reverse_. |
| função côncava, tangente | _concave function, tangent line_ | Uma função é côncava quando o segmento entre dois pontos do gráfico fica abaixo dele; o $\ln$ é côncavo, e $\ln 2 = 0.69$ fica acima de $(\ln 1 + \ln 3)/2 = 0.55$. A tangente é a reta que toca a curva num ponto com a mesma inclinação. |
| função contínua | _continuous function_ | Uma mudança pequena em $p$ dá uma mudança pequena em $h(p)$, sem saltos. |
| função convexa | _convex function_ | Uma função é convexa quando o segmento entre dois pontos do gráfico fica acima dele, como $x^2$; é o espelho da côncava. |
| função de distribuição acumulada empírica | _empirical CDF_ | $F_m(z)$ é a fração dos $m$ pontos com valor $\leq z$; ela sobe em degraus de $1/m$, de 0 a 1. |
| função gama $\Gamma$ | _gamma function_ | $\Gamma$ estende o fatorial aos reais: $\Gamma(n) = (n-1)!$, e $\Gamma(5) = 24$. A digama $\psi$, definida a partir dela, vale $\psi(1) = -0.5772$ e cresce como $\ln n$. |
| gaussiana multivariada | _multivariate normal distribution_ | A densidade é $\frac{1}{\sqrt{(2\pi)^d \det \Sigma}} e^{-\frac{1}{2}(x - \mu)^\top \Sigma^{-1}(x - \mu)}$, e as curvas de nível são elipses (elipsoides em $d = 3$, hiperelipsoides em $d > 3$). Com variâncias 1 e correlação 0.8, a altura máxima é 0.265. |
| grafo, vértice, aresta | _graph, vertex, edge_ | Um grafo é um conjunto de pontos, os vértices, com ligações entre pares, as arestas. Aqui, cada variável é um vértice, e cada correlação forte é uma aresta. |
| hipérbole | _hyperbola_ | É a curva de $x^2 - y^2 = 1$: dois ramos abertos que nunca se fecham. Ela aparece quando a forma quadrática tem um autovalor de cada sinal. |
| histograma | _histogram_ | É o gráfico de barras com a contagem de pontos em cada bin. |
| iid | _independent and identically distributed_ | Observações iid são independentes entre si e vêm todas da mesma distribuição, como jogadas repetidas do mesmo dado. |
| independência | _independence_ | $X$ e $Y$ são independentes quando $P(x, y) = P(x)P(y)$ para todo par; saber $y$ não muda a chance de $x$. |
| informação mútua | _mutual information_ | $I(X; Y) = H(X) - H(X \mid Y)$: quanto conhecer $y$ reduz, em média, a incerteza sobre $x$; é a KL entre a conjunta e o produto das marginais. Com o dado escolhido e 10 jogadas, 0.59 bit. |
| interseção $\cap$ | _intersection_ | $A \cap B$ são os resultados que estão nos dois eventos ao mesmo tempo. |
| invariância por reparametrização | _reparametrization invariance_ | Uma quantidade é invariante quando não muda se cada variável passa por uma troca inversível e suave, como metros para centímetros. A KL e a informação mútua são; a entropia diferencial não, porque ganha $\ln 100 = 4.6$ nats nessa troca. |
| inversível | _invertible / nonsingular_ | Uma matriz é inversível quando tem inversa, o que equivale a determinante diferente de zero. |
| $k$-ésimo vizinho mais próximo | _k-nearest neighbor_ | É o ponto da amostra que fica em $k$-ésimo lugar quando os outros são ordenados pela distância. |
| lei da probabilidade total | _law of total probability_ | Com eventos $A_i$ que partem $\Omega$, $P(B) = \sum_i P(A_i) P(B \mid A_i)$: a chance de $B$ somada caso a caso. No Exemplo 2, $P(t = 1) = 0.95 \cdot 0.01 + 0.05 \cdot 0.99 = 0.059$. |
| lei de inércia de Sylvester | _Sylvester's law of inertia_ | Trocar $S$ por $C^\top S C$, com $C$ inversível, muda os autovalores, mas não quantos são positivos, negativos ou nulos. A sela de autovalores 3 e $-1$ vira uma de $14.81$ e $-0.81$. |
| lei dos grandes números | _law of large numbers_ | A fração de vezes que um evento ocorre se aproxima da sua probabilidade quando o número de ensaios cresce; 10 mil lançamentos de moeda dão cara entre 49% e 51% em 95% das vezes. |
| limiar | _threshold_ | É o corte $t$: pares com $\lvert r \rvert \geq t$ ganham aresta, e os outros não. |
| limitante superior | _upper bound_ | É um número que se garante ser maior ou igual ao valor verdadeiro. |
| log loss | _log loss, binary cross-entropy_ | Um exemplo com rótulo $$y \in \{0, 1\}$$ e probabilidade prevista $q$ custa $-[y \ln q + (1 - y)\ln(1 - q)]$; com $y = 1$, $q = 0.9$ custa 0.105 nat, e $q = 0.1$ custa 2.30. |
| logaritmo da razão de verossimilhança | _log-likelihood ratio_ | $\log_2 \frac{P(x)}{Q(x)}$: os bits de evidência que o resultado $x$ dá a favor de $P$ contra $Q$; a KL é a média dele sob $P$. Para honesto contra viciado, uma face de 1 a 5 dá 0.74 bit, e um 6, $-1.58$. |
| logaritmo e raiz de matriz | _matrix logarithm, matrix square root_ | São definidos aplicando a função a cada autovalor. A raiz de $\operatorname{diag}(4, 9)$ é $\operatorname{diag}(2, 3)$. |
| mass-covering | _mass-covering, inclusive_ | Comportamento do ajuste por forward KL: o modelo põe massa onde $P$ tem massa, mesmo que isso o espalhe sobre os vales. |
| matriz de inércia | _inertia tensor_ | É a matriz $3 \times 3$ que diz quanto um corpo resiste a girar em torno de cada eixo; seus autovetores são os eixos em que ele gira sem bambolear. |
| matriz densidade, mecânica quântica | _density matrix_ | Na física, a matriz densidade descreve o estado de um sistema quântico, e seus autovalores são as probabilidades dos estados puros. |
| matriz diagonal, $\operatorname{diag}$ | _diagonal matrix_ | Uma matriz diagonal só tem números na diagonal e zero no resto. $\operatorname{diag}(a, b)$ multiplica a primeira coordenada por $a$ e a segunda por $b$. |
| matriz identidade $I$ | _identity matrix_ | $I$ tem 1 na diagonal e 0 no resto e deixa todo vetor como está: $Iv = v$. |
| matriz inversa $\Sigma^{-1}$ | _matrix inverse_ | $A^{-1}$ desfaz $A$: $A^{-1}A = I$. Ela tem os mesmos autovetores de $A$ e autovalores $1/\lambda_i$, e só existe se nenhum $\lambda_i$ é zero. |
| matriz jacobiana | _Jacobian matrix_ | A entrada $(i, j)$ é $\partial g_i / \partial x_j$, quanto a saída $i$ muda por unidade da entrada $j$; em 1D, ela é a derivada $g'(x)$. |
| matriz ortogonal | _orthogonal matrix_ | Colunas de comprimento 1 e perpendiculares entre si, $U^\top U = I$; gira ou reflete sem mudar comprimentos. |
| matriz simétrica | _symmetric matrix_ | $A$ é simétrica quando $A = A^\top$, isto é, $A_{ij} = A_{ji}$; toda covariância é assim, porque $\mathrm{cov}(X, Y) = \mathrm{cov}(Y, X)$. |
| matriz singular | _singular matrix_ | Uma matriz singular tem determinante zero, ou seja, algum autovalor zero, e não tem inversa. |
| matriz triangular inferior | _lower triangular matrix_ | Todos os números acima da diagonal são zero, como na matriz de linhas $(2, 0)$ e $(1, 1)$. |
| matrizes que comutam | _commuting matrices_ | $AB = BA$. Para simétricas, isso equivale a ter os mesmos autovetores. |
| mecânica estatística, microestado, constante de Boltzmann $k_B$ | _statistical mechanics, microstate, Boltzmann constant_ | Um microestado é uma configuração exata de todas as partículas, e $k_B = 1.38 \times 10^{-23}$ J/K converte nats em joule por kelvin. |
| média e variância | _mean, variance_ | A média é o valor esperado, $\mathbb{E}[X]$. A variância é a média do quadrado do desvio até a média, $\mathbb{E}[(X - \mu)^2]$; um dado honesto tem média 3.5 e variância 2.92. |
| mediana | _median_ | É o valor que deixa metade dos dados abaixo e metade acima; é o quantil de 50%. |
| mínimos quadrados, eliminação de Gauss | _least squares, Gaussian elimination_ | Mínimos quadrados escolhe os parâmetros que minimizam a soma dos quadrados dos erros. A eliminação de Gauss resolve um sistema linear zerando variáveis linha a linha. |
| mistura | _mixture distribution_ | Sorteia-se uma moeda e depois um ponto de $P$ ou de $Q$; a densidade é a média das duas. |
| mode-seeking | _mode-seeking, exclusive_ | Comportamento do ajuste por reverse KL: o modelo se concentra num modo de $P$ e ignora os outros. |
| Monte Carlo | _Monte Carlo estimation_ | Sorteiam-se muitos pontos de $P$ e calcula-se a média de $\ln p - \ln q$; o erro cai como $1/\sqrt{n}$, e 4 vezes mais pontos cortam o erro pela metade. |
| mudança de variável | _change of variables formula_ | Esticar a reta por um fator 100 espalha a mesma massa num trecho 100 vezes maior, e a densidade cai 100 vezes. |
| não paramétrico | _nonparametric_ | Um método não paramétrico não supõe uma família de distribuições com poucos parâmetros, como a normal com $\mu$ e $\sigma$. |
| nat | _nat_ | A unidade de informação com logaritmo natural; 1 nat vale $1/\ln 2 = 1.443$ bit. |
| norma $\lVert \cdot \rVert$ | _Euclidean norm_ | É o comprimento do vetor, $\sqrt{\sum_i z_i^2}$; $\lVert (3, 4) \rVert = 5$. |
| norma de Frobenius | _Frobenius norm_ | $\lVert A \rVert_F = \sqrt{\sum_{i,j} A_{ij}^2}$ trata a matriz como um vetor de $p^2$ números; a de $I_2$ vale $\sqrt{2} = 1.41$. |
| normal bivariada | _bivariate normal_ | É a gaussiana multivariada com $d = 2$, definida por duas médias, duas variâncias e uma correlação $\rho$. |
| normalizar, vetor unitário | _normalize, unit vector_ | Normalizar é dividir o vetor pelo seu comprimento, e $(1, 1)$ vira $(1, 1)/\sqrt{2}$, de comprimento 1. |
| notação $\mathcal{N}(\mu, \sigma^2)$ | _normal distribution notation_ | É a gaussiana de média $\mu$ e variância $\sigma^2$; o segundo argumento é a variância, e não o desvio. |
| notação $X \sim$ | _distributed as_ | "$X \sim D$" se lê "$X$ segue a distribuição $D$". |
| $\ln$, número $e$ | _natural logarithm, Euler's number_ | $e = 2.718$, e $\ln$ é o logaritmo nessa base: $\ln e = 1$, $\ln 1 = 0$. |
| p-valor | _p-value_ | É a probabilidade de ver um afastamento igual ou maior se a hipótese nula fosse verdade; $4 \times 10^{-129}$ diz que isso praticamente nunca aconteceria. |
| palavra de código, código de prefixo | _codeword, prefix code_ | Palavra de código é a sequência de bits de cada símbolo. Num código de prefixo nenhuma palavra começa outra, e por isso a sequência se decodifica sem separador. |
| PCA, componentes principais | _principal component analysis_ | Acha as direções de maior variância de uma nuvem: os autovetores da covariância, em ordem de autovalor. No táxi, a primeira componente de (ln distância, ln duração) tem variância 1.155, e a segunda, 0.126. |
| poliedro convexo | _convex polyhedron_ | É um sólido de faces planas sem reentrâncias, como o cubo. |
| posterior | _posterior_ | A posterior $P(x \mid y)$ é a probabilidade de cada hipótese depois de ver o dado $y$; a prior é $P(x)$, antes. No Exemplo 3, a posterior da urna 6, com 6 pretas em 10, é 0.276, contra 1/11 = 0.091 de prior. |
| postos | _ranks_ | O posto é a posição do valor na lista ordenada; os valores (3.1, 10, 0.5) têm postos (2, 3, 1). |
| princípio da máxima entropia | _maximum entropy principle_ | Entre as distribuições que respeitam o que se sabe, escolhe-se a de maior entropia, que supõe menos. |
| prior | _prior_ | $P(h)$, a crença sobre a hipótese antes dos dados. No Exemplo 3, cada urna tem prior $1/11 = 0.091$. |
| probabilidade marginal, regra do produto, regra da soma | _marginal probability, product rule, sum rule_ | Regra do produto: $P(a, b) = P(a)P(b \mid a)$. Regra da soma: $P(a) = \sum_b P(a, b)$. Marginal é a probabilidade de uma variável com a outra somada fora. |
| produto de matrizes | _matrix multiplication_ | A entrada $(i, j)$ de $AB$ é a soma dos produtos da linha $i$ de $A$ pela coluna $j$ de $B$. |
| produto interno | _inner product, dot product_ | $u^\top v = \sum_i u_i v_i = \lVert u \rVert \lVert v \rVert \cos\theta$; $(1, 0)$ e $(1, 1)$ dão 1. |
| projeção $u_i^\top(x - \mu)$ | _projection, coordinate in eigenbasis_ | Com $u_i$ de comprimento 1, $u_i^\top z$ é o comprimento da sombra de $z$ sobre o eixo $u_i$, a coordenada de $z$ nesse eixo. |
| projetor $x_i x_i^\top$ | _rank-one projector_ | Com $x_i$ de comprimento 1, $x_i x_i^\top$ leva qualquer vetor à sua sombra sobre $x_i$. $\rho$ é a soma desses projetores, com pesos $p_i$. |
| propriedade cíclica do traço | _cyclic property of the trace_ | É $\operatorname{Tr}(ABC) = \operatorname{Tr}(BCA) = \operatorname{Tr}(CAB)$. O caso usado é $z^\top B z = \operatorname{Tr}(B z z^\top)$; com $B$ de linhas $(2, 1)$ e $(1, 3)$ e $z = (1, 2)$, os dois lados dão 18. |
| quantil | _quantile_ | O quantil de $q$% é o valor com $q$% dos dados abaixo dele. Os de 25%, 50% e 75% são os quartis, e o de 50% é a mediana. |
| quociente de Rayleigh | _Rayleigh quotient_ | $R(v) = v^\top S v / v^\top v$, a forma quadrática na direção $v$; fica entre o menor e o maior autovalor. Com $S$ de linhas $(2, 1)$ e $(1, 2)$, $R(1, 0) = 2$ e $R(1, 1) = 3$. |
| razão de verossimilhança | _likelihood ratio_ | É $P(\text{dado} \mid H_1) / P(\text{dado} \mid H_2)$: quantas vezes o dado é mais provável sob uma hipótese que sob a outra. No Exemplo 4, nenhum 6 em 10 é $(5/6)^{10} / (1/2)^{10} = 165$ vezes mais provável no honesto. |
| regra da cadeia | _chain rule_ | $H(X, Y) = H(X) + H(Y \mid X)$: a incerteza do par é a de uma variável mais a que sobra da outra. Sai de $P(x, y) = P(x) P(y \mid x)$ tomada em log e em média, e não tem relação com a regra da cadeia da derivada. Com o dado e 10 jogadas, $3.463 = 3.055 + 0.408$. |
| regularização ridge | _ridge / Tikhonov regularization_ | Somar uma constante à diagonal, $S + c I$, soma $c$ a cada autovalor e mantém os autovetores. No Exemplo 10, somar 0.7167 leva o autovalor $-0.7076$ a 0.0091. |
| rejeitar a hipótese nula | _reject the null hypothesis_ | Rejeitar é concluir que a hipótese nula não explica os dados, em geral quando o p-valor fica abaixo de 0.05. |
| relação monótona | _monotonic relationship_ | Numa relação monótona, $y$ só sobe (ou só desce) quando $x$ sobe, mesmo que não em linha reta, como $y = e^x$. |
| reparametrização inversível e suave | _diffeomorphism, smooth invertible transformation_ | É uma troca de escala que se desfaz e tem derivada contínua, como $x \mapsto e^x$ ou metros para centímetros. |
| réplicas | _replications, simulation runs_ | Cada réplica sorteia uma amostra nova do mesmo modelo e refaz a estimativa; a média das 300 estima o viés. |
| reverse KL | _reverse KL_ | Ajustar $Q$ minimizando $D_{KL}(Q \Vert P)$, com os pesos de $Q$; o ajuste se fixa num modo de $P$. Na Ilustração 5, sai $\mathcal{N}(2.00, 0.61^2)$, sobre uma corcova só. |
| rotação | _rotation_ | É uma matriz ortogonal de determinante 1. Em 2D ela tem linhas $(\cos\theta, -\sin\theta)$ e $(\sin\theta, \cos\theta)$ e gira o plano de $\theta$ sem mudar comprimentos. |
| scikit-learn, `mutual_info_*` | _scikit-learn_ | É uma biblioteca Python de aprendizado de máquina. As duas funções `mutual_info_*` estimam a informação mútua por vizinhos mais próximos e devolvem nats. |
| score de crédito | _credit score_ | É o número, de 300 a 850 na Ilustração 8, que o modelo dá a cada cliente; score maior significa menor risco previsto. |
| scorecard | _credit scorecard_ | É um modelo de crédito em forma de tabela de pontos: cada faixa de cada variável soma pontos, e o total é o score. |
| segundo momento | _second moment_ | O $k$-ésimo momento é $\mathbb{E}[X^k]$. O primeiro dá a média, o segundo (centrado) a variância e a covariância, o terceiro a assimetria e o quarto as caudas. |
| semidefinida positiva | _positive semidefinite, PSD_ | $S$ é semidefinida positiva quando $v^\top S v \geq 0$ para todo $v$: admite variância zero numa direção, mas nunca negativa. Equivale a autovalores $\geq 0$. A matriz de diagonal 1 e fora da diagonal 1.2 não é: tem autovalor $-0.2$. |
| sensibilidade e especificidade | _sensitivity, specificity_ | Sensibilidade é $P(\text{teste}+ \mid \text{doente})$, e especificidade é $P(\text{teste}- \mid \text{saudável})$. "Acurácia" (*accuracy*) tem outro sentido: a fração de acertos sobre todos. |
| soma de Riemann, integral | _Riemann sum, integral_ | A integral $\int f\,dx$ é a área sob $f$, e a soma de Riemann é a sua aproximação por retângulos de largura $\Delta$. A soma tende à área quando $\Delta \to 0$. |
| sorteio com reposição | _sampling with replacement_ | A bola volta à urna depois de cada sorteio, e a chance de preta fica a mesma em todos. |
| suavização aditiva $\varepsilon$ | _additive / Laplace smoothing_ | Soma-se uma constante pequena a cada fração para que nenhum bin seja zero, e o resultado depende da constante escolhida. |
| subaditividade, P4 | _union bound / subadditivity_ | A união nunca passa da soma, porque a soma conta duas vezes o que os eventos têm em comum. |
| subespaço, medida zero | _subspace, measure zero / null set_ | Uma reta dentro do plano é um subespaço de área zero; uma densidade 2D dá probabilidade zero a ela. |
| supremo $\sup$ | _supremum_ | É o menor valor que nenhum termo ultrapassa; na prática, o máximo da diferença entre as duas escadas. |
| target, rótulo, classificação binária | _target, label, binary classification_ | O target é a variável que o modelo prevê; numa classificação binária ele tem 2 valores, como "pagou" e "não pagou", e cada valor de um exemplo é o seu rótulo. |
| tempo polinomial | _polynomial time_ | O número de passos cresce como $n^k$, com $k$ fixo, e não como $2^n$; com $n = 100$, $n^3 = 10^6$ passos, contra $1.27 \times 10^{30}$. |
| teorema espectral | _spectral theorem_ | Toda matriz simétrica real se escreve $S = U \Lambda U^\top$, com $U$ ortogonal e $\Lambda$ diagonal real: girar até os eixos, esticar cada eixo e girar de volta. Cauchy provou em 1829. |
| termo cruzado | _cross term_ | Ao expandir $(a - b)^\top A (a - b)$, o termo cruzado é a parte $-2a^\top A b$, que mistura $a$ e $b$. |
| teste de hipótese | _hypothesis test_ | Um teste supõe uma hipótese nula, como "as duas amostras vêm da mesma distribuição", e mede quão raro seria o dado observado se ela fosse verdade. |
| toro | _torus_ | É a superfície de uma rosquinha, com 1 buraco no meio. |
| traço | _trace_ | $\operatorname{Tr} S$ é a soma da diagonal, igual à soma dos autovalores. A matriz de linhas $(2, 1)$ e $(1, 2)$ tem traço $4 = 3 + 1$. |
| transbordar, zerar | _overflow, underflow_ | Um float64 só vai até $1.8 \times 10^{308}$ e desce até $2.2 \times 10^{-308}$ sem perder precisão; 1000 autovalores iguais a 0.1 dão $10^{-1000}$, que vira 0. |
| transformação afim, $\mathbb{R}^2$ | _affine transformation, real plane_ | $\mathbb{R}^2$ é o plano de pares de reais. $y = Ax + b$ gira, estica ou cisalha com $A$ e depois desloca com $b$. |
| transposta $^\top$ | _transpose_ | $A^\top$ troca linhas por colunas, e um vetor coluna vira linha. |
| triangulação | _triangulation_ | É o corte de uma superfície em triângulos colados pelas bordas. O cubo pode ser cortado em 12 ou em 48 triângulos, e $\chi$ dá 2 nos dois casos. |
| união disjunta | _disjoint union_ | É juntar dois complexos sem nenhum vértice em comum. |
| variância do estimador | _estimator variance, bias-variance trade-off_ | A variância do estimador mede quanto a estimativa oscila de uma amostra para outra. Um $k$ maior a reduz e aumenta o viés. |
| variável aleatória | _random variable_ | É uma regra que dá um número a cada resultado do experimento; "soma de dois dados" vale 7 no resultado (3, 4). |
| variável contínua | _continuous random variable_ | Uma variável contínua assume qualquer valor real num intervalo, como uma altura, e não uma lista finita. |
| verossimilhança | _likelihood_ | $P(\text{dados} \mid h)$ vista como função da hipótese $h$. No Exemplo 3, com 6 pretas em 10, a urna 6 tem verossimilhança $\binom{10}{6} 0.6^6 0.4^4 = 0.251$. |
| vetor, $\mathbb{R}^p$ | _p-dimensional real space, vector_ | Um vetor de $\mathbb{R}^p$ é uma lista de $p$ números reais. Uma corrida de táxi com (ln distância, ln duração) é um vetor de $\mathbb{R}^2$. |
| viés, não viesado | _bias, unbiased_ | Viés é a diferença entre a média do estimador, em muitas amostras, e o valor verdadeiro; um estimador não viesado tem viés zero. Com $n = 5$, dividir por $n$ dá em média 80% da variância, um viés de $-20\%$. |
| whitening | _whitening_ | Multiplicar $x - \mu$ por $L^{-1}$, com $L L^\top = \Sigma$, deixa as variáveis sem correlação e com variância 1: é a padronização $(x - \mu)/\sigma$ em várias dimensões. |

<br/>

## referências

[^mackay]: {% reference davidmackay2003 %} Seções 2.1, 2.4, 2.6 e 8.1; versão 7.2, de 2005.
[^shannon]: {% reference shannon1948 %} Seção 6 e apêndice 2. O caminho pelas quatro propriedades de $h$ é uma reconstrução de livro-texto: o artigo axiomatiza a média $H$, pedindo continuidade, crescimento com o número de resultados equiprováveis e decomposição em escolhas sucessivas (a da seção 2.5 do MacKay), e mostra que a única forma possível é $-K \sum_i p_i \log p_i$. O próprio Shannon escreve que o teorema não é necessário para a teoria e serve para dar plausibilidade às definições.
[^cover_kl]: {% reference cover2006 %} Seções 2.3 e 2.6 (eq. 2.94) e teorema 5.4.3 ("wrong code").
[^cover_20q]: {% reference cover2006 %} Seção 5.7, equivalência entre código e o jogo das 20 perguntas.
[^cover_maxent]: {% reference cover2006 %} Teorema 8.6.5.
[^wiki_entropia_termo]: {% reference wiki_entropia_termo %}
[^fitzpatrick_entropia]: {% reference fitzpatrick_entropia %}
[^grimus2013]: {% reference grimus2013 %}
[^script_numeros]: {% reference script_numeros %}
[^script_continua]: {% reference script_continua %}
[^script_multivariada]: {% reference script_multivariada %}
[^script_decomposicao_kl]: {% reference script_decomposicao_kl %}
[^script_ksg_vies]: {% reference script_ksg_vies %}
[^script_quantica]: {% reference script_quantica %}
[^script_euler_checagens]: {% reference script_euler_checagens %}
[^script_urnas]: {% reference script_urnas %}
[^script_informacao]: {% reference script_informacao %}
[^script_divergencias]: {% reference script_divergencias %}
[^script_informacao_mutua]: {% reference script_informacao_mutua %}
[^script_euler]: {% reference script_euler %}
[^cover2006]: {% reference cover2006 %} Cap. 8 (entropia diferencial), seções 8.1 a 8.6.
[^jeffreys1946]: {% reference jeffreys1946 %} Definição de J como a soma das duas KL, conferida em Lin (1991), eq. 2.2.
[^lpc_yurdakul]: {% reference lpc_yurdakul %} Teorema 3.3 e conclusão.
[^kullback1951]: {% reference kullback1951 %} A carreira dos dois na NSA está nos verbetes da Wikipedia sobre [Kullback][w_kullback] e [Leibler][w_leibler].
[^tribus1971]: {% reference tribus1971 %} O texto citado é "no one knows what entropy really is, so in a debate you will always have the advantage".
[^price1984]: {% reference price1984 %}
[^cover_stein]: {% reference cover2006 %} Teoremas 11.8.1 e 11.8.3 (lema de Chernoff-Stein).
[^script_multidimensional]: {% reference script_multidimensional %}
[^kessy2018]: {% reference kessy2018 %}
[^deisenroth2020]: {% reference deisenroth2020 %}
[^mactutor_eigen]: {% reference mactutor_eigen %}
[^bishop_casca]: {% reference bishop2006 %} Seção 1.4, figura 1.23.
[^wiki_spectral]: {% reference wiki_spectral %}
[^rayleigh1877]: {% reference rayleigh1877 %}
[^hilbert1906]: {% reference hilbert1906 %}
[^pearson1901]: {% reference pearson1901 %}
[^hotelling1933]: {% reference hotelling1933 %}
[^ledoit2004honey]: {% reference ledoit2004honey %}
[^wiki_linfoot]: {% reference wiki_linfoot %}
[^hawkins1975]: {% reference hawkins1975 %}
[^mahalanobis1936]: {% reference mahalanobis1936 %} A primeira versão do D², para medidas antropométricas, é de 1930.
[^benoit1924]: {% reference benoit1924 %}
[^bishop2006]: {% reference bishop2006 %} Seção 10.1.2, figuras 10.2 e 10.3. O Bishop chama de reversa a $D_{KL}(P \Vert Q)$ e o Murphy chama de reversa a $D_{KL}(Q \Vert P)$; aqui as direções vão pela fórmula.
[^minka2005]: {% reference minka2005 %} Seção 3; os termos inclusiva e exclusiva são de Frey et al., citados ali.
[^taplin2019]: {% reference taplin2019 %} Seção 1, com Karakoulas (2004) e Siddiqi.
[^dupisanie2023]: {% reference dupisanie2023 %} Seção 2, que cita os cortes de Lewis (1992).
[^siddiqi2005]: {% reference siddiqi2005 %}
[^good1979]: {% reference good1979 %}
[^kolmogorov1933]: {% reference kolmogorov1933 %}
[^smirnov1939]: {% reference smirnov1939 %}
[^kozachenko1987]: {% reference kozachenko1987 %}
[^sylvester1852]: {% reference sylvester1852 %}
[^nannyml_drift]: {% reference nannyml_drift %}
[^wiki_nevasca2016]: {% reference wiki_nevasca2016 %}
[^lpc_kaggle_nyc_taxi]: {% reference lpc_kaggle_nyc_taxi %}
[^script_taxi]: {% reference script_taxi %}
[^script_ilustracoes]: {% reference script_ilustracoes %}
[^lin1991]: {% reference lin1991 %} Eqs. 2.2 e 3.1 a 3.5.
[^endres2003]: {% reference endres2003 %}
[^durrieu2012]: {% reference durrieu2012 %} Eqs. 13 a 18. O limitante coincide com a aproximação variacional de Hershey e Olsen quando o primeiro argumento é uma gaussiana só.
[^linfoot1957]: {% reference linfoot1957 %} Definição conferida em Shevlyakov e Vasilevskiy (2017), eq. 1.
[^shevlyakov2017]: {% reference shevlyakov2017 %}
[^kraskov2004]: {% reference kraskov2004 %} Eqs. 8 e 9; recomendação de k na seção III.
[^ross2014]: {% reference ross2014 %} Eqs. 1 e 2.
[^higham2002]: {% reference higham2002 %} Seções 1 e 3.1.
[^carlen2010]: {% reference carlen2010 %} Seção 1.1 e teorema 2.11 (desigualdade de Klein).
[^umegaki1962]: {% reference umegaki1962 %} Atribuição conferida em Vedral (2002).
[^vedral2002]: {% reference vedral2002 %} Seção II.E.
[^lu2024]: {% reference lu2024 %} Seção 1, fórmula para a normal bivariada.
[^ledoit2004]: {% reference ledoit2004 %} Seção 2.1.
[^sturges1926]: {% reference sturges1926 %} Caso I, p. 65.
[^freedman1981]: {% reference freedman1981 %} Regra (1.8).
[^lehmann2005]: {% reference lehmann2005 %} Seção 6.9.
[^edelsbrunner2010]: {% reference edelsbrunner2010 %} Caps. I.4, III.1, III.2 e IV.2.
[^dlotko2023]: {% reference dlotko2023 %} Definições 2.11 e 2.12 e o teorema de estabilidade.
[^karp1972]: {% reference karp1972 %} p. 94, item 3 (CLIQUE).

[w_entropia]: https://pt.wikipedia.org/wiki/Entropia_da_informa%C3%A7%C3%A3o
[w_cauchy]: https://en.wikipedia.org/wiki/Cauchy%27s_functional_equation
[w_kl]: https://en.wikipedia.org/wiki/Kullback%E2%80%93Leibler_divergence
[w_gibbs]: https://en.wikipedia.org/wiki/Gibbs%27_inequality
[w_im]: https://pt.wikipedia.org/wiki/Informa%C3%A7%C3%A3o_m%C3%BAtua
[w_hdif]: https://en.wikipedia.org/wiki/Differential_entropy
[w_jsd]: https://pt.wikipedia.org/wiki/Diverg%C3%AAncia_de_Jensen%E2%80%93Shannon
[w_jensen]: https://pt.wikipedia.org/wiki/Desigualdade_de_Jensen
[w_digama]: https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_digama
[w_sylvester]: https://pt.wikipedia.org/wiki/Lei_de_in%C3%A9rcia_de_Sylvester
[w_matdens]: https://pt.wikipedia.org/wiki/Matriz_densidade
[w_vonneumann]: https://pt.wikipedia.org/wiki/Entropia_de_von_Neumann
[w_pearson]: https://pt.wikipedia.org/wiki/Coeficiente_de_correla%C3%A7%C3%A3o_de_Pearson
[w_spearman]: https://pt.wikipedia.org/wiki/Coeficiente_de_correla%C3%A7%C3%A3o_de_postos_de_Spearman
[w_mahal]: https://pt.wikipedia.org/wiki/Dist%C3%A2ncia_de_Mahalanobis
[w_cholesky]: https://pt.wikipedia.org/wiki/Fatora%C3%A7%C3%A3o_de_Cholesky
[w_ks]: https://pt.wikipedia.org/wiki/Teste_Kolmogorov-Smirnov
[w_complexo]: https://pt.wikipedia.org/wiki/Complexo_simplicial
[w_euler]: https://pt.wikipedia.org/wiki/Caracter%C3%ADstica_de_Euler
[w_betti]: https://pt.wikipedia.org/wiki/N%C3%BAmero_de_Betti
[w_clique]: https://pt.wikipedia.org/wiki/Clique
[w_kullback]: https://en.wikipedia.org/wiki/Solomon_Kullback
[w_leibler]: https://en.wikipedia.org/wiki/Richard_Leibler
[w_jeffreys]: https://pt.wikipedia.org/wiki/Harold_Jeffreys
[w_espectral]: https://pt.wikipedia.org/wiki/Teorema_espectral
[w_pcmahal]: https://pt.wikipedia.org/wiki/Prasanta_Chandra_Mahalanobis
[w_alcholesky]: https://pt.wikipedia.org/wiki/Andr%C3%A9-Louis_Cholesky
[w_turing]: https://pt.wikipedia.org/wiki/Alan_Turing
[w_kolmogorov]: https://pt.wikipedia.org/wiki/Andrei_Kolmogorov
[w_smirnov]: https://pt.wikipedia.org/wiki/Nikolai_Smirnov_(matem%C3%A1tico)
[w_linfoot]: https://pt.wikipedia.org/wiki/Edward_Linfoot
[w_beta]: https://pt.wikipedia.org/wiki/Distribui%C3%A7%C3%A3o_beta
[w_gram]: https://en.wikipedia.org/wiki/Gram_matrix
[w_rayleigh]: https://pt.wikipedia.org/wiki/John_William_Strutt
[w_hilbert]: https://pt.wikipedia.org/wiki/David_Hilbert
[w_vonneumann_p]: https://pt.wikipedia.org/wiki/John_von_Neumann
[w_pca]: https://pt.wikipedia.org/wiki/An%C3%A1lise_de_componentes_principais
[w_kpearson]: https://pt.wikipedia.org/wiki/Karl_Pearson
[w_hotelling]: https://pt.wikipedia.org/wiki/Harold_Hotelling
[w_leuler]: https://pt.wikipedia.org/wiki/Leonhard_Euler
[w_lagrange]: https://pt.wikipedia.org/wiki/Joseph-Louis_Lagrange
[w_acauchy]: https://pt.wikipedia.org/wiki/Augustin-Louis_Cauchy
[w_jjsylvester]: https://pt.wikipedia.org/wiki/James_Joseph_Sylvester
[w_bishop]: https://pt.wikipedia.org/wiki/Christopher_Bishop
[w_good]: https://en.wikipedia.org/wiki/I._J._Good
