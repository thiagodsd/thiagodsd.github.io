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

## probabilidade

<p class="topico">probabilidade</p>

### construção axiomática de kolmogorov

Dados eventos $A_1, A_2, \dots ,A_n \in \mathcal{A}$, disjuntos, em que $\mathcal{A}$ é uma $\sigma$-álgebra do conjunto $\Omega$, denotando $P(A_i)$ a probabilidade de $A_i$, segue uma função $P$ definida em $\mathcal{A}$ satisfazendo

A1. $P(A) \geq 0$

A2. $P(\Omega) = 1$

A3. $P \left( \bigcup_{n=1}^{\infty} A_n \right) = \sum_{n=1}^{\infty} P(A_n)$

é chamada **medida de probabilidade** em $\mathcal{A}$ e satisfaz as seguintes propriedades

P1. $P(A^c) = 1 - P(A)$

P2. $0 \leq P(a) \leq 1$

P3. $A_1 \subset A_2 \Rightarrow P(A_1) \leq P(A_2)$

P4. $P \left( \bigcup_{i=1}^{\infty} A_i \right) \leq \sum_{i=1}^{\infty} P(A_i)$

P5. $A_n \uparrow A \Rightarrow P(A_n) \uparrow P(A)$ e $A_n \downarrow A \Rightarrow P(A_n) \downarrow P(A)$

<br/>

### probabilidade condicional

A probabilidade condicional do evento $A$ dada observação de $B$ pode ser definida como

$$P(A  \mid  B) = \frac{P(A \cap B)}{P(B)} \label{eq:probabilidade-condicional-1} $$

expresando um resultado intuitivo: dados $n$ ensaios independentes de $A$ e $B$, no limite de $n \to \infty$ é razoável que

$$P(A \mid B) \sim \frac{1}{n} \left( \frac{\text{ocorrências de A e B}}{\text{ocorrências de B}} \right) \label{eq:probabilidade-condicional-2} $$

Disso segue que

- $P(A \cap B) = P(B)P(A \mid B)$
- $P(A \cap B \cap C) =$ $P(A)P(B \mid A)P(C \mid A \cap B)$

esse segundo resultando podendo ser generalizado para o **teorema da probabilidade composta**, onde vale que

$$\boxed{P(A_1 \cap \dots \cap A_n) = P(A_1)P(A_2  \mid  A_1)P(A_3 \mid A_1 \cap A_2) \dots P(A_n  \mid  A_1 \cap \dots \cap A_{n-1})} \label{eq:probabilidade-condicional-3} $$

Dada a disjuntividade dos $A_i$, um evento $B \in \mathcal{A}$ pode ser representado como 

$$B = \bigcup_i (A_i \cap B) \label{eq:probabilidade-condicional-4} $$

consequentemente

$$\boxed{P(B) = \sum_i P(A_i \cap B) = \sum_i P(A_i)P(B \mid A_i)} \label{eq:probabilidade-condicional-5} $$

<br/>

### fórmula de bayes

Combinando os resultados anteriores segue a fórmula de Bayes

$$ \boxed{ P(A_i  \mid  B) = \frac{P(A_i \cap B)}{P(B)} = \frac{P(A_i)P(B \mid A_i)}{\sum_j P(A_j)P(B \mid A_j)} } \label{eq:formula-de-bayes-1} $$

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 1</summary>

Uma caixa contém duas moedas honestas e uma com duas caras. Lançando uma delas ao acaso e verificando que o resultado foi cara, qual é a probabilidade da moeda lançada ter sido a de duas caras?

Definindo

+ $A_1$ como moeda honesta
+ $A_2$ como moeda de duas caras
+ $B$ como resultado igual a cara

a probabilidade deseja é definida por $P(A_2  \mid  B)$. Pela fórmula de Bayes

$$P(A_2  \mid  B) = \frac{P(A_2)P(B \mid A_2)}{P(A_1)P(B \mid A_1) + P(A_2)P(B \mid A_2)} = \frac{\frac{1}{3}1}{\frac{2}{3}\frac{1}{2} + \frac{1}{3}1} = \frac{1}{2} \label{eq:formula-de-bayes-2} $$

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 2</summary>

Definindo o estado de saúde de uma pessoa como

+ $d=1$ a pessoa tem a doença $D$
+ $d=0$ a pessoa não tem a doença $D$

sabendo que um teste $T$ possui 95% de acurácia para detectar a doença em pacientes que de fato possuem a doença $D$, e que esse mesmo teste possui 95% de acurácia para detectar que pacientes saudáveis não possuem a doença $D$.

Se apenas 1% da população mundial possui a doença $D$, qual a chance de alguém obter positivo no teste $T$ e realmente ter a doença $D$?

Denotando por

+ $t=1$ o resultado do teste sendo positivo
+ $t=0$ o resultado do teste sendo negativo

seguem das informações de acurácia do teste que

+ $P(t=1  \mid  d=1) = 0.95$
+ $P(t=0  \mid  d=1) = 0.05$
+ $P(t=1  \mid  d=0) = 0.05$
+ $P(t=0  \mid  d=0) = 0.95$

e das informações da população mundial segue que

+ $P(d=1) = 0.01$
+ $P(d=0) = 0.99$

então a fórmula de Bayes mostra que

$$P(d=1  \mid  t=1) = \frac{P(t=1 \mid d=1)P(d=1)}{P(t=1 \mid d=1)P(d=1)+P(t=1 \mid d=0)P(d=0)} = 0.16 \label{eq:formula-de-bayes-3} $$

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

$P(n_B  \mid  u, N)$ é a probabilidade de se obter $n_B$ bolas pretas dado que $N$ sorteios foram realizados na urna $u$. 
A probabilidade de sortear uma bola preta, na urna $u$, em um sorteio único é $$\frac{u}{10}$$ enquanto a probabilidade da bola sorteada não ser preta é $$\left(1 - \frac{u}{10} \right).$$

Em $N$ sorteios, a probabilidade de sortear $n_B$ bolas pretas é dada pelo produto

$$\left[ \left( \frac{u}{10} \right)\left( \frac{u}{10} \right) \dots \left(1 - \frac{u}{10} \right)\left(1 - \frac{u}{10} \right) \right]= \left( \frac{u}{10} \right)^{n_B}\left(1 - \frac{u}{10} \right)^{N-n_B}. \label{eq:formula-de-bayes-5} $$

Como a ordem não importa, segue que

$$P(n_B  \mid  u, N) = \frac{N!}{n_B!(N-n_B)!}\left( \frac{u}{10} \right)^{n_B}\left(1 - \frac{u}{10} \right)^{N-n_B}. \label{eq:formula-de-bayes-6} $$

$P(u  \mid  N)$ é a probabilidade de escolher a urna $u$ - que essencialmente não depende de N, portanto $$P(u  \mid  N)=P(u)=\frac{1}{11}.$$

$P(n_B  \mid  N)$ é a probabilidade marginal de $n_B$ - eventualmente chamada de _evidência_, uma vez que depende das informações dadas. Reescrevendo a evidência usando as _regra do produto_ e _regra da soma_:

$$P(n_B  \mid  N) = \sum_{u} P(n_B, u  \mid  N) = \sum_{u} P(n_B  \mid  u, N)P(u  \mid  N). \label{eq:formula-de-bayes-7} $$

Então, finalmente

$$\boxed{ P(u  \mid  n_B, N) = \frac{1}{11}\frac{1}{P(n_B  \mid  N)} \frac{N!}{n_B!(N-n_B)!}\left( \frac{u}{10} \right)^{n_B}\left(1 - \frac{u}{10} \right)^{N-n_B}} \label{eq:formula-de-bayes-8} $$

Visualizando a distribuição dados $N$ e $n_B$

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

```python
from math import factorial as fac
import matplotlib.pyplot as plt
%matplotlib inline

def comb(a,b):
    return  fac(a) / (fac(b)*fac(a-b))

def P(u, nb, N):
    marg = (1/11) * sum( [ comb(N, nb)*((U/10)**nb)*(1-(U/10))**(N-nb) for U in range(11) ] )
    return (1/11)*(1/marg)*comb(N, nb)*((u/10)**nb)*(1-(u/10))**(N-nb)

def g(sorteios, bolas_p):
    plt.bar( [i for i in range(11)], [P(j, bolas_p, sorteios) for j in range(11)], width=0.0005)
    plt.xlim([-0.5, 10.5])
    plt.title('Probabilidade de ser a urna u')
    plt.xticks([i for i in range(11)]);
    
def l(sorteios, bolas_p):
    L = []
    for i,v in enumerate([j for j in range(11)]):
        L.append(float('{:.7f}'.format(P(v, bolas_p, sorteios))))
    return L
```

Por exemplo $N=10, n_B=6$:

```python
g(10,6)
```

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_2.png" alt="gráfico de barras da probabilidade de ser cada urna u, com pico em u=6" loading="lazy"/>

</div>
</div>
</div>
</div>

Visualizando a distribuição em toda sua extensão

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

```python
plt.figure(figsize=(12,9))
plt.imshow([l(10, i) for i in range(11)], interpolation='nearest')
plt.colorbar()
plt.title('Probabilidade')
plt.ylabel('u')
plt.xlabel('nb')
plt.yticks([i for i in range(11)]);
plt.xticks([i for i in range(11)]);
```

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_3.png" alt="mapa de calor da probabilidade de cada urna u em função do número de bolas pretas n_B" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

## teoria da informação

<p class="topico">informação</p>

Um ensemble $X$ é uma tripla $$(x, \mathcal{A}_X, \mathcal{P}_X)$$, em que:

- $x$ é o resultado de uma variável aleatória;
- $$\mathcal{A}_X = \{a_1, \dots, a_I\}$$ é o conjunto dos valores possíveis -- o $$\mathcal{A}$$ é de _alfabeto_;
- $$\mathcal{P}_X = \{p_1, \dots, p_I\}$$ são as probabilidades, com $P(x = a_i) = p_i$, $p_i \geq 0$ e soma 1.

A tripla separa três coisas que o dia a dia mistura: a variável, o valor que ela assume e a afirmação de que ela assumiu esse valor. O MacKay[^mackay] abre o capítulo 2 com esse cuidado e depois relaxa a notação, escrevendo $P(x)$ no lugar de $P(x = a_i)$.

Um ensemble conjunto $XY$ tem como resultado o par ordenado $(x, y)$, com $x \in \mathcal{A}_X$ e $y \in \mathcal{A}_Y$, e probabilidade conjunta $P(x, y)$. As duas variáveis não precisam ser independentes. A marginal e a condicional saem da conjunta como na seção de [probabilidade condicional](#probabilidade-condicional):

$$P(x) = \sum_{y \in \mathcal{A}_Y} P(x, y), \qquad P(x \mid y) = \frac{P(x, y)}{P(y)} \label{eq:ensemble-1} $$

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 4</summary>

Há dois dados: um honesto e um viciado, que dá 6 metade das vezes e cada outra face uma vez em 10. Alguém pega um deles ao acaso e joga 10 vezes. O dado escolhido é o ensemble $X$, com $$\mathcal{A}_X = \{\text{honesto}, \text{viciado}\}$$ e $P(x) = 1/2$ para cada um. O número de 6 nas 10 jogadas é o ensemble $Y$, com alfabeto $$\{0, 1, \dots, 10\}$$, e o par $(x, n)$ forma o ensemble conjunto $XY$, com

$$P(x, n) = \frac{1}{2}\binom{10}{n} p_x^{\,n} (1 - p_x)^{10 - n} \label{eq:ensemble-2} $$

em que $p_x$ é a chance de sair 6 no dado $x$: 1/6 no honesto e 1/2 no viciado. Por exemplo, $P(\text{honesto}, n = 0) = 0.0808$ e $P(\text{viciado}, n = 0) = 0.0005$: nenhum 6 em 10 jogadas é comum com o honesto e raro com o viciado. As duas variáveis não são independentes -- é essa dependência que deixa adivinhar o dado pelos 6.

</details>

### conteúdo de informação e entropia

Que função de $p = P(x)$ mede quanto um resultado informa? Quatro exigências bastam:

1. um resultado certo não informa nada: $h(1) = 0$;
2. quanto mais raro o resultado, mais ele informa: $h$ decresce com $p$;
3. dois resultados independentes informam a soma do que cada um informa: $h(pq) = h(p) + h(q)$;
4. $h$ é contínua.

A terceira decide. Com $g(t) = h(e^{-t})$, ela vira $g(s + t) = g(s) + g(t)$, e a única função contínua com essa propriedade é $g(t) = c\,t$ -- é a [equação funcional de Cauchy][w_cauchy]. Voltando para $p = e^{-t}$:

$$h(p) = -c \ln p = c \ln \frac{1}{p} \label{eq:conteudo-de-informacao-1} $$

em que $c > 0$, porque $h$ decresce. Escolher $c$ é escolher a unidade: com $c = 1/\ln 2$, sai $\log_2 (1/p)$, e uma moeda honesta vale 1 bit.

Esse caminho é uma reconstrução de livro-texto. O artigo de 1948 do [Shannon][w_shannon][^shannon] faz a axiomatização sobre a média $H(p_1, \dots, p_n)$, e não sobre $h$. Ele pede que $H$:

1. seja contínua nas probabilidades;
2. cresça com $n$ quando os $n$ resultados são equiprováveis;
3. seja a soma ponderada das duas escolhas, quando uma escolha se divide em duas escolhas sucessivas, como em

$$H\left(\tfrac{1}{2}, \tfrac{1}{3}, \tfrac{1}{6}\right) = H\left(\tfrac{1}{2}, \tfrac{1}{2}\right) + \tfrac{1}{2} H\left(\tfrac{2}{3}, \tfrac{1}{3}\right) \label{eq:conteudo-de-informacao-2} $$

A única $H$ com as três propriedades é $-K \sum_i p_i \log p_i$, com $K > 0$. O próprio Shannon escreve que esse teorema não é necessário para a teoria e serve para dar plausibilidade às definições. A terceira propriedade é a decomponibilidade da seção 2.5 do MacKay.

O conteúdo de informação de Shannon de um resultado $x$ é

$$h(x) = \log_2 \frac{1}{P(x)} \label{eq:conteudo-de-informacao-3} $$

medido em _bits_. Quanto menos provável o resultado, maior o conteúdo: um resultado certo, com $P(x) = 1$, não informa nada, e um resultado com probabilidade 1/1024 vale 10 bits.

No dado honesto, cada face vale $\log_2 6 = 2.58$ bits. No viciado, um 6, que sai metade das vezes, vale 1 bit, e um 1, que sai uma vez em 10, vale $\log_2 10 = 3.32$ bits.
{: .ilustracao}

Num target de classificação binária com 10% de positivos, um exemplo positivo vale $\log_2 \frac{1}{1/10} = 3.32$ bits e um negativo vale $\log_2 \frac{1}{9/10} = 0.15$ bit: a classe rara é a que mais informa. Com as duas classes meio a meio, cada rótulo vale 1 bit.
{: .ilustracao}

Num target de 5 classes balanceadas, cada rótulo vale $\log_2 \frac{1}{1/5} = 2.32$ bits; com proporções de 60%, 20%, 10%, 5% e 5%, os rótulos valem 0.74, 2.32, 3.32, 4.32 e 4.32 bits.
{: .ilustracao}

A entropia de um ensemble é a média do conteúdo de informação dos seus resultados:

$$H(X) = \sum_{x \in \mathcal{A}_X} P(x) \log_2 \frac{1}{P(x)} \label{eq:entropia-1} $$

com a convenção $0 \log_2 (1/0) = 0$. É a [entropia da informação][w_entropia], também chamada de incerteza de $X$, e fica entre dois limites:

$$\boxed{0 \leq H(X) \leq \log_2 \lvert \mathcal{A}_X \rvert} \label{eq:entropia-2} $$

O zero acontece só quando um resultado é certo, e o máximo só quando todos os resultados são igualmente prováveis.

O dado honesto está no máximo, $\log_2 6 = 2.58$ bits. O viciado, que concentra metade da probabilidade no 6, fica em 2.16 bits.
{: .ilustracao}

Num target de classificação binária, a entropia é a entropia binária

$$H(p) = p \log_2 \frac{1}{p} + (1 - p) \log_2 \frac{1}{1 - p} \label{eq:entropia-3} $$

em que $p = P(y = 1)$ é a proporção de positivos.

Ela vale 1 bit com as classes meio a meio, o máximo, 0.47 bit com 10% de positivos e 0.08 bit com 1%. Num target de 5 classes, o máximo é $\log_2 5 = 2.32$ bits, com as classes balanceadas; com 60%, 20%, 10%, 5% e 5%, a entropia é 1.67 bit, e com 96% numa classe e 1% em cada outra, 0.32 bit.
{: .ilustracao}

Quanto mais desbalanceado o target, menor a incerteza sobre o rótulo de um exemplo sorteado. A entropia é a média do conteúdo de informação, então a média cai: o positivo vale 3.32 bits, mas o negativo, de 0.15 bit, aparece 9 vezes em 10, e $0.1 \times 3.32 + 0.9 \times 0.15 = 0.47$.
{: .ilustracao}

### entropia conjunta e condicional

A entropia conjunta de $X$ e $Y$ é a entropia do ensemble conjunto,

$$H(X, Y) = \sum_{x, y} P(x, y) \log_2 \frac{1}{P(x, y)} \label{eq:entropia-conjunta-e-1} $$

e vale $H(X) + H(Y)$ se, e só se, $X$ e $Y$ são independentes.

A entropia condicional de $X$ dado um valor $y$ é a entropia da distribuição $P(x \mid y)$. A entropia condicional de $X$ dado $Y$ é a média disso sobre os valores de $y$,

$$H(X \mid Y) = \sum_{y} P(y) \, H(X \mid y) = \sum_{x, y} P(x, y) \log_2 \frac{1}{P(x \mid y)} \label{eq:entropia-conjunta-e-2} $$

e mede quanto de incerteza sobre $x$ sobra, em média, depois de conhecer $y$.

Da regra do produto $P(x, y) = P(x) P(y \mid x)$, tomando o logaritmo, sai a regra da cadeia para o conteúdo de informação, $h(x, y) = h(x) + h(y \mid x)$. Tirando a média, sai a regra da cadeia para a entropia:

$$\boxed{H(X, Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)} \label{eq:entropia-conjunta-e-3} $$

Em palavras, a incerteza do par é a de uma variável mais a que sobra da outra.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 5</summary>

Com 10 jogadas, o script dá $H(X, Y) = 3.463$ e $H(Y) = 3.055$ bits. Pela regra da cadeia, $H(X \mid Y) = 3.463 - 3.055 = 0.408$ bit: as 10 jogadas derrubam a incerteza sobre o dado de 1 bit para 0.41, em média.

Para cada resultado, a queda é outra. Com nenhum 6, $H(X \mid n = 0) = 0.05$ bit: o dado é quase com certeza o honesto. Com três 6, $H(X \mid n = 3) = 0.99$ bit, porque três 6 em 10 são plausíveis nos dois dados. Com cinco 6, $H(X \mid n = 5) = 0.29$ bit, e o viciado tem 95% de chance.

</details>

Vale comentar que só a média tem queda garantida; um resultado isolado pode aumentar a incerteza. O exemplo abaixo é o exercício 8.2 do MacKay, que pede para mostrar isso.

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

Com o dado honesto isso não acontece, porque a incerteza sobre a face já está no máximo. Com o viciado acontece. A face dele tem entropia de 2.16 bits, porque o 6 sai metade das vezes. Saber que não deu 6 deixa as faces 1 a 5 igualmente prováveis, e a incerteza sobe para $\log_2 5 = 2.32$ bits. Na média, porém, ela cai para 1.16 bit, porque na outra metade das vezes sai 6 e a incerteza vai a zero.
{: .ilustracao}

### divergência KL e informação mútua

O [conteúdo de informação](#conteúdo-de-informação-e-entropia) de um resultado, $\log_2 \frac{1}{P(x)}$, depende do modelo que dá a probabilidade. Se os dados vêm de $P$ e cada resultado é medido com outro modelo, $Q$, o conteúdo médio passa a ser

$$\sum_x P(x) \log_2 \frac{1}{Q(x)} \label{eq:divergencia-de-kullback-4} $$

Medido com o próprio $P$, o conteúdo médio é a entropia $H(P)$. A diferença entre os dois é **o que se paga, em média, por usar o modelo errado**:

$$\sum_x P(x) \log_2 \frac{1}{Q(x)} - \sum_x P(x) \log_2 \frac{1}{P(x)} = \sum_x P(x) \log_2 \frac{P(x)}{Q(x)} \label{eq:divergencia-de-kullback-5} $$

Esse excesso é a entropia relativa, ou [divergência de Kullback-Leibler][w_kl], entre duas distribuições $P$ e $Q$ sobre o mesmo alfabeto:

$$D_{KL}(P \Vert Q) = \sum_x P(x) \log_2 \frac{P(x)}{Q(x)} \label{eq:divergencia-de-kullback-1} $$

Em compressão, a leitura é literal: um código com palavras de $\log_2 \frac{1}{Q(x)}$ bits, montado para $Q$, gasta em média $H(P) + D_{KL}(P \Vert Q)$ bits por símbolo de $P$; arredondando as palavras para bits inteiros, gasta menos de 1 bit além disso[^cover_kl].

Num target binário com 10% de positivos, a entropia vale 0.47 bit. Um modelo que dá 50% a cada classe mede cada rótulo com 1 bit, e o excesso é $D_{KL} = 1 - 0.47 = 0.53$ bit por exemplo.
{: .ilustracao}

**Nenhum modelo mede os dados de $P$, em média, com menos bits que o próprio $P$.** Essa é a [desigualdade de Gibbs][w_gibbs], que o MacKay diz ser provavelmente a mais importante do livro:

$$\boxed{D_{KL}(P \Vert Q) \geq 0} \label{eq:divergencia-de-kullback-2} $$

com igualdade só quando $P = Q$.

A prova sai de $\ln t \leq t - 1$, que vale para todo $t > 0$, com igualdade só em $t = 1$. Somando sobre os $x$ com $P(x) > 0$:

$$
\begin{aligned}
-D_{KL}(P \Vert Q) &= \sum_x P(x) \log_2 \frac{Q(x)}{P(x)} \\
&\leq \frac{1}{\ln 2} \sum_x P(x) \left( \frac{Q(x)}{P(x)} - 1 \right) \\
&= \frac{1}{\ln 2} \left( \sum_x Q(x) - 1 \right) \leq 0
\end{aligned} \label{eq:divergencia-de-kullback-3}
$$

**A divergência não é simétrica** e, por isso, não é uma distância: $D_{KL}(Q \Vert P)$ mede dados de $Q$ com o modelo $P$, outra pergunta.

No target binário, a inversa vale 0.74 bit. Com os dois dados, $D_{KL}(\text{honesto} \Vert \text{viciado}) = 0.35$ bit e $D_{KL}(\text{viciado} \Vert \text{honesto}) = 0.42$ bit. Um dado adulterado, com dois 6 e nenhum 1, mostra o caso extremo. O honesto tira 1 uma vez em 6, e o adulterado diz que isso é impossível, então $D_{KL}(\text{honesto} \Vert \text{adulterado})$ é infinita: **um resultado que o modelo dá como impossível tem conteúdo de informação infinito**. A inversa vale 0.33 bit.
{: .ilustracao}

A [informação mútua][w_im] entre $X$ e $Y$ é **quanto a incerteza sobre $x$ cai, em média, quando se conhece $y$**:

$$I(X; Y) = H(X) - H(X \mid Y) \label{eq:informacao-mutua-1} $$

Pela regra da cadeia, $H(X) - H(X \mid Y) = H(X) + H(Y) - H(X, Y)$, expressão simétrica em $X$ e $Y$. Logo $I(X; Y) = I(Y; X)$ -- **o que $y$ conta sobre $x$ é o mesmo que $x$ conta sobre $y$**.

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

Trocando $P(x, y)$ por $P(y) P(x \mid y)$ dentro do logaritmo, a mesma soma vira uma média de divergências -- **quanto, em média, a posterior se afasta da prior**:

$$\boxed{I(X; Y) = \sum_y P(y) \, D_{KL}\big(P(x \mid y) \,\Vert\, P(x)\big)} \label{eq:informacao-mutua-4} $$

<div class="ilustracao" markdown="1">

O MacKay resume essas relações numa figura de áreas (figura 8.1). Com os dois dados e 10 jogadas:

<img class="terco" src="/img/informacao-e-divergencia_5.svg" alt="seis barras horizontais em bits: no alto, H(X, Y) com 3.46; abaixo, H(X) com 1.00, alinhada à esquerda; depois, H(Y) com 3.06, alinhada à direita; na última linha, três trechos lado a lado que somam 3.46: H(X | Y) com 0.41, I(X; Y) com 0.59, onde H(X) e H(Y) se sobrepõem, e H(Y | X) com 2.46" loading="lazy"/>

As três barras de baixo somam $H(X, Y) = 3.46$ bits: $H(X \mid Y) = 0.41$, $I(X; Y) = 0.59$ e $H(Y \mid X) = 2.46$. A informação mútua é o trecho em que $H(X)$ e $H(Y)$ se sobrepõem.

</div>

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 7</summary>

Com 10 jogadas, $I(X; Y) = 1 - 0.408 = 0.592$ bit. A divergência entre a conjunta e o produto das marginais dá o mesmo valor, e a média das divergências entre posterior e prior também; o script `assets/_plots/informacao-e-divergencia_numeros.py` confere as três contas. Quanto mais jogadas, mais o número de 6 conta sobre o dado:

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

```python
from math import comb, log2

import matplotlib.pyplot as plt

seis = {"honesto": 1 / 6, "viciado": 1 / 2}  # chance de sair 6 em cada dado


def entropia(ps):
    return sum(p * log2(1 / p) for p in ps if p > 0)


def informacao(N):
    """H(X | Y) e I(X; Y), com X = qual dado e Y = número de 6 em N jogadas"""
    P = {(x, n): comb(N, n) * p ** n * (1 - p) ** (N - n) / 2
         for x, p in seis.items() for n in range(N + 1)}
    P_n = [P["honesto", n] + P["viciado", n] for n in range(N + 1)]
    H_X_dado_Y = entropia(P.values()) - entropia(P_n)  # regra da cadeia
    return H_X_dado_Y, 1 - H_X_dado_Y  # H(X) = 1 bit


Ns = [1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 70, 100]
H, I = zip(*[informacao(N) for N in Ns])
for N, h, i in zip(Ns, H, I):
    print(f"N = {N:3d}: H(X|Y) = {h:.3f}, I(X;Y) = {i:.3f}")

plt.rcParams["font.size"] = 16
fig, ax = plt.subplots(figsize=(7, 5))
ax.axhline(1, color="gray", ls=":", label="$H(X)$")
ax.plot(Ns, I, "o-", label="$I(X; Y)$")
ax.plot(Ns, H, "s--", label=r"$H(X \mid Y)$")
ax.set(xscale="log", xlabel="$N$ (jogadas)", ylabel="bits")
ax.set_xticks([1, 10, 100], ["1", "10", "100"])
ax.legend()
fig.tight_layout()
fig.savefig("informacao-e-divergencia_4.svg")
```

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_4.svg" alt="gráfico em bits contra o número de jogadas N, de 1 a 100 em escala logarítmica: a informação mútua I(X; Y) sobe de 0.09 até encostar na linha pontilhada de H(X), em 1 bit; a entropia condicional H(X | Y) desce de 0.91 até zero; as duas curvas se cruzam entre 7 e 10 jogadas, perto de 0.5 bit" loading="lazy"/>

</div>
</div>
</div>
</div>

A informação mútua sobe de 0.09 bit com 1 jogada para 0.59 com 10 e 0.92 com 30, e encosta em $H(X) = 1$ bit com 100 jogadas. **A informação que as jogadas dão sobre o dado nunca passa da que a escolha do dado tem.**

</details>


### informação em variáveis contínuas

Tudo até aqui usou alfabetos finitos. Para uma variável contínua $X$, com densidade $f$, a tentação é trocar a soma pela integral e seguir em frente, mas vale o caminho mais lento: aproximar $X$ por uma variável discreta e ver o que acontece com a entropia quando a aproximação melhora.

Fatiando a reta em intervalos de largura $\Delta$, a variável fatiada $X^\Delta$ cai no intervalo $i$ com probabilidade $p_i \approx f(x_i) \, \Delta$, em que $x_i$ é um ponto do intervalo. A entropia dela é uma entropia discreta comum:

$$H(X^\Delta) = -\sum_i f(x_i) \Delta \ln \big( f(x_i) \Delta \big) = -\sum_i f(x_i) \Delta \ln f(x_i) - \ln \Delta \sum_i f(x_i) \Delta \label{eq:informacao-em-variaveis-5} $$

A primeira soma é uma soma de Riemann e tende a uma integral; na segunda, $\sum_i f(x_i) \Delta \to 1$. Sobra

$$H(X^\Delta) \approx -\int f(x) \ln f(x) \, dx - \ln \Delta \label{eq:informacao-em-variaveis-6} $$

e o segundo termo explode quando $\Delta \to 0$. Faz sentido: dizer exatamente qual número real saiu exige infinitos dígitos -- cada vez que $\Delta$ cai pela metade, a entropia ganha um bit (seção 11.3 do MacKay).

O termo que explode não depende de $f$, só da régua. A saída é jogá-lo fora e ficar com o resto, a [entropia diferencial][w_hdif][^cover2006]:

$$\boxed{h(X) = -\int f(x) \ln f(x) \, dx} \label{eq:informacao-em-variaveis-1} $$

Daqui em diante troco $\log_2$ por $\ln$. A base do logaritmo só escolhe a unidade -- bits com $\log_2$, nats com $\ln$, e 1 nat vale 1.443 bit, como no fim da seção de [conteúdo de informação](#conteúdo-de-informação-e-entropia) --, e o $\ln$ simplifica as contas com densidades da forma $e^{(\cdot)}$, como a gaussiana logo abaixo. É também a unidade dos livros de estatística e das bibliotecas numéricas.

O preço de jogar fora $-\ln \Delta$ é que $h$ herdou a régua. Duas consequências:

1. $h$ pode ser negativa. Para $X \sim \mathcal{N}(\mu, \sigma^2)$, o logaritmo da densidade é $$\ln f(x) = -\tfrac{1}{2} \ln (2 \pi \sigma^2) - \tfrac{(x - \mu)^2}{2 \sigma^2}$$, e a esperança do segundo termo é $1/2$, porque $\mathbb{E}[(X - \mu)^2] = \sigma^2$. Juntando, $h(X) = \tfrac{1}{2} \ln (2 \pi e \sigma^2)$, negativa para $\sigma < 1/\sqrt{2 \pi e} = 0.242$. Não é informação negativa: $e^{h}$ é o tamanho do intervalo em que a variável praticamente cabe (seção 8.2 do Cover e Thomas), e esse intervalo pode ser menor que uma unidade da régua.
2. $h$ muda com a unidade. Se $Y = g(X)$, com $g$ bijetora e diferenciável, a mudança de variável dá $f_Y(g(x)) = f_X(x) / \lvert \det J_g(x) \rvert$, e o jacobiano fica dentro do logaritmo:

   $$h(Y) = h(X) + \mathbb{E}\left[ \ln \lvert \det J_g(X) \rvert \right] \label{eq:informacao-em-variaveis-2} $$

   em que $J_g$ é a matriz jacobiana de $g$.

   Uma altura medida em metros, $X$, vira $Y = 100X$ em centímetros. A derivada de $g(x) = 100x$ vale 100 em todo ponto, e a fórmula dá $h(Y) = h(X) + \ln 100 = h(X) + 4.61$ nats. A altura é a mesma, com a mesma incerteza, e a entropia diferencial subiu 4.61 nats só pela troca de unidade.
   {: .ilustracao}

Com a divergência KL a história é outra. O mesmo truque dos intervalos, aplicado a duas densidades $p$ e $q$, dá

$$D_{KL}(P^\Delta \Vert Q^\Delta) = \sum_i p(x_i) \Delta \ln \frac{p(x_i) \Delta}{q(x_i) \Delta} \to \int p(x) \ln \frac{p(x)}{q(x)} \, dx \label{eq:informacao-em-variaveis-7} $$

O $\Delta$ aparece em cima e embaixo e cancela: nada explode, e nada precisa ser jogado fora. Pelo mesmo motivo a KL não depende da régua. Com a mesma bijeção $g$ aplicada às duas distribuições, $\tilde{p}(g(x)) = p(x) / \lvert \det J_g(x) \rvert$ e $\tilde{q}(g(x)) = q(x) / \lvert \det J_g(x) \rvert$; o jacobiano também cancela na razão, e

$$\boxed{D_{KL}(\tilde{p} \Vert \tilde{q}) = D_{KL}(p \Vert q)} \label{eq:informacao-em-variaveis-3} $$

A informação mútua, que é uma KL, herda as duas propriedades; não por acaso o MacKay diz que é ela a quantidade que importa (seção 11.3).

Por fim, uma ferramenta para a seção seguinte. Para a gaussiana em $d$ dimensões, $X \sim \mathcal{N}(\mu, \Sigma)$, a mesma conta do item 1 dá

$$\boxed{h(X) = \tfrac{1}{2} \ln \left( (2 \pi e)^d \det \Sigma \right)} \label{eq:informacao-em-variaveis-4} $$

em que $\Sigma$ é a matriz de covariância, definida positiva. A média não entra, e $\det \Sigma$ mede o volume da nuvem de pontos.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 8</summary>

O script `assets/_plots/informacao-e-divergencia_continua.py` refaz o caminho da seção:

1. fatiando $\mathcal{N}(0, 1)$ com $\Delta = 1$, $1/4$, $1/16$ e $1/256$, a entropia discreta sobe de $1.46$ para $6.96$ nats, sem limite, enquanto $H(X^\Delta) + \ln \Delta$ vai de $1.4590$ para $1.4189$, o valor de $h$;
2. a entropia diferencial de $\mathcal{N}(0, \sigma^2)$ vale $1.42$ nats com $\sigma = 1$, zero com $\sigma = 0.242$ e $-1.58$ com $\sigma = 0.05$, igual pela fórmula e pela integral numérica;
3. duas gaussianas em $\mathbb{R}^2$ transformadas pela mesma $y = Ax + b$, com $\lvert \det A \rvert = 0.1$, mantêm a KL em $0.658291$, enquanto a entropia de cada uma cai exatamente $\ln 0.1 = -2.302585$ nats.

</details>

## divergências entre gaussianas

<p class="topico">informação</p>

Quando um conjunto de dados é resumido por média e covariância, ele vira uma gaussiana $\mathcal{N}(\mu, \Sigma)$, e comparar dois conjuntos vira comparar duas gaussianas. A KL entre elas tem forma fechada, e cada termo tem uma leitura. Os ingredientes de álgebra linear (traço, determinante, distância de Mahalanobis) estão na seção de [estatística multivariada](#estatística-multivariada).

### a KL entre gaussianas

Sejam $P = \mathcal{N}(\mu_P, \Sigma_P)$ e $Q = \mathcal{N}(\mu_Q, \Sigma_Q)$ em $\mathbb{R}^d$, com $\delta = \mu_Q - \mu_P$ e $A = \Sigma_Q^{-1}$. O logaritmo da razão das densidades é

$$\ln p(x) - \ln q(x) = \tfrac{1}{2} (x - \mu_Q)^\top A (x - \mu_Q) - \tfrac{1}{2} (x - \mu_P)^\top \Sigma_P^{-1} (x - \mu_P) + \tfrac{1}{2} \ln \frac{\det \Sigma_Q}{\det \Sigma_P} \label{eq:a-kl-entre-gaussianas-tem-1} $$

e a KL é a esperança disso sob $P$. Termo a termo, usando que $z^\top B z = \operatorname{Tr}(B z z^\top)$ e que $\mathbb{E}_P[(x - \mu_P)(x - \mu_P)^\top] = \Sigma_P$:

1. o segundo termo tem esperança $\operatorname{Tr}(\Sigma_P^{-1} \Sigma_P) = d$;
2. no primeiro, $x - \mu_Q = (x - \mu_P) - \delta$, o termo cruzado tem média zero, e sobra $\operatorname{Tr}(A \Sigma_P) + \delta^\top A \delta$;
3. o log-determinante é constante.

Juntando:

$$\boxed{D_{KL}(P \Vert Q) = \tfrac{1}{2} \left[ \delta^\top \Sigma_Q^{-1} \delta + \operatorname{Tr}(\Sigma_Q^{-1} \Sigma_P) + \ln \frac{\det \Sigma_Q}{\det \Sigma_P} - d \right]} \label{eq:a-kl-entre-gaussianas-tem-2} $$

O primeiro termo é o quadrado da distância de Mahalanobis entre as médias, medida na métrica de $Q$. Os outros três só dependem das covariâncias: com $\lambda_1, \dots, \lambda_d$ os autovalores de $\Sigma_Q^{-1} \Sigma_P$, eles somam $\tfrac{1}{2} \sum_i (\lambda_i - \ln \lambda_i - 1)$, e cada parcela é $\geq 0$, com zero só em $\lambda_i = 1$. A KL é assimétrica porque a métrica é a de $Q$.

Os termos de média e de traço são somas sobre as variáveis:

$$\delta^\top A \delta = \sum_i \delta_i (A \delta)_i, \qquad \operatorname{Tr}(A \Sigma_P) = \sum_i (A \Sigma_P)_{ii} \label{eq:so-dois-termos-se-dividem-por-1} $$

Essa divisão é natural, mas não única: outras divisões somam o mesmo total. O log-determinante nem isso tem. Ele é o logaritmo do produto dos autovalores, os autovalores misturam as variáveis, e qualquer divisão dele por variável é uma convenção. Repartir igualmente soma a mesma constante a todas as variáveis e não diz nada sobre qual mudou. As parcelas de cada variável podem ser negativas, embora a soma seja $\geq 0$.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 9</summary>

Em 3 variáveis, $P$ tem média zero e covariância com correlações $0.6$, $0.3$ e $0.5$. $Q$ desloca a média da variável 1 em $0.5$, perde a correlação entre as variáveis 2 e 3 e tem desvio-padrão $1.5$ vezes maior na variável 3. Com $c_i$ igual à soma das três parcelas da variável $i$ menos $1/2$ (a parte do $-d$):

<br/>

| Variável | Média | Traço | Log-det (repartido) | $c_i$ |
|:--|:--|:--|:--|:--|
| 1 | 0.2273 | 0.5273 | 0.1578 | 0.4124 |
| 2 | 0 | 0.5545 | 0.1578 | 0.2124 |
| 3 | 0 | 0.2586 | 0.1578 | $-0.0836$ |

<br/>

A soma dá $0.541208$, igual à forma fechada; Monte Carlo com 400 mil pontos dá $0.5395 \pm 0.0015$. A variável 3, a única com variância mudada, tem parcela negativa, e a variável 2, que não mudou nada sozinha, tem parcela positiva, porque perdeu a correlação com a 3. O termo de média da variável 1 vale $0.4545 / 2 = 0.2273$, e não $\tfrac{1}{2} \cdot 0.25 = 0.125$, a conta que ignora as correlações ($0.25 = \delta_1^2 / \Sigma_{Q,11}$): a métrica de $Q$ leva as correlações em conta. Script: `assets/_plots/informacao-e-divergencia_decomposicao_kl.py`.

</details>

Se $\Sigma_Q$ é singular -- uma variável constante na referência -- $Q$ vive num subespaço de medida zero, e se $P$ põe massa fora dele a KL é infinita, como no caso discreto da seção de [divergência de kullback-leibler](#divergência-kl-e-informação-mútua). Na base dos autovetores $v_j$ de $\Sigma_Q$, com autovalores $\lambda_j$:

$$D_{KL}(P \Vert Q) = \tfrac{1}{2} \sum_j \left[ \frac{(v_j^\top \delta)^2 + v_j^\top \Sigma_P v_j}{\lambda_j} + \ln \lambda_j \right] - \tfrac{1}{2} \ln \det \Sigma_P - \tfrac{d}{2} \label{eq:a-kl-explode-quando-a-1} $$

Um piso, $\lambda_j \to \max(\lambda_j, \lambda_{\min})$, torna a conta finita, mas a direção cortada ainda contribui com $\frac{(v_j^\top \delta)^2 + v_j^\top \Sigma_P v_j}{2 \lambda_{\min}}$: o deslocamento de média e a variância atual entram juntos, e o valor cresce como $1/\lambda_{\min}$.

No script do Exemplo 9, com a variável 3 zerada na referência e $\lambda_{\min} = 0.0067$, a KL vai a $90.89$; o termo de média da variável 3 dá $18.75$ e o de traço, $75.00$.
{: .ilustracao}

### jeffreys e jensen-shannon

Somar a KL nas duas direções dá uma medida simétrica, a divergência de Jeffreys[^jeffreys1946]:

$$J(P, Q) = D_{KL}(P \Vert Q) + D_{KL}(Q \Vert P) = \int (p - q) \ln \frac{p}{q} \label{eq:jeffreys-e-a-soma-das-duas-1} $$

Para gaussianas, os log-determinantes das duas direções têm sinais opostos e se cancelam:

$$\boxed{J(P, Q) = \tfrac{1}{2} \delta^\top (\Sigma_P^{-1} + \Sigma_Q^{-1}) \delta + \tfrac{1}{2} \operatorname{Tr}\left( \Sigma_Q^{-1} \Sigma_P + \Sigma_P^{-1} \Sigma_Q - 2 I \right)} \label{eq:jeffreys-e-a-soma-das-duas-2} $$

Na definição de 1946, $J$ é a soma, sem fator $1/2$; há textos que chamam de Jeffreys a média $J/2$, e aí os coeficientes viram $1/4$. Ao ler uma fórmula, vale conferir qual das duas está em uso.

No Exemplo 9, $J = 1.429656$ pela soma das duas KL e pela forma sem log-determinante.
{: .ilustracao}

O PSI, que o crédito usa para ver se a população mudou[^lpc_yurdakul], é a Jeffreys calculada sobre bins:

$$\boxed{\mathrm{PSI} = \sum_i (p_i - q_i) \ln \frac{p_i}{q_i} = D_{KL}(p \Vert q) + D_{KL}(q \Vert p)} \label{eq:jeffreys-e-a-soma-das-duas-3} $$

em que $p_i$ e $q_i$ são as frações de cada conjunto no bin $i$. Cada parcela é $\geq 0$, porque $p_i - q_i$ e $\ln(p_i / q_i)$ têm o mesmo sinal, e um bin vazio de um lado só dá PSI infinito.

A [divergência de Jensen-Shannon][w_jsd] compara cada distribuição com a mistura $M = \tfrac{1}{2}(P + Q)$:

$$\mathrm{JSD}(P, Q) = \tfrac{1}{2} D_{KL}(P \Vert M) + \tfrac{1}{2} D_{KL}(Q \Vert M) \label{eq:jensen-shannon-e-limitada-por-1} $$

O teto sai da informação mútua. Seja $Z$ uma moeda honesta que escolhe de qual distribuição $X$ é sorteado. A marginal de $X$ é $M$, e pela média das divergências entre posterior e prior da seção de [informação mútua](#divergência-kl-e-informação-mútua),

$$I(X; Z) = \tfrac{1}{2} D_{KL}(P \Vert M) + \tfrac{1}{2} D_{KL}(Q \Vert M) = \mathrm{JSD}(P, Q) \label{eq:jensen-shannon-e-limitada-por-2} $$

Como a informação mútua não passa da entropia de nenhuma das duas variáveis, e $H(Z) = \ln 2$:

$$\boxed{0 \leq \mathrm{JSD}(P, Q) \leq \ln 2} \label{eq:jensen-shannon-e-limitada-por-3} $$

O nome e as cotas são de Lin[^lin1991], embora a mesma quantidade apareça antes com outros nomes, e $\sqrt{\mathrm{JSD}}$ é uma métrica[^endres2003].

Entre gaussianas, a JSD não tem forma fechada: $M$ é uma mistura, e a entropia de uma mistura de gaussianas não tem fórmula. Um limitante superior sai da [desigualdade de Jensen][w_jensen] aplicada à função convexa $\operatorname{softplus}(u) = \ln(1 + e^u)$. Passo a passo:

1. a definição de $M$ dá

   $$D_{KL}(P \Vert M) = \mathbb{E}_P\left[ \ln \frac{2p}{p + q} \right] = \ln 2 - \mathbb{E}_P\left[ \operatorname{softplus}(\ln q - \ln p) \right] \label{eq:jensen-shannon-e-limitada-por-4} $$

2. a softplus é convexa, então $$\mathbb{E}_P[\operatorname{softplus}(U)] \geq \operatorname{softplus}(\mathbb{E}_P U)$$, e $$\mathbb{E}_P[\ln q - \ln p] = -D_{KL}(P \Vert Q)$$;
3. logo $$D_{KL}(P \Vert M) \leq \ln 2 - \ln\left(1 + e^{-D_{KL}(P \Vert Q)}\right)$$, e o mesmo vale trocando $P$ e $Q$.

Tirando a média dos dois lados:

$$\mathrm{JSD}(P, Q) \leq \ln 2 - \tfrac{1}{2} \ln\left(1 + e^{-D_{KL}(P \Vert Q)}\right) - \tfrac{1}{2} \ln\left(1 + e^{-D_{KL}(Q \Vert P)}\right) \label{eq:jensen-shannon-e-limitada-por-5} $$

O limitante vale para quaisquer $P$ e $Q$, e é útil entre gaussianas porque as duas KL têm forma fechada. Ele coincide com a aproximação variacional de Hershey e Olsen quando o primeiro argumento é uma gaussiana só[^durrieu2012]. Com drift pequeno, o limitante vale cerca de $J/4$, e a JSD verdadeira, cerca de $J/8$: o limitante superestima por um fator 2. Com drift grande, os dois encostam em $\ln 2$.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 10</summary>

Seja $P = \mathcal{N}(0, 1)$ e $Q = \mathcal{N}(\mu, 1)$, com $\mu$ de 0 a 6. As duas KL valem $\mu^2 / 2$, a Jeffreys vale $\mu^2$, a JSD sai por integração numérica, e o limitante, da fórmula $\eqref{eq:jensen-shannon-e-limitada-por-5}$:

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

```python
# P = N(0,1), Q = N(mu,1): KL, Jeffreys, JSD (integração numérica) e o limitante softplus
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.stats import norm

def jsd(mu):
    # JSD = 1/2 KL(P||M) + 1/2 KL(Q||M), M = (P+Q)/2, em nats
    p = lambda x: norm.pdf(x)
    q = lambda x: norm.pdf(x, mu)
    m = lambda x: 0.5 * (p(x) + q(x))
    f = lambda x: 0.5 * (p(x) * np.log(p(x) / m(x)) + q(x) * np.log(q(x) / m(x)))
    return quad(f, -12, mu + 12, limit=200)[0]

def limitante(kl_pq, kl_qp):
    # ln 2 - 1/2 softplus(-KL(P||Q)) - 1/2 softplus(-KL(Q||P))
    return np.log(2) - 0.5 * np.log1p(np.exp(-kl_pq)) - 0.5 * np.log1p(np.exp(-kl_qp))

mus = np.linspace(0, 6, 121)
kl = mus**2 / 2                      # KL(P||Q) = KL(Q||P) = mu^2/2
J = 2 * kl                           # Jeffreys (1946): soma das duas KL
js = np.array([jsd(m) for m in mus])
lim = limitante(kl, kl)
assert np.all(js <= lim + 1e-9) and np.all(lim <= J / 4 + 1e-12)  # JSD <= limitante <= J/4 (Lin 1991)

print("mu     KL      J       JSD     limit.  J/4     J/8     JSD/J")
for m in [0.1, 0.5, 1.0, 2.0, 3.0, 6.0]:
    i = np.argmin(abs(mus - m)); k = kl[i]
    print(f"{m:4.1f} {k:7.4f} {J[i]:7.4f} {js[i]:7.4f} {lim[i]:7.4f} {J[i]/4:7.4f} {J[i]/8:7.4f} {js[i]/J[i]:7.4f}")
print(f"ln 2 = {np.log(2):.4f}")

plt.rcParams["font.size"] = 16
fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(mus, kl, label=r"KL$(P\|Q)$")
ax.plot(mus, J, label="Jeffreys (KL+KL)")
ax.plot(mus, lim, "--", label="limitante softplus")
ax.plot(mus, js, label="JSD (numérica)")
ax.axhline(np.log(2), color="gray", lw=1, ls=":", label=r"$\ln 2$")
ax.set_ylim(0, 2); ax.set_xlabel(r"$\mu$"); ax.set_ylabel("nats")
ax.legend(fontsize=12); fig.tight_layout()
fig.savefig("informacao-e-divergencia_6.svg")
```

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_6.svg" alt="gráfico em nats contra o deslocamento mu, de 0 a 6: a KL e a Jeffreys sobem como parábolas e saem do gráfico antes de mu igual a 2; o limitante softplus, tracejado, e a JSD numérica sobem e encostam na linha pontilhada de ln 2, com o limitante sempre acima da JSD" loading="lazy"/>

</div>
</div>
</div>
</div>

Com $\mu = 1$, a JSD vale $0.1114$ e o limitante, $0.2191$. Com $\mu = 0.1$, a JSD vale $0.0012$ e o limitante, $0.0025$, o dobro. Com $\mu = 6$, a JSD vale $0.6893$ e o limitante, $0.6931$, enquanto a KL já está em $18$ e a Jeffreys em $36$.

</details>

## informação mútua estimada

<p class="topico">informação</p>

Para variáveis contínuas, a informação mútua é a KL entre a densidade conjunta e o produto das marginais:

$$I(X; Y) = \iint f(x, y) \ln \frac{f(x, y)}{f(x) f(y)} \, dx \, dy = h(X) + h(Y) - h(X, Y) \label{eq:informacao-mutua-estimada-1} $$

Como a KL, ela é invariante a qualquer reparametrização inversível e suave de cada marginal: os jacobianos se cancelam[^cover2006].

Para a gaussiana bivariada com correlação $\rho$, a entropia da gaussiana multivariada dá $h(X) = \tfrac{1}{2} \ln (2 \pi e \sigma_X^2)$, o mesmo para $Y$, e $h(X, Y) = \tfrac{1}{2} \ln\left( (2 \pi e)^2 \sigma_X^2 \sigma_Y^2 (1 - \rho^2) \right)$, porque $\det \Sigma = \sigma_X^2 \sigma_Y^2 (1 - \rho^2)$. A diferença é

$$\boxed{I(X; Y) = -\tfrac{1}{2} \ln (1 - \rho^2)} \label{eq:informacao-mutua-estimada-2} $$

que não depende das variâncias. Invertendo, Linfoot propôs o coeficiente de correlação informacional[^linfoot1957][^shevlyakov2017]

$$r = \sqrt{1 - e^{-2 I(X; Y)}} \label{eq:informacao-mutua-estimada-3} $$

que leva $I \in [0, \infty)$ a $r \in [0, 1)$. Três propriedades:

1. na gaussiana, $r = \lvert \rho \rvert$ exatamente;
2. $r$ não tem sinal: dependências positiva e negativa de mesma intensidade dão o mesmo $r$;
3. perto de zero, $r \approx \sqrt{2 I}$, o que amplifica qualquer erro de $I$.

### vizinhos mais próximos estimam a informação mútua

Com dados, a densidade não é conhecida. O estimador de Kraskov, Stögbauer e Grassberger[^kraskov2004] (KSG) supõe a densidade constante dentro de uma bola em volta de cada ponto, com raio dado pelo $k$-ésimo vizinho. Com $N$ pontos $z_i = (x_i, y_i)$:

1. em cada $z_i$, achar a distância $\epsilon_i$ ao $k$-ésimo vizinho no espaço conjunto, com a norma do máximo, $\lVert z - z' \rVert = \max(\lvert x - x' \rvert, \lvert y - y' \rvert)$;
2. contar $n_x(i)$, os pontos com $\lvert x_j - x_i \rvert < \epsilon_i$, e $n_y(i)$, o mesmo em $y$;
3. calcular

$$\hat{I}(X; Y) = \psi(k) + \psi(N) - \left\langle \psi(n_x + 1) + \psi(n_y + 1) \right\rangle \label{eq:vizinhos-mais-proximos-1} $$

em que $\psi$ é a [função digama][w_digama] e $\langle \cdot \rangle$ é a média sobre os pontos. Usar o mesmo $\epsilon_i$ no espaço conjunto e nas marginais faz os erros das três entropias se cancelarem em boa parte. A resolução se adapta: é fina onde há muitos pontos e grossa onde há poucos. Os autores recomendam $k$ entre 2 e 4, exceto para testar independência, caso em que um $k$ maior reduz a variância.

Para uma variável discreta $X$ e uma contínua $Y$, Ross[^ross2014] troca as contagens: o raio sai do $k$-ésimo vizinho entre os pontos com o mesmo rótulo de $x_i$, e $m_i$ conta os pontos de todo o conjunto dentro desse raio, com $\hat{I} = \psi(N) - \langle \psi(N_x) \rangle + \psi(k) - \langle \psi(m) \rangle$, em que $N_x$ é o número de pontos com o rótulo de $x_i$. O scikit-learn implementa os dois estimadores em `mutual_info_regression` e `mutual_info_classif`, com $k = 3$, e troca estimativas negativas por zero.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 11</summary>

Gaussianas bivariadas com $\rho$ de 0 a 0.95 e $n = 1000$, estimadas com o KSG e convertidas no $r$ de Linfoot:

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

```python
# KSG (algoritmo 1, k=3) contra a informação mútua exata da gaussiana bivariada
import numpy as np, matplotlib.pyplot as plt
from scipy.spatial import cKDTree
from scipy.special import digamma
from sklearn.feature_selection import mutual_info_regression

def ksg(x, y, k=3):
    x, y = x / x.std(), y / y.std()  # mesma escala que a referência; a norma do máximo depende dela
    n = len(x); xy = np.c_[x, y]
    # distância (norma do máximo) ao k-ésimo vizinho; o 1o resultado é o próprio ponto
    eps = cKDTree(xy).query(xy, k + 1, p=np.inf)[0][:, -1]
    r = np.nextafter(eps, 0)  # contagem estrita: distância < eps
    nx = cKDTree(x[:, None]).query_ball_point(x[:, None], r, p=np.inf, return_length=True) - 1
    ny = cKDTree(y[:, None]).query_ball_point(y[:, None], r, p=np.inf, return_length=True) - 1
    return digamma(k) + digamma(n) - np.mean(digamma(nx + 1) + digamma(ny + 1))

rng = np.random.default_rng(0)
n, rhos = 1000, np.round(np.arange(0, 0.951, 0.05), 2)
I_ex, I_est = -0.5 * np.log(1 - rhos**2) + 0.0, []
for rho in rhos:
    x = rng.standard_normal(n); y = rho * x + np.sqrt(1 - rho**2) * rng.standard_normal(n)
    I_est.append(ksg(x, y))
    if rho == 0.5:  # conferência com a implementação de referência
        sk = mutual_info_regression(x[:, None], y, n_neighbors=3, random_state=0)[0]
        print(f"rho=0.5: KSG próprio {I_est[-1]:.4f}, scikit-learn {sk:.4f}")
I_est = np.array(I_est)
r_lin = np.sqrt(1 - np.exp(-2 * np.clip(I_est, 0, None)))  # Linfoot da estimativa
for a, b, c, d in zip(rhos, I_ex, I_est, r_lin):
    print(f"rho={a:.2f}  I_exata={b:.4f}  I_KSG={c:.4f}  r_Linfoot={d:.4f}")

plt.rcParams["font.size"] = 16
fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(rhos, I_ex, "k-", label="$I$ exata $= -\\frac{1}{2}\\ln(1-\\rho^2)$")
ax.plot(rhos, I_est, "o", label="KSG, $k=3$, $n=1000$ (nats)")
ax.plot(rhos, r_lin, "s", label="$r$ de Linfoot da estimativa")
ax.plot(rhos, rhos, "k:", label="$r=\\rho$")
ax.set_xlabel("$\\rho$ verdadeiro"); ax.legend(fontsize=11); fig.tight_layout()
fig.savefig("informacao-e-divergencia_7.svg")
```

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_7.svg" alt="gráfico contra rho verdadeiro, de 0 a 0.95: a informação mútua exata, em linha preta, sobe devagar e acelera até 1.16; os círculos azuis do estimador KSG seguem a curva com pequenos desvios; os quadrados laranja do r de Linfoot seguem a diagonal r igual a rho, mas ficam acima dela, perto de 0.2 a 0.3, quando rho está abaixo de 0.3" loading="lazy"/>

</div>
</div>
</div>
</div>

Com $\rho = 0.5$, o KSG dá $0.1470$ nats, igual ao do scikit-learn, contra $0.1438$ exatos. Com $\rho = 0.05$, a informação mútua exata é $0.0013$, a estimativa dá $0.0376$, e o $r$ de Linfoot sai $0.27$: o erro pequeno de $I$ vira um erro grande de $r$, como no item 3.

</details>

Esse viés não é acaso de uma amostra. Em 300 réplicas com $\rho = 0$, a estimativa cortada em zero tem viés de $+0.0083$ nats com $n = 1000$, e o $r$ médio fica em $0.0793$ (script `assets/_plots/informacao-e-divergencia_ksg_vies.py`). Variáveis independentes aparecem com "correlação" perto de $0.08$.
{: .ilustracao}

### a matriz de coeficientes pode não ser uma covariância

Uma matriz de covariância é sempre semidefinida positiva, porque $v^\top \Sigma v$ é a variância de $v^\top X$. Uma matriz montada par a par com coeficientes de Linfoot não tem essa garantia.

Para quatro gaussianas com correlações $R_{ij} = 0.9 \cos(\theta_i - \theta_j) + 0.1 \, [i = j]$ e $\theta = 0^\circ, 45^\circ, 90^\circ, 135^\circ$, a matriz $R$ tem autovalores $0.1$, $0.1$, $1.9$ e $1.9$, e a matriz de Linfoot, que é $\lvert R \rvert$, tem autovalor $1 - 0.9 \sqrt{2} = -0.2728$; estimada pelo KSG com $n = 2000$, $-0.2683$.
{: .ilustracao}

Multiplicar pelos desvios-padrão dos dois lados não conserta, porque a [lei de inércia de Sylvester][w_sylvester] preserva o número de autovalores negativos[^higham2002]. A matriz precisa de regularização, como as da seção de [estatística multivariada](#estatística-multivariada).

A informação mútua vê dependências que a covariância não vê, mas não todas.

Com $X \sim \mathcal{N}(0, 1)$ e $Y = X^2 + Z$, a correlação de Pearson dá $-0.0082$ e o KSG dá $0.8106$ nats. Trocar $Y$ por $-Y$, ou por $2 - Y$ para manter a média, não muda a informação mútua, porque a troca é inversível (estimativa: $0.8099$).
{: .ilustracao}

Uma medida feita só de informação mútua par a par não distingue os dois casos, nem vê dependência que só aparece em três ou mais variáveis juntas.

## entropia relativa quântica

<p class="topico">informação</p>

A mecânica quântica tem uma versão de matrizes para tudo isso, e ela se aplica a covariâncias. As peças vêm em ordem.

Uma [matriz densidade][w_matdens] $\rho$ é hermitiana (simétrica, no caso real), semidefinida positiva e de traço 1. Pelo teorema espectral, $\rho = \sum_i p_i \, x_i x_i^\top$, com autovetores $x_i$ ortonormais, $p_i \geq 0$ e $\sum_i p_i = 1$: os autovalores formam uma distribuição de probabilidade[^carlen2010]. Funções de matriz agem nos autovalores, como na seção de [estatística multivariada](#distância-de-mahalanobis-e-funções-de-matriz), e a [entropia de von Neumann][w_vonneumann] é a de Shannon dos autovalores:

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

Uma covariância $\Sigma$ é simétrica e semidefinida, então $\rho = \Sigma / \operatorname{Tr} \Sigma$ é uma matriz densidade. A fatoração $\Sigma = (\operatorname{Tr} \Sigma) \, \rho$ separa um número, a variância total, de uma forma: os eixos principais e a fração da variância total em cada eixo. A entropia relativa entre $\rho_P$ e $\rho_Q$ só vê a forma, e por isso ignora:

1. a média, que não entra na covariância;
2. qualquer fator comum, porque $\rho(c \Sigma) = \rho(\Sigma)$;
3. a variância total;
4. tudo além do segundo momento.

Ela não é invariante, porém, a mudar a unidade de uma variável só: $\Sigma \to D \Sigma D$, com $D$ diagonal, muda as frações.

Como a soma da diagonal é o traço, a matriz $M = \rho (\ln \rho - \ln \sigma)$ dá uma decomposição exata, $S(\rho \Vert \sigma) = \sum_j M_{jj}$. Os termos $M_{jj}$, porém, dependem da base: rodar as variáveis troca a diagonal e mantém o traço. Eles podem ser negativos, e o logaritmo de matriz mistura as variáveis, de modo que cada $M_{jj}$ carrega as correlações da variável $j$ com as outras.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 12</summary>

Três variáveis, 5 mil pontos de uma normal com covariância $\Sigma$, e $\rho$ calculada da covariância amostral (script `assets/_plots/informacao-e-divergencia_quantica.py`):

<br/>

| Mudança no segundo conjunto | $S(\rho \Vert \sigma)$ |
|:--|:--|
| média deslocada em $(5, -3, 10)$ | 0 |
| dados multiplicados por 2 ($\Sigma \times 4$) | 0 |
| correlação entre as variáveis 1 e 2 de $0.21$ para $-0.64$, mesmas variâncias | $0.2513$ |

<br/>

O valor populacional do último caso é $0.2867$; com 5 mil pontos, o erro típico é $\pm 0.011$, e esta amostra caiu baixo. A direção inversa dá $0.2127$. Na base original, as parcelas da diagonal são $(0.1145, 0.1452, -0.0084)$; numa base rodada, $(0.4173, -0.1276, -0.0384)$, com a mesma soma $0.251294$.

</details>

## estatística multivariada

<p class="topico">estatística</p>

### covariância e correlação

Com $n$ observações $x_1, \dots, x_n \in \mathbb{R}^p$ de média $\bar{x}$, a covariância amostral é

$$S = \frac{1}{n - \text{ddof}} \sum_{k=1}^{n} (x_k - \bar{x})(x_k - \bar{x})^\top \label{eq:covariancia-e-correlacao-1} $$

em que ddof (_delta degrees of freedom_, o nome do parâmetro no NumPy) é o que se tira de $n$ no denominador, 0 ou 1. Tirar 1 compensa a média: $\bar{x}$ sai dos mesmos dados, os desvios $x_k - \bar{x}$ somam zero, e só $n - 1$ deles variam livremente. Com ddof = 0 sai o estimador de máxima verossimilhança sob um modelo normal, com viés $(n - 1)/n$; com ddof = 1 (correção de Bessel), o estimador é não viesado para amostras iid. O padrão muda entre bibliotecas: `np.var` divide por $n$, e `np.cov` e o pandas (`.var()`, `.cov()`) dividem por $n - 1$.

A [correlação de Pearson][w_pearson] é $r_{ij} = S_{ij} / \sqrt{S_{ii} S_{jj}}$, e o ddof se cancela. Com $D = \operatorname{diag}(\sqrt{S_{11}}, \dots, \sqrt{S_{pp}})$ e $R$ a matriz de correlações, $S = D R D$.

A covariância é semidefinida positiva porque, para qualquer vetor $v$,

$$\boxed{v^\top S v = \frac{1}{n - \text{ddof}} \sum_{k} \left( v^\top (x_k - \bar{x}) \right)^2 \geq 0} \label{eq:covariancia-e-correlacao-2} $$

isto é, $v^\top S v$ é a variância amostral da combinação $v^\top x$.

A [correlação de Spearman][w_spearman] é a de Pearson calculada sobre os postos, e capta qualquer relação monótona. Para a normal bivariada, ela vale $\rho_S = \frac{6}{\pi} \arcsin(\rho / 2)$, que difere de $\rho$ em até $0.018$, perto de $\rho = 0.594$[^lu2024]. Montar $D R_S D$, com os desvios-padrão dos dados originais, dá uma matriz semidefinida (se $R_S$ for), mas ela não estima $\Sigma$: a parte de correlação é robusta, a escala não. Para estimar $\Sigma$ sob normalidade, inverte-se a fórmula, $\rho = 2 \sin(\pi \rho_S / 6)$, antes de reescalar.

### dados faltantes e regularização

Com dados faltantes, a deleção por pares calcula cada $S_{ij}$ só com as linhas em que $i$ e $j$ foram observados. Cada entrada sai de um conjunto de linhas diferente, não há uma única matriz de dados centrada por trás de $S$, e a conta acima deixa de valer: $S$ pode ter autovalor negativo[^higham2002].

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 13</summary>

Três variáveis em três blocos de 200 linhas: o primeiro observa só $(x, y)$, com correlação $0.9$; o segundo, só $(x, z)$, com $-0.9$; o terceiro, só $(y, z)$, com $0.9$. Nenhuma matriz de correlação aceita esses três valores juntos, e a covariância por pares sai com autovalores $-0.7076$, $1.5393$ e $1.891$. A decomposição de Cholesky falha. Um piso de autovalores em $0.0091$ (1% da variância média) a torna definida positiva, mas muda as variâncias da diagonal de $(0.964, 0.833, 0.926)$ para $(1.215, 1.063, 1.162)$. Script: `assets/_plots/informacao-e-divergencia_multivariada.py`.

</details>

Com $S = Q \Lambda Q^\top$ e $\Lambda = \operatorname{diag}(\lambda_i)$, três regularizações comuns mexem só nos autovalores e mantêm os autovetores:

1. **ridge**, $S + \lambda I$, soma $\lambda$ a todos os autovalores;
2. **encolhimento de Ledoit e Wolf**[^ledoit2004], uma média ponderada entre $S$ e $m I$, com $m = \operatorname{Tr}(S)/p$: cada autovalor vira $\alpha m + (1 - \alpha) \lambda_i$, com a intensidade $\alpha \in [0, 1]$ escolhida pelos dados;
3. **piso de autovalores**, $Q \operatorname{diag}(\max(\lambda_i, \varepsilon)) Q^\top$, que só muda os autovalores abaixo de $\varepsilon$; com $\varepsilon = 0$, é a matriz semidefinida mais próxima na norma de Frobenius[^higham2002].

No Exemplo 13, o ridge que leva o menor autovalor ao mesmo piso soma $0.7167$ a todos: os autovalores $1.5393$ e $1.891$ viram $2.256$ e $2.6077$. O piso deixa esses dois como estavam. Nos três casos as entradas da matriz mudam, inclusive as variâncias da diagonal.
{: .ilustracao}

### distância de mahalanobis e funções de matriz

A [distância de Mahalanobis][w_mahal] mede o afastamento de $x$ em relação a uma nuvem de média $\mu$ e covariância $\Sigma$:

$$\Delta^2(x) = (x - \mu)^\top \Sigma^{-1} (x - \mu) = \sum_{i=1}^{p} \frac{y_i^2}{\lambda_i}, \qquad y_i = u_i^\top (x - \mu) \label{eq:distancia-de-mahalanobis-1} $$

em que $u_i$ e $\lambda_i$ são os autovetores e autovalores de $\Sigma$. Cada direção é medida em unidades do seu desvio-padrão; com $\Sigma = I$, é a distância euclidiana. Uma direção de variância quase zero na referência faz qualquer desvio nela valer muito, que é a explosão da KL da seção de [divergências entre gaussianas](#a-kl-entre-gaussianas). Com a [decomposição de Cholesky][w_cholesky] $\Sigma = L L^\top$, $\Delta^2 = \lVert L^{-1}(x - \mu) \rVert^2$, calculada sem inverter $\Sigma$.

Para $A$ simétrica, $A = Q \Lambda Q^\top$, e uma função de matriz é $f(A) = Q \operatorname{diag}(f(\lambda_i)) Q^\top$: a raiz quadrada, o logaritmo (que exige todo $\lambda_i > 0$) e a exponencial são todas assim. Traço e determinante saem dos autovalores, $\operatorname{Tr} A = \sum_i \lambda_i$ e $\det A = \prod_i \lambda_i$, e daí

$$\boxed{\ln \det A = \sum_i \ln \lambda_i = \operatorname{Tr} \ln A = 2 \sum_i \ln L_{ii}} \label{eq:funcoes-de-matriz-agem-nos-1} $$

em que $L$ é o fator de Cholesky de $A$ definida positiva. A última forma é a usada na prática, porque evita o produto dos autovalores, que transborda ou zera em dimensão alta.

### número de bins

Dois métodos clássicos escolhem quantos bins um histograma de $n$ pontos deve ter:

1. **Sturges** (1926)[^sturges1926]: $k = 1 + \log_2 n$ classes. O original fixa a largura em $C = R / (1 + 3.322 \log_{10} n)$, com $R$ a amplitude, e o arredondamento para cima é convenção posterior;
2. **Freedman e Diaconis** (1981)[^freedman1981]: largura $h = 2 \cdot \mathrm{IQR} \cdot n^{-1/3}$, com $\mathrm{IQR}$ a amplitude interquartil.

Sturges só depende de $n$ e supõe uma forma perto da normal; Freedman-Diaconis olha a dispersão e cresce como $n^{1/3}$. Uma combinação comum fica com a menor das duas larguras, isto é, com mais bins.

Para 500 pontos de uma normal padrão, Sturges dá 10 bins, Freedman-Diaconis dá largura $0.3758$ e 16 bins, e a combinação fica com 16.
{: .ilustracao}

O teste de [Kolmogorov-Smirnov][w_ks] de duas amostras dispensa os bins: compara as funções de distribuição empíricas pelo maior afastamento vertical, $\sup_z \lvert F_m(z) - G_n(z) \rvert$, sem forma paramétrica, para distribuições contínuas[^lehmann2005]. Ele olha uma variável de cada vez.

## topologia

<p class="topico">topologia</p>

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

### de uma matriz de correlação a um complexo

Dada uma matriz de correlação $R$ com $p$ variáveis e um limiar $t \in [0, 1]$, o grafo $G_t$ liga $i$ e $j$ quando $\lvert r_{ij} \rvert \geq t$. O complexo de cliques de $G_t$ tem como simplexos os conjuntos de vértices ligados dois a dois: um $k$-simplexo é uma [clique][w_clique] de $k + 1$ vértices. É o complexo de Vietoris-Rips da dissimilaridade $1 - \lvert r_{ij} \rvert$, com diâmetro $1 - t$.

Subir $t$ só tira arestas e cliques, então os complexos formam uma filtração. Cada clique $S$ com $\lvert S \rvert \geq 2$ existe enquanto $t \leq \min_{i, j \in S} \lvert r_{ij} \rvert$, e contribui $\pm 1$ para $\chi$. A curva de Euler é

$$\chi(t) = p + \sum_{S : \lvert S \rvert \geq 2} (-1)^{\lvert S \rvert - 1} \, \mathbf{1}\left[ \min_{i, j \in S} \lvert r_{ij} \rvert \geq t \right] \label{eq:de-uma-matriz-de-correlacao-a-1} $$

uma escada com degraus nos valores $\lvert r_{ij} \rvert$[^dlotko2023]. Em $t = 0$ o grafo é completo e $\chi(0) = 1$; em $t = 1$ sobram $p$ vértices isolados e $\chi(1) = p$. No meio, a curva pode ficar negativa, porque laços puxam $\chi$ para baixo.

### distância entre curvas de euler

Duas matrizes $P$ e $Q$ com as mesmas variáveis se comparam pela área entre as curvas:

$$\boxed{D(P, Q) = \int_0^1 \lvert \chi_P(t) - \chi_Q(t) \rvert \, dt} \label{eq:distancia-entre-curvas-de-1} $$

Como as curvas são escadas, a integral é uma soma finita sobre os pontos de corte. $D$ é simétrica e satisfaz a desigualdade triangular, e uma perturbação pequena dos dados muda pouco a curva[^dlotko2023]. Mas $D = 0$ não quer dizer estruturas iguais: é uma pseudométrica.

Um anel de 8 variáveis e dois anéis de 4, com correlação $0.4$ entre vizinhos, têm a mesma curva, com $\chi = 0$ entre $t = 0.2$ e $t = 0.4$, embora um tenha $\beta_0 = 1$ e $\beta_1 = 1$ e o outro, $\beta_0 = 2$ e $\beta_1 = 2$ (script `assets/_plots/informacao-e-divergencia_euler_checagens.py`).
{: .ilustracao}

A curva só vê a soma alternada, e uma separação em grupos que preserve essa soma passa despercebida.

O custo cresce rápido. Em $t = 0$ o complexo tem todos os $2^p - 1$ subconjuntos: 255 com 8 variáveis, cerca de $1.27 \times 10^{30}$ com 100. Decidir se um grafo tem uma clique de tamanho $k$ é NP-completo[^karp1972], e na prática se trunca a dimensão das cliques ou o intervalo de $t$.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 14</summary>

Duas matrizes de correlação com 8 variáveis e 300 observações: em $P$, dois blocos de 4 variáveis movidos por dois fatores, com $\lvert r \rvert$ de pelo menos $0.752$ dentro de cada bloco e no máximo $0.090$ entre blocos; em $Q$, variáveis independentes, com $\lvert r \rvert$ até $0.123$:

<div class="two-column-section">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

```python
# Curvas de Euler de duas matrizes de correlação (8 variáveis) e a área entre elas.
from itertools import combinations
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
n_obs, p = 300, 8
# P: dois blocos de 4 variáveis movidos por dois fatores latentes (r esperado = 1/(1+0.25) = 0.8 dentro do bloco)
f = rng.normal(size=(n_obs, 2))
XP = np.repeat(f, 4, axis=1) + 0.5 * rng.normal(size=(n_obs, p))
XQ = rng.normal(size=(n_obs, p))  # Q: variáveis independentes, sem estrutura
RP, RQ = np.abs(np.corrcoef(XP.T)), np.abs(np.corrcoef(XQ.T))

def contribuicoes(R):
    # cada clique S com |S| >= 2 existe enquanto t <= min |r_ij| em S; contribui (-1)^(|S|-1)
    return [(min(R[i, j] for i, j in combinations(S, 2)), (-1) ** (k - 1))
            for k in range(2, p + 1) for S in combinations(range(p), k)]

def chi(contrib, t):
    return p + sum(s for v, s in contrib if v >= t)  # p vértices sempre presentes

cP, cQ = contribuicoes(RP), contribuicoes(RQ)
# chi é constante em cada intervalo (b_i, b_{i+1}] entre valores de corte consecutivos
b = np.unique(np.clip([0.0, 1.0] + [v for v, _ in cP + cQ], 0, 1))
area = sum((b1 - b0) * abs(chi(cP, b1) - chi(cQ, b1)) for b0, b1 in zip(b[:-1], b[1:]))
t = np.linspace(0, 1, 2001)
yP = np.array([chi(cP, x) for x in t]); yQ = np.array([chi(cQ, x) for x in t])
riemann = np.mean(np.abs(yP - yQ))  # conferência numérica da integral em [0, 1]

print(f"|r| intra-bloco em P: min {min(RP[i, j] for i, j in combinations(range(4), 2)):.3f}, "
      f"max entre blocos {RP[:4, 4:].max():.3f}; max |r| em Q: {RQ[np.triu_indices(p, 1)].max():.3f}")
print(f"chi_P(0) = {chi(cP, 0.0)}, chi_Q(0) = {chi(cQ, 0.0)}, chi_P(1) = {chi(cP, 1.0)}, chi_Q(1) = {chi(cQ, 1.0)}")
print(f"chi_P(0.5) = {chi(cP, 0.5)}, chi_Q(0.5) = {chi(cQ, 0.5)}")
print(f"area exata = {area:.4f}; Riemann (2001 pontos) = {riemann:.4f}")

plt.rcParams["font.size"] = 16
fig, ax = plt.subplots(figsize=(7, 5))
ax.step(t, yP, where="post", label="P: dois blocos")
ax.step(t, yQ, where="post", label="Q: sem estrutura")
ax.fill_between(t, yP, yQ, step="post", alpha=0.25, color="gray", label=f"área = {area:.2f}")
ax.set_xlabel("limiar $t$ (aresta se $|r_{ij}| \\geq t$)")
ax.set_ylabel(r"$\chi(t)$")
ax.legend(loc="lower right")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_8.svg")
```

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_8.svg" alt="gráfico em escada da característica de Euler contra o limiar t, de 0 a 1: a curva de Q, sem estrutura, sobe rápido de 1 até 8 antes de t igual a 0.15; a curva de P, com dois blocos, fica em 2 de t igual a 0.1 até perto de 0.8 e só então sobe a 8; a área cinza entre as duas vale 4.21" loading="lazy"/>

</div>
</div>
</div>
</div>

Em $t = 0.5$, $\chi_P = 2$, os dois blocos cheios, e $\chi_Q = 8$, oito vértices isolados. A área entre as curvas é $4.2128$; uma soma de Riemann com 2001 pontos dá $4.2109$.

</details>

## referências

[^mackay]: {% reference davidmackay2003 %} Seções 2.1, 2.4, 2.6 e 8.1; versão 7.2, de 2005.
[^shannon]: {% reference shannon1948 %} Seção 6 e apêndice 2.
[^cover_kl]: {% reference cover2006 %} Seção 2.3 e teorema 5.4.3 ("wrong code").
[^cover2006]: {% reference cover2006 %} Cap. 8 (entropia diferencial), seções 8.1 a 8.6.
[^jeffreys1946]: {% reference jeffreys1946 %} Definição de J como a soma das duas KL, conferida em Lin (1991), eq. 2.2.
[^lpc_yurdakul]: {% reference lpc_yurdakul %}
[^lin1991]: {% reference lin1991 %} Eqs. 2.2 e 3.1 a 3.5.
[^endres2003]: {% reference endres2003 %}
[^durrieu2012]: {% reference durrieu2012 %} Eqs. 13 a 18.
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
[w_shannon]: https://pt.wikipedia.org/wiki/Claude_Shannon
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
