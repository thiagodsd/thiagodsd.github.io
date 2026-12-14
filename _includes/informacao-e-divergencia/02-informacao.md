### Informação

Jogar o dado honesto envolve três coisas: a face que saiu, as faces possíveis e a chance de 1/6 de cada uma. Um ensemble $X$ é essa tripla, $$(x, \mathcal{A}_X, \mathcal{P}_X)$$, em que $x$ é o resultado, $$\mathcal{A}_X = \{a_1, \dots, a_I\}$$ é o alfabeto dos valores possíveis e $$\mathcal{P}_X = \{p_1, \dots, p_I\}$$ são as probabilidades, com $P(x = a_i) = p_i \geq 0$ e soma 1. Como no MacKay, $P(x)$ abrevia $P(x = a_i)$[^mackay].

<div class="ilustracao" markdown="1">

Os dois dados da [fórmula de Bayes](#fórmula-de-bayes) formam um par de ensembles. Alguém pega um deles ao acaso e o joga 10 vezes. O dado é $X$, com $$\mathcal{A}_X = \{\text{honesto}, \text{viciado}\}$$ e $P(x) = 1/2$, e o número de 6 é $Y$, com alfabeto $$\{0, 1, \dots, 10\}$$. O par $(x, n)$ tem probabilidade

$$P(x, n) = \frac{1}{2}\binom{10}{n} p_x^{\,n} (1 - p_x)^{10 - n}, \label{eq:ensemble-2}$$

em que $p_x$ é a chance de sair 6 no dado $x$: 1/6 no honesto e 1/2 no viciado. Nenhum 6 em 10 jogadas tem $P(\text{honesto}, 0) = 0.0808$ e $P(\text{viciado}, 0) = 0.0005$. As duas variáveis são dependentes, e é isso que deixa adivinhar o dado pelos 6.

</div>

Em geral, um ensemble conjunto $XY$ tem como resultado o par $(x, y)$, com probabilidade conjunta $P(x, y)$, e a marginal e a condicional saem da conjunta:

$$P(x) = \sum_{y \in \mathcal{A}_Y} P(x, y), \qquad P(x \mid y) = \frac{P(x, y)}{P(y)} \label{eq:ensemble-1}$$

#### Conteúdo de informação e entropia

Saber que o dado honesto deu 6 informa mais do que saber que ele deu par, porque o 6 sai uma vez em 6 e o par, uma vez em 2. Uma função $h$ da probabilidade $p = P(x)$ que meça quanto um resultado informa precisa de quatro propriedades:

1. um resultado certo não informa nada: $h(1) = 0$;
2. quanto mais raro o resultado, mais ele informa: $h$ decresce com $p$;
3. dois resultados independentes informam a soma do que cada um informa: $h(pq) = h(p) + h(q)$;
4. $h$ é contínua.

Dois dados honestos jogados juntos dão (6, 6) com probabilidade 1/36, e saber o par informa o mesmo que saber as duas faces: a propriedade 3 exige $h(1/36) = h(1/6) + h(1/6)$. A função que transforma produto em soma é o logaritmo, e ela é a única. Escrevendo $p = e^{-t}$, com $t = \ln(1/p) \geq 0$, o produto $pq$ vira a soma dos expoentes, e $g(t) = h(e^{-t})$ cumpre $g(s + t) = g(s) + g(t)$. Pela [equação funcional de Cauchy][w_cauchy], a única $g$ contínua com essa propriedade é $g(t) = c\,t$, e então

$$h(p) = c \ln \frac{1}{p}, \label{eq:conteudo-de-informacao-1}$$

com $c > 0$ pela propriedade 2. Escolher $c$ é escolher a unidade. Com $c = 1/\ln 2$, uma moeda honesta vale 1 _bit_, e sai o conteúdo de informação de Shannon, também chamado surpresa (_surprisal_):

$$h(x) = \log_2 \frac{1}{P(x)} \label{eq:conteudo-de-informacao-3}$$

Com $c = 1$, a unidade é o _nat_, e 1 nat vale $1/\ln 2 = 1.443$ bit[^shannon].

No dado honesto, cada face vale $\log_2 6 = 2.58$ bits. No viciado, o 6, que sai metade das vezes, vale 1 bit, e o 1, que sai uma vez em 10, vale $\log_2 10 = 3.32$ bits.
{: .ilustracao}

Num target de classificação binária com 10% de positivos, um positivo vale $\log_2 \frac{1}{1/10} = 3.32$ bits e um negativo vale $\log_2 \frac{1}{9/10} = 0.15$ bit. A classe rara é a que mais informa.
{: .ilustracao}

A [entropia][w_entropia] de um ensemble, também chamada incerteza, é a média do conteúdo de informação dos seus resultados:

$$H(X) = \sum_{x \in \mathcal{A}_X} P(x) \log_2 \frac{1}{P(x)}, \label{eq:entropia-1}$$

com a convenção $0 \log_2 (1/0) = 0$.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Na figura, cada resultado é um retângulo de largura $P(x)$ e altura $\log_2 \frac{1}{P(x)}$, e a entropia é a área total. Com probabilidades 1/2, 1/4 e 1/4, as alturas são 1, 2 e 2 bits:

$$H = \tfrac{1}{2} \cdot 1 + \tfrac{1}{4} \cdot 2 + \tfrac{1}{4} \cdot 2 = 1.5 \text{ bit} \label{eq:entropia-4}$$

O resultado raro é alto e estreito, e o comum é baixo e largo.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_9a.svg" alt="três retângulos com largura igual à probabilidade e altura igual à surpresa em bits, de resultados de probabilidades 1/2, 1/4 e 1/4, com alturas 1, 2 e 2 e área total 1.5 bit" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

As horas de embarque de 1 439 986 corridas de táxi de Nova York, de janeiro a junho de 2016, dão 24 retângulos[^lpc_kaggle_nyc_taxi]. A hora das 5h, a mais rara, vale 6.61 bits, e a das 18h, a mais comum, 4.01. A área dá $H = 4.46$ bits[^script_taxi].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_9b.svg" alt="24 retângulos com largura igual à probabilidade e altura igual à surpresa em bits, um por hora do embarque de táxi, com o retângulo estreito e alto das 5h e o largo e baixo das 18h em vermelho, e uma linha pontilhada na altura 4.58 da uniforme" loading="lazy"/>

</div>
</div>
</div>
</div>

A largura total é sempre 1, e a área só chega ao máximo quando todos os retângulos têm a mesma largura:

$$\boxed{0 \leq H(X) \leq \log_2 \lvert \mathcal{A}_X \rvert} \label{eq:entropia-2}$$

O zero só acontece quando um resultado é certo, e o máximo só na distribuição uniforme. A prova do máximo sai da [divergência KL](#divergência-kl-e-informação-mútua).

O dado honesto está no máximo, $\log_2 6 = 2.58$ bits, e o viciado fica em 2.16. A hora do táxi fica em 4.46 bits, contra $\log_2 24 = 4.58$ da uniforme. Como $2^{4.46} = 22.1$, ela é tão incerta quanto um sorteio entre 22 horas igualmente prováveis.
{: .ilustracao}

O bit também conta perguntas. Para descobrir a face de um dado com perguntas de sim ou não, cada resposta é um dígito binário, e a sequência de respostas que leva a uma face é uma palavra de código. O melhor esquema gasta, em média, entre $H$ e $H + 1$ perguntas[^cover_20q], porque uma pergunta só rende 1 bit quando as duas respostas são igualmente prováveis.

No dado honesto, um esquema ótimo separa primeiro {1, 2} das outras quatro faces. Duas faces saem em 2 perguntas e quatro em 3, e a média é $(2 \cdot 2 + 4 \cdot 3)/6 = 2.67$ perguntas, contra $H = 2.58$ bits. A sobra de 0.08 vem de que 6 faces não se dividem ao meio em todas as perguntas.
{: .ilustracao}

A fórmula $\eqref{eq:entropia-1}$ já existia na mecânica estatística. Em nats, $k_B H$ é a entropia de Gibbs, $S = -k_B \sum_i p_i \ln p_i$, em que $p_i$ é a probabilidade de cada microestado e $k_B$ é a constante de Boltzmann. Com $W$ microestados igualmente prováveis, ela vira a entropia de Boltzmann, $S = k_B \ln W$, que é o teto da $\eqref{eq:entropia-2}$ com $W$ no lugar de $\lvert \mathcal{A}_X \rvert$[^wiki_entropia_termo]. O artigo de Shannon, de 1948, aponta essa semelhança[^shannon].

Num target binário com proporção $p = P(y = 1)$ de positivos, a entropia é a entropia binária:

$$H(p) = p \log_2 \frac{1}{p} + (1 - p) \log_2 \frac{1}{1 - p} \label{eq:entropia-3}$$

Ela vale 1 bit com as classes meio a meio, 0.47 bit com 10% de positivos e 0.08 bit com 1%. Com 10%, o positivo vale 3.32 bits, mas o negativo, de 0.15 bit, aparece 9 vezes em 10, e a média é $0.1 \times 3.32 + 0.9 \times 0.15 = 0.47$. Quanto mais desbalanceado o target, menor a incerteza sobre o rótulo de um exemplo sorteado.
{: .ilustracao}

#### Entropia conjunta e condicional

Antes das jogadas, a escolha entre os dois dados vale $H(X) = 1$ bit. Depois de contar os 6 em 10 jogadas, sobra menos incerteza sobre o dado. As definições abaixo medem quanto sobra.

A entropia conjunta de $X$ e $Y$ é a entropia do ensemble conjunto,

$$H(X, Y) = \sum_{x, y} P(x, y) \log_2 \frac{1}{P(x, y)}, \label{eq:entropia-conjunta-e-1}$$

e vale $H(X) + H(Y)$ se, e só se, $X$ e $Y$ são independentes; a prova vem com a [informação mútua](#divergência-kl-e-informação-mútua). A entropia condicional de $X$ dado um valor $y$, $H(X \mid y)$, é a entropia da distribuição $P(x \mid y)$. A de $X$ dado $Y$ é a média disso sobre $y$:

$$H(X \mid Y) = \sum_{y} P(y) \, H(X \mid y) = \sum_{x, y} P(x, y) \log_2 \frac{1}{P(x \mid y)} \label{eq:entropia-conjunta-e-2}$$

Tomando o logaritmo da regra do produto, $P(x, y) = P(x) P(y \mid x)$, e tirando a média, sai a regra da cadeia:

$$\boxed{H(X, Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)} \label{eq:entropia-conjunta-e-3}$$

A incerteza do par é a de uma variável mais a que sobra da outra.

Nos dois dados, $H(X, Y) = 3.463$ e $H(Y) = 3.055$ bits, e a regra da cadeia dá $H(X \mid Y) = 0.408$ bit[^script_numeros]. As 10 jogadas derrubam a incerteza sobre o dado de 1 bit para 0.41, em média. Com nenhum 6, $H(X \mid n = 0) = 0.05$ bit, e o dado é quase com certeza o honesto. Com três 6, plausíveis nos dois dados, $H(X \mid n = 3) = 0.99$ bit.
{: .ilustracao}

Só a média tem queda garantida, e um resultado isolado pode aumentar a incerteza. O exercício 8.2 do MacKay pede um caso assim[^mackay], e o dado viciado dá um.

No viciado, a face $X$ tem $H(X) = 2.16$ bits, e $Y$ diz se saiu 6 ou não. Saber que não saiu 6 deixa as faces 1 a 5 igualmente prováveis, e a incerteza sobe para $\log_2 5 = 2.32$ bits. Saber que saiu 6 a zera. Cada caso ocorre metade das vezes, e a média, $H(X \mid Y) = 1.16$ bit, fica abaixo de 2.16.
{: .ilustracao}

#### Divergência KL e informação mútua

O dado viciado dá 6 metade das vezes. Quem acha que o dado é honesto dá 1/6 a cada face, e para essa pessoa cada 6 tem surpresa $\log_2 6 = 2.58$ bits. Para quem conhece o dado, a surpresa de um 6 é $\log_2 2 = 1$ bit.

A surpresa depende da distribuição que dá a probabilidade, e duas distribuições entram na conta. A verdadeira, $P$, decide quantas vezes cada resultado aparece. O modelo, $Q$, decide a surpresa de cada resultado. A surpresa média de quem usa $Q$ diante de dados de $P$ é a entropia cruzada, a _cross-entropy_:

$$H(P, Q) = \sum_x P(x) \log_2 \frac{1}{Q(x)} \label{eq:divergencia-de-kullback-4}$$

Com o viciado no papel de $P$ e o honesto no de $Q$, toda face custa 2.58 bits, e $H(P, Q) = 2.58$ bits. Quem conhece o dado paga em média $H(P) = 2.16$ bits. A diferença é **o que se paga, em média, por usar o modelo errado**:

$$\sum_x P(x) \log_2 \frac{1}{Q(x)} - \sum_x P(x) \log_2 \frac{1}{P(x)} = \sum_x P(x) \log_2 \frac{P(x)}{Q(x)} \label{eq:divergencia-de-kullback-5}$$

Esse excesso é a entropia relativa (_relative entropy_), ou [divergência de Kullback-Leibler][w_kl] (KL), entre $P$ e $Q$:

$$D_{KL}(P \Vert Q) = \sum_x P(x) \log_2 \frac{P(x)}{Q(x)} \label{eq:divergencia-de-kullback-1}$$

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A figura repete o desenho da entropia com duas alturas por coluna. A largura de cada face é $P(x)$, porque os dados vêm de $P$, e o cinza vai até a menor das surpresas. O vermelho é a surpresa que o modelo cobra a mais, e o hachurado é a que ele cobra a menos. A KL é o vermelho menos o hachurado.

Os dados vêm do viciado. O 6 é largo e custa 1.58 bit a mais, e as faces de 1 a 5 são estreitas e custam 0.74 bit a menos: $0.79 - 0.37 = 0.42$ bit.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_32a.svg" alt="colunas, uma por face do dado, com largura igual à probabilidade sob o viciado, que gera os dados: as faces 1 a 5, estreitas, têm um trecho hachurado de 2.58 a 3.32 bits, e a face 6, larga, tem um bloco vermelho de 1 a 2.58 bits, KL de 0.42 bit" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Os dados vêm do honesto, e as larguras passam a ser 1/6: $0.61 - 0.26 = 0.35$ bit. **Trocar os argumentos troca as larguras, e por isso a KL não é simétrica** e não é uma distância[^script_kl].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_32b.svg" alt="colunas, uma por face do dado, com largura igual à probabilidade sob o honesto, que gera os dados: as faces 1 a 5 têm blocos vermelhos de 2.58 a 3.32 bits, e a face 6, um trecho hachurado de 1 a 2.58 bits, KL de 0.35 bit" loading="lazy"/>

</div>
</div>
</div>
</div>

Cada parcela da soma, $\log_2 \frac{P(x)}{Q(x)}$, é também o logaritmo da razão de verossimilhança (_log-likelihood ratio_) entre as hipóteses "os dados vêm de $P$" e "os dados vêm de $Q$": quantos bits de evidência o resultado $x$ dá a favor de $P$. A KL é a média dessa evidência quando os dados vêm de $P$. [Solomon Kullback][w_kullback] e [Richard Leibler][w_leibler], criptoanalistas que fizeram carreira na NSA (_National Security Agency_), a definiram em 1951 com essa leitura, como a informação média por observação para discriminar entre duas hipóteses[^kullback1951]. As duas leituras são a mesma conta, porque $\log_2 \frac{1}{Q(x)} - \log_2 \frac{1}{P(x)} = \log_2 \frac{P(x)}{Q(x)}$. Em compressão, a primeira é literal: um código montado para $Q$ gasta em média $H(P) + D_{KL}(P \Vert Q)$ bits por símbolo de $P$[^cover_kl].

<div class="ilustracao" markdown="1">

Num target binário com 10% de positivos, quem conhece a proporção paga em média a entropia, 0.47 bit. Um modelo que dá 50% a cada classe paga 1 bit por rótulo, qualquer que seja ele.

<br/>

| | positivo (10%) | negativo (90%) | média |
|:--|:--|:--|:--|
| surpresa com $P$ (10%) | 3.32 bits | 0.15 bit | $H(P) = 0.47$ bit |
| surpresa com $Q$ (50%) | 1 bit | 1 bit | $H(P, Q) = 1$ bit |
| diferença ponderada | $0.1 \times (1 - 3.32) = -0.23$ | $0.9 \times (1 - 0.15) = 0.76$ | $D_{KL} = 0.53$ bit |

<br/>

O modelo meio a meio ganha 2.32 bits em cada positivo e perde 0.85 bit em cada negativo. Os negativos são 9 vezes mais frequentes, e o saldo é uma perda de 0.53 bit por exemplo.

Em nats, essas médias são a _log loss_ de um classificador que prevê sempre a mesma probabilidade. O modelo de 50% tem _log loss_ $\ln 2 = 0.693$, e o de 10% tem 0.325, a entropia do target em nats; nenhum valor constante faz melhor. A KL é a diferença entre a _log loss_ do modelo e esse piso.

</div>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 1</summary>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A figura mostra a _log loss_ média de todos os modelos constantes: a cross-entropy $H(p, q)$, em bits, contra a probabilidade $q$ que o modelo dá ao positivo, com 10% de positivos nos dados. O mínimo, 0.47 bit, fica em $q = 0.1$, a proporção verdadeira, e a altura de cada barra vermelha até a curva é a $D_{KL}$ daquele $q$.

A curva sobe mais depressa à esquerda do mínimo que à direita. Dar 1% aos positivos custa 0.21 bit de KL, e dar 30% custa 0.17, embora 30% esteja mais longe de 10% que 1%. Subestimar a classe rara custa mais, porque cada positivo passa a custar $\log_2 100 = 6.64$ bits[^script_ilustracoes].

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

Na tabela, o modelo errado pagou menos que o certo nos positivos: 1 bit contra 3.32. Um modelo ganha num resultado quando dá a ele mais probabilidade que $P$, e as probabilidades somam 1, então sobra menos probabilidade, e mais surpresa, para os outros. A [desigualdade de Gibbs][w_gibbs] diz que essa troca nunca compensa na média ponderada por $P$:

$$\boxed{D_{KL}(P \Vert Q) \geq 0} \label{eq:divergencia-de-kullback-2}$$

com igualdade só quando $Q = P$. Ou seja, **a cross-entropy $H(P, Q)$ nunca fica abaixo da entropia $H(P)$, e só o próprio $P$ a atinge**. Minimizar a _log loss_ empurra $Q$ para $P$, porque só a KL depende do modelo.

A prova sai de $\ln t \leq t - 1$, que vale para todo $t > 0$, com igualdade só em $t = 1$: a reta $t - 1$ é a tangente do logaritmo em $t = 1$, e o logaritmo é côncavo, isto é, fica abaixo de todas as suas tangentes. Somando sobre os $x$ com $P(x) > 0$:

$$
\begin{aligned}
-D_{KL}(P \Vert Q) &= \sum_x P(x) \log_2 \frac{Q(x)}{P(x)} \\
&\leq \frac{1}{\ln 2} \sum_x P(x) \left( \frac{Q(x)}{P(x)} - 1 \right) \\
&= \frac{1}{\ln 2} \left( \sum_x Q(x) - 1 \right) \leq 0
\end{aligned} \label{eq:divergencia-de-kullback-3}
$$

A mesma desigualdade prova o teto da entropia. Com $U$ a distribuição uniforme sobre $\mathcal{A}_X$, cada termo da KL tem $\log_2 \frac{P(x)}{1/\lvert \mathcal{A}_X \rvert} = \log_2 \lvert \mathcal{A}_X \rvert - \log_2 \frac{1}{P(x)}$, e a média dá

$$H(X) = \log_2 \lvert \mathcal{A}_X \rvert - D_{KL}(P \Vert U) \leq \log_2 \lvert \mathcal{A}_X \rvert, \label{eq:divergencia-de-kullback-6}$$

com igualdade só na uniforme[^cover_kl]. A entropia é o teto menos a divergência até a uniforme.

Um dado adulterado, com dois 6 e nenhum 1, mostra o caso extremo da KL. O honesto tira 1 uma vez em 6, e o adulterado diz que isso é impossível, então $D_{KL}(\text{honesto} \Vert \text{adulterado})$ é infinita: **um resultado que o modelo dá como impossível tem surpresa infinita**. A inversa vale 0.33 bit.
{: .ilustracao}

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 2</summary>

No táxi, a hora do embarque dá $D_{KL}(\text{útil} \Vert \text{fds}) = 0.16$ bit e $D_{KL}(\text{fds} \Vert \text{útil}) = 0.18$ bit entre dias úteis e fins de semana.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A fração das corridas em cada hora separa os dois tipos de dia: o fim de semana é mais alto de madrugada, e o dia útil, das 6h às 9h.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_10a.svg" alt="fração das corridas por hora do embarque em dia útil, em preto, e no fim de semana, em vermelho, com o fim de semana mais alto de madrugada e o dia útil mais alto das 6h às 9h" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A figura mostra a parcela de cada hora em $D_{KL}(\text{útil} \Vert \text{fds})$. O rush das 6h às 9h soma 0.21 bit: às 7h saem 4.7% das corridas de dia útil e 1.6% das de fim de semana.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_10b.svg" alt="parcelas de D_KL(útil||fds) por hora do embarque, positivas em vermelho das 6h às 9h e, menores, das 17h às 22h" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em $D_{KL}(\text{fds} \Vert \text{útil})$, a madrugada de 0h a 4h soma 0.31 bit, mais que o total: às 2h saem 4.0% das corridas de fim de semana e 1.1% das de dia útil. Em cada direção, as maiores parcelas vêm das horas comuns no primeiro argumento, como as colunas largas da figura dos dados[^script_taxi].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_10c.svg" alt="parcelas de D_KL(fds||útil) por hora do embarque, positivas em vermelho de 0h a 4h e, pequenas, das 11h às 16h" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 3</summary>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A leitura da KL como evidência média vira um desenho. Rola-se o dado honesto, e a cada jogada soma-se $\log_2 \frac{P_\text{honesto}(x)}{P_\text{viciado}(x)}$: 0.74 bit quando sai de 1 a 5, e $-1.58$ bit quando sai 6. A soma é a evidência acumulada a favor de "honesto". Cada trajetória cinza é um sorteio de 100 jogadas. Elas tremem, mas sobem em média com a inclinação $D_{KL}(\text{honesto} \Vert \text{viciado}) = 0.35$ bit por jogada, a reta vermelha (a média das 20 trajetórias deu 0.39). Juntar 10 bits, uma razão de 1024 para 1, leva em média 28.6 jogadas.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_22a.svg" alt="evidência acumulada em bits contra o número de jogadas, de 0 a 100, com dados do dado honesto: 20 trajetórias cinza sobem tremendo em torno de uma reta vermelha de inclinação 0.35 bit por jogada; uma linha pontilhada marca 10 bits" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com os dados do viciado e a evidência a favor de "viciado", a inclinação é $D_{KL}(\text{viciado} \Vert \text{honesto}) = 0.42$ bit, e os 10 bits chegam em 23.6 jogadas. **A assimetria da KL é a diferença entre essas duas inclinações.**

Cover e Thomas tiram dessa taxa o lema de Chernoff-Stein: fixando em no máximo $\varepsilon$ a chance de rejeitar $P$ quando ela é verdadeira, a menor chance de aceitar $P$ quando os dados vêm de $Q$ cai como $2^{-n D_{KL}(P \Vert Q)}$, com $n$ observações[^cover_stein][^script_ilustracoes].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_22b.svg" alt="evidência acumulada em bits contra o número de jogadas, de 0 a 100, com dados do viciado: 20 trajetórias cinza sobem em torno de uma reta vermelha de inclinação 0.42 bit por jogada; uma linha pontilhada marca 10 bits" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 4</summary>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Quando o modelo é mais simples que os dados, minimizar cada direção dá um modelo diferente. Aqui $P$ tem duas corcovas, gaussianas de desvio 0.6 centradas em $-2$ e $2$, com metade da massa cada, e $Q$ é uma gaussiana só, ajustada de dois jeitos[^script_ilustracoes]:

1. minimizando $D_{KL}(P \Vert Q)$, sai $\mathcal{N}(0, 2.09^2)$, a gaussiana com a média e a variância de $P$. Os pesos são de $P$, e onde $P$ tem massa e $Q$ dá densidade baixa, a parcela explode; $Q$ se espalha para cobrir as duas corcovas, mesmo pondo massa no vale;
2. minimizando $D_{KL}(Q \Vert P)$, sai $\mathcal{N}(2.00, 0.61^2)$, sobre uma corcova só. Agora os pesos são de $Q$: pôr massa no vale, onde $p(0) = 0.0026$, custa caro, e ignorar a outra corcova não custa nada.

A primeira é a _forward KL_, e o ajuste por ela tende a cobrir toda a massa de $P$ (_mass-covering_). A segunda é a _reverse KL_, e o ajuste tende a se fixar num modo de $P$ (_mode-seeking_); Tom Minka, seguindo Frey et al., chama as duas de _inclusive_ e _exclusive_[^minka2005]. A figura repete, em uma dimensão, a 10.3 do livro de [Christopher Bishop][w_bishop][^bishop2006]. Cada ajuste é ruim na régua do outro: a gaussiana larga tem $D_{KL}(Q \Vert P) = 1.27$ nats, e a estreita, $D_{KL}(P \Vert Q) = 10.2$ nats.

Um classificador de risco de crédito treinado com _log loss_ está na primeira direção, porque a _log loss_ média é $H(P) + D_{KL}(P \Vert Q)$, com $P$ a frequência dos rótulos e $Q$ o modelo[^cover_kl]. Um único mau pagador a quem o modelo dá probabilidade zero leva a _log loss_ ao infinito.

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

Nos dois dados, as 10 jogadas baixaram a incerteza sobre o dado de 1 bit para 0.408. A queda, 0.592 bit, é a [informação mútua][w_im] entre o dado e o número de 6. Em geral, a informação mútua é **quanto a incerteza sobre $x$ cai, em média, quando se conhece $y$**:

$$I(X; Y) = H(X) - H(X \mid Y) \label{eq:informacao-mutua-1}$$

Pela regra da cadeia, $H(X) - H(X \mid Y) = H(X) + H(Y) - H(X, Y)$, uma expressão simétrica em $X$ e $Y$. Logo $I(X; Y) = I(Y; X)$: **o que $y$ conta sobre $x$ é o mesmo que $x$ conta sobre $y$**. Escrevendo as três entropias como médias sobre a conjunta,

$$
\begin{aligned}
I(X; Y) &= \sum_{x, y} P(x, y) \left[ \log_2 \frac{1}{P(x)} + \log_2 \frac{1}{P(y)} - \log_2 \frac{1}{P(x, y)} \right] \\
&= \sum_{x, y} P(x, y) \log_2 \frac{P(x, y)}{P(x) P(y)},
\end{aligned} \label{eq:informacao-mutua-2}
$$

isto é,

$$\boxed{I(X; Y) = D_{KL}\big(P(x, y) \,\Vert\, P(x) P(y)\big)} \label{eq:informacao-mutua-3}$$

A informação mútua é **a divergência entre a distribuição conjunta e a que haveria se $X$ e $Y$ fossem independentes**. Pela desigualdade de Gibbs, $I(X; Y) \geq 0$, com zero só na independência, e daí $H(X \mid Y) \leq H(X)$: observar $Y$ não aumenta a incerteza em média.

Escrevendo $P(x, y) = P(y) P(x \mid y)$, o $P(y)$ se cancela dentro do logaritmo, e a soma sobre $x$ vira a KL entre a _posterior_ $P(x \mid y)$ e a _prior_ $P(x)$:

$$\boxed{I(X; Y) = \sum_y P(y) \, D_{KL}\big(P(x \mid y) \,\Vert\, P(x)\big)} \label{eq:informacao-mutua-4}$$

A informação mútua é **quanto, em média, a _posterior_ se afasta da _prior_**.

<div class="ilustracao" markdown="1">

O MacKay resume essas relações numa figura de áreas (figura 8.1). Com os dois dados e 10 jogadas:

<img class="terco" src="/img/informacao-e-divergencia_5.svg" alt="seis barras horizontais em bits: no alto, H(X, Y) com 3.46; abaixo, H(X) com 1.00, alinhada à esquerda; depois, H(Y) com 3.06, alinhada à direita; na última linha, três trechos lado a lado que somam 3.46: H(X | Y) com 0.41, I(X; Y) com 0.59, onde H(X) e H(Y) se sobrepõem, e H(Y | X) com 2.46" loading="lazy"/>

As três barras de baixo somam $H(X, Y) = 3.46$ bits: $H(X \mid Y) = 0.41$, $I(X; Y) = 0.59$ e $H(Y \mid X) = 2.46$. A informação mútua é o trecho em que $H(X)$ e $H(Y)$ se sobrepõem.

</div>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 5</summary>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

No desenho da $\eqref{eq:informacao-mutua-4}$, cada valor de $y$ dá uma coluna, a _posterior_ $P(x \mid y)$. Sem dependência, toda coluna seria igual à _prior_ $P(x)$, e a informação mútua é a média ponderada de quanto cada coluna se afasta dela.

No táxi, a velocidade média de uma corrida, a distância em linha reta dividida pela duração, depende da hora do embarque. A mediana é 22.8 km/h às 5h, 10.8 km/h ao meio-dia e 15.3 km/h às 23h. A correlação de Pearson entre hora e velocidade é $-0.11$, porque a velocidade desce da madrugada para a tarde e volta a subir à noite, e a correlação só mede a inclinação de uma reta.

Na figura, a velocidade está cortada em 20 faixas, cada uma com 5% das corridas, então a _prior_ é a uniforme, 0.05 por faixa, e sem dependência a imagem seria um cinza liso. As colunas da madrugada concentram as corridas nas faixas rápidas.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_12a.svg" alt="mapa de cinza da distribuição das faixas de velocidade em cada hora do embarque, com as faixas rápidas escuras de 0h a 6h e uma linha vermelha da velocidade mediana em forma de U, alta de madrugada, baixa das 8h às 18h" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A coluna das 5h se afasta 0.94 bit da uniforme, e a do meio-dia, 0.08 bit. Ponderando pelas horas, $I = 0.100$ bit[^script_taxi].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_12b.svg" alt="barras vermelhas da divergência entre a coluna de cada hora do embarque e a uniforme, com pico de 0.94 bit às 5h e média de 0.100 bit" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 2</summary>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Nos dois dados, a divergência entre a conjunta e o produto das marginais dá os mesmos 0.592 bit, e a média das divergências entre _posterior_ e _prior_ também[^script_numeros].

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

#### Variáveis contínuas

Uma altura medida em metros e a mesma altura em centímetros têm a mesma incerteza. Para uma variável contínua, a probabilidade de um valor exato é zero, e quem a descreve é a densidade (_probability density_) $f$: a probabilidade de $X$ cair num intervalo pequeno de largura $\Delta$ em torno de $x$ é perto de $f(x)\,\Delta$. Trocando a soma da entropia pela integral, as duas alturas dão números que diferem em $\ln 100 = 4.61$ nats. De onde vem a diferença, e que quantidade não sofre dela?

Fatiando a reta em intervalos de largura $\Delta$, a variável fatiada $X^\Delta$ cai no intervalo $i$ com probabilidade $p_i \approx f(x_i) \, \Delta$, em que $x_i$ é um ponto do intervalo. A entropia dela é uma entropia discreta comum:

$$H(X^\Delta) = -\sum_i f(x_i) \Delta \ln \big( f(x_i) \Delta \big) = -\sum_i f(x_i) \Delta \ln f(x_i) - \ln \Delta \sum_i f(x_i) \Delta \label{eq:informacao-em-variaveis-5}$$

A primeira soma é uma soma de Riemann e tende a uma integral, e na segunda, $\sum_i f(x_i) \Delta \to 1$. Sobra

$$H(X^\Delta) \approx -\int f(x) \ln f(x) \, dx - \ln \Delta, \label{eq:informacao-em-variaveis-6}$$

e o segundo termo explode quando $\Delta \to 0$: dizer exatamente qual número real saiu exige infinitos dígitos, e cada vez que $\Delta$ cai pela metade, a entropia ganha um bit (seção 11.3 do MacKay). O termo que explode não depende de $f$, só da régua. Jogando-o fora, fica a [entropia diferencial][w_hdif][^cover2006]:

$$\boxed{h(X) = -\int f(x) \ln f(x) \, dx} \label{eq:informacao-em-variaveis-1}$$

A mecânica estatística clássica tem o mesmo problema. Contar microestados exige fatiar o espaço de fase em células de volume arbitrário, e a entropia fica definida a menos de uma constante que depende do tamanho da célula; a termodinâmica não sente a constante, porque só usa diferenças e derivadas da entropia[^fitzpatrick_entropia]. A mecânica quântica fixa a célula, com $\delta q \, \delta p$ igual à constante de Planck por grau de liberdade, e foi assim que Sackur e Tetrode chegaram, em 1912, à entropia absoluta do gás ideal monoatômico[^grimus2013]. Uma variável aleatória qualquer não tem essa célula natural, e $h(X)$ fica presa à régua.

Daqui em diante, o logaritmo é o natural, e a unidade é o nat. O $\ln$ simplifica as contas com densidades da forma $e^{(\cdot)}$, como a gaussiana, e é a unidade dos livros de estatística e das bibliotecas numéricas.

Por herdar a régua, $h$ tem dois defeitos:

1. $h$ pode ser negativa. Para $X \sim \mathcal{N}(\mu, \sigma^2)$, $$\ln f(x) = -\tfrac{1}{2} \ln (2 \pi \sigma^2) - \tfrac{(x - \mu)^2}{2 \sigma^2}$$, e a esperança (_expected value_, a média ponderada pela densidade) do segundo termo é $1/2$, porque $\mathbb{E}[(X - \mu)^2] = \sigma^2$. Então $h(X) = \tfrac{1}{2} \ln (2 \pi e \sigma^2)$, negativa para $\sigma < 1/\sqrt{2 \pi e} = 0.242$. A uniforme num intervalo de comprimento $L$ tem $h = \ln L$, e $e^{h}$ é o comprimento da uniforme com a mesma entropia (seção 8.2 do Cover e Thomas). Com $\sigma < 0.242$, esse comprimento fica abaixo de 1, a unidade da régua, e $h$ fica negativa sem que a informação seja negativa.
2. $h$ muda com a unidade. Se $Y = g(X)$, com $g$ bijetora e diferenciável, a mudança de variável dá $f_Y(g(x)) = f_X(x) / \lvert \det J_g(x) \rvert$, e o jacobiano fica dentro do logaritmo:

   $$h(Y) = h(X) + \mathbb{E}\left[ \ln \lvert \det J_g(X) \rvert \right], \label{eq:informacao-em-variaveis-2}$$

   em que $J_g$ é a matriz jacobiana de $g$, a tabela das derivadas parciais $\partial g_i / \partial x_j$. Em uma dimensão, $\lvert \det J_g \rvert$ é só $\lvert g'(x) \rvert$, o fator pelo qual $g$ estica comprimentos perto de $x$. Na altura, $g(x) = 100x$ tem derivada 100 em todo ponto, e $h(Y) = h(X) + \ln 100$: são os 4.61 nats do começo da seção.

A KL não tem esse defeito. O mesmo fatiamento, aplicado a duas densidades $p$ e $q$, dá

$$D_{KL}(P^\Delta \Vert Q^\Delta) = \sum_i p(x_i) \Delta \ln \frac{p(x_i) \Delta}{q(x_i) \Delta} \to \int p(x) \ln \frac{p(x)}{q(x)} \, dx, \label{eq:informacao-em-variaveis-7}$$

e o $\Delta$ aparece em cima e embaixo e cancela. Pelo mesmo motivo, a KL não depende da régua. Com a mesma bijeção $g$ aplicada às duas distribuições, o jacobiano divide as duas densidades e cancela na razão:

$$\boxed{D_{KL}(\tilde{p} \Vert \tilde{q}) = D_{KL}(p \Vert q)} \label{eq:informacao-em-variaveis-3}$$

A informação mútua é uma KL e herda as duas propriedades, e por isso o MacKay diz que ela é a quantidade que importa (seção 11.3).

Para a gaussiana em $d$ dimensões, $X \sim \mathcal{N}(\mu, \Sigma)$, a mesma conta do item 1 dá

$$\boxed{h(X) = \tfrac{1}{2} \ln \left( (2 \pi e)^d \det \Sigma \right),} \label{eq:informacao-em-variaveis-4}$$

em que $\Sigma$ é a matriz de covariância e $\det \Sigma$, o seu determinante, os dois construídos na seção [de uma variável a várias](#de-uma-variável-a-várias). A média não entra.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 3</summary>

Um script refaz o caminho da seção[^script_continua]:

1. fatiando $\mathcal{N}(0, 1)$ com $\Delta = 1$, $1/4$, $1/16$ e $1/256$, a entropia discreta sobe de $1.46$ para $6.96$ nats, sem limite, enquanto $H(X^\Delta) + \ln \Delta$ vai de $1.4590$ para $1.4189$, o valor de $h$;
2. a entropia diferencial de $\mathcal{N}(0, \sigma^2)$ vale $1.42$ nats com $\sigma = 1$, zero com $\sigma = 0.242$ e $-1.58$ com $\sigma = 0.05$, igual pela fórmula e pela integral numérica;
3. duas gaussianas em $\mathbb{R}^2$ transformadas pela mesma $y = Ax + b$, com $\lvert \det A \rvert = 0.1$, mantêm a KL em $0.658291$, enquanto a entropia de cada uma cai exatamente $\ln 0.1 = -2.302585$ nats.

</details>

A KL entre duas gaussianas de uma variável tem forma fechada e é o modelo do caso multidimensional. Sejam $P = \mathcal{N}(\mu_P, \sigma_P^2)$ e $Q = \mathcal{N}(\mu_Q, \sigma_Q^2)$. O logaritmo da razão das densidades é

$$\ln \frac{p(x)}{q(x)} = \ln \frac{\sigma_Q}{\sigma_P} - \frac{(x - \mu_P)^2}{2 \sigma_P^2} + \frac{(x - \mu_Q)^2}{2 \sigma_Q^2}, \label{eq:informacao-em-variaveis-8}$$

e a KL é a média disso sob $P$. A média de $(x - \mu_P)^2$ é $\sigma_P^2$, e a de $(x - \mu_Q)^2$ é $\sigma_P^2 + (\mu_P - \mu_Q)^2$, a variância mais o quadrado do deslocamento. Juntando,

$$\boxed{D_{KL}(P \Vert Q) = \ln \frac{\sigma_Q}{\sigma_P} + \frac{\sigma_P^2 + (\mu_P - \mu_Q)^2}{2 \sigma_Q^2} - \frac{1}{2}} \label{eq:informacao-em-variaveis-9}$$

O deslocamento das médias entra medido em desvios de $Q$, $(\mu_P - \mu_Q)^2 / \sigma_Q^2$, e as larguras entram pela razão de variâncias $\lambda = \sigma_P^2 / \sigma_Q^2$: com as médias iguais, a KL vale $\tfrac{1}{2}(\lambda - \ln \lambda - 1)$. A seção [de uma variável a várias](#de-uma-variável-a-várias) transforma essas duas peças em matrizes.

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 6</summary>

<div class="two-column-section imagem-esquerda">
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

e, na outra direção, $\ln \frac{1}{0.6} + \frac{0.36 + 0.25}{2} - \frac{1}{2} = 0.316$ nat. A integral numérica dá os mesmos valores.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_24a.svg" alt="densidade de P, cinza e larga, e a de Q, vermelha, mais estreita e deslocada para a direita, contra x de -4 a 4" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em $p \ln \frac{p}{q}$, o integrando de $D_{KL}(P \Vert Q)$, a maior parte da área vem da cauda esquerda de $P$, perto de $x = -1.2$, onde $P$ ainda tem massa e $Q$, estreita e deslocada para a direita, quase não tem.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_24b.svg" alt="integrando p ln(p/q) contra x, de -4 a 4, com uma área vermelha grande à esquerda, perto de x igual a -1.2, e uma área cinza negativa à direita, total 0.73 nat" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em $q \ln \frac{q}{p}$, o integrando da outra direção, a massa de $Q$ fica dentro da de $P$, e a área é menor. A parte cinza, negativa, é onde o segundo argumento tem mais densidade que o primeiro, como o hachurado da figura dos dados, e a área total nunca fica negativa, pela desigualdade de Gibbs[^script_ilustracoes].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_24c.svg" alt="integrando q ln(q/p) contra x, de -4 a 4, com uma área vermelha à direita e uma cinza à esquerda, total 0.32 nat" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>

#### Comparar duas amostras: Jeffreys, PSI, KS e JSD

Um modelo de crédito foi desenvolvido com 20 mil clientes, cujo score tem média 600 e desvio 50. Na produção, a média do score subiu 15 pontos. A população mudou o bastante para tirar o modelo do domínio em que foi treinado? A KL pede um lado de referência, e aqui nenhuma das duas amostras é a verdade.

Somando a KL nas duas direções, sai a divergência de Jeffreys. [Harold Jeffreys][w_jeffreys] a usou em 1946, ao procurar uma distribuição _prior_ que não mudasse com a troca de parâmetros[^jeffreys1946], e Kullback e Leibler chamaram essa soma de "divergência"[^kullback1951]:

$$J(P, Q) = D_{KL}(P \Vert Q) + D_{KL}(Q \Vert P) = \int (p - q) \ln \frac{p}{q} \label{eq:jeffreys-e-a-soma-das-duas-1}$$

No crédito, a comparação entre desenvolvimento e produção se chama PSI (_population stability index_, índice de estabilidade da população). O nome aparece em Karakoulas (2004), e o livro de _scorecards_ de Siddiqi o popularizou, para o score e para cada variável[^taplin2019]. **O PSI é a Jeffreys calculada sobre bins:**

$$\boxed{\mathrm{PSI} = \sum_i (p_i - q_i) \ln \frac{p_i}{q_i} = D_{KL}(p \Vert q) + D_{KL}(q \Vert p),} \label{eq:jeffreys-e-a-soma-das-duas-3}$$

em que $p_i$ e $q_i$ são as frações de cada amostra no bin $i$. Cada parcela é $\geq 0$, porque $p_i - q_i$ e $\ln(p_i / q_i)$ têm o mesmo sinal, e um bin vazio de um lado só dá PSI infinito.

Os cortes usuais (abaixo de 0.1, nenhuma mudança relevante; de 0.1 a 0.25, mudança pequena; acima de 0.25, mudança grande) vêm de livros de crédito como o de Lewis, sem justificativa estatística[^dupisanie2023]. Yurdakul e Naranjo mostram que, sem _drift_ nenhum, $(1/n + 1/m)^{-1} \, \mathrm{PSI}$ segue aproximadamente uma qui-quadrado com $B - 1$ graus de liberdade, com $n$ e $m$ os tamanhos das amostras e $B$ o número de bins. A média do PSI sem _drift_ é então $(1/n + 1/m)(B - 1)$, e o corte certo depende dos três números[^lpc_yurdakul].

A mesma fórmula, com bons e maus pagadores no lugar de desenvolvimento e produção, é o IV (_information value_, valor de informação), o poder de separação de uma variável num scorecard[^siddiqi2005]. O fator $\ln(p_i / q_i)$ de cada parcela é o WOE (_weight of evidence_, peso da evidência), a razão de verossimilhança da [leitura da KL como evidência](#divergência-kl-e-informação-mútua). [Alan Turing][w_turing] e [I. J. Good][w_good] o usaram em Bletchley Park, em 1941, contra as cifras alemãs, e Turing mostrou a Good que o WOE esperado nunca é negativo, a desigualdade de Gibbs com outro nome[^good1979].

O valor do PSI depende dos bins. O $\Delta$ cancela na razão, como na [KL contínua](#variáveis-contínuas), mas a contagem em cada bin, com uma amostra finita, não cancela. Dois métodos clássicos escolhem quantos bins um histograma de $n$ pontos deve ter:

1. **Sturges** (1926)[^sturges1926]: $k = 1 + \log_2 n$ classes, que supõem uma forma perto da normal;
2. **Freedman e Diaconis** (1981)[^freedman1981]: largura $\Delta = 2 \cdot \mathrm{IQR} \cdot n^{-1/3}$, com $\mathrm{IQR}$ (_interquartile range_) a distância entre os quantis de 25% e 75%.

Uma combinação comum fica com a menor das duas larguras, isto é, com mais bins.

Para 500 pontos de uma normal padrão, Sturges dá 10 bins, Freedman-Diaconis dá largura $0.3758$ e 16 bins, e a combinação fica com 16.
{: .ilustracao}

O teste de [Kolmogorov-Smirnov][w_ks] (KS) de duas amostras dispensa os bins. [Andrei Kolmogorov][w_kolmogorov] propôs em 1933 a comparação de uma amostra com uma distribuição dada[^kolmogorov1933], e [Nikolai Smirnov][w_smirnov], em 1939, a de duas amostras entre si[^smirnov1939]. O teste compara as funções de distribuição empíricas pelo maior afastamento vertical, $\sup_z \lvert F_m(z) - G_n(z) \rvert$, sem forma paramétrica, para distribuições contínuas[^lehmann2005]. Ele olha uma variável de cada vez.

O PSI herda o defeito da KL: um bin vazio de um lado só o leva ao infinito. A [divergência de Jensen-Shannon][w_jsd] (JSD), que Lin propôs em 1991 para ter uma divergência sempre finita[^lin1991], compara cada distribuição com a mistura $M = \tfrac{1}{2}(P + Q)$, que tem massa onde $P$ ou $Q$ têm:

$$\mathrm{JSD}(P, Q) = \tfrac{1}{2} D_{KL}(P \Vert M) + \tfrac{1}{2} D_{KL}(Q \Vert M) \label{eq:jensen-shannon-e-limitada-por-1}$$

O teto sai da informação mútua. Seja $Z$ uma moeda honesta que escolhe de qual distribuição $X$ é sorteado. A marginal de $X$ é $M$, e pela $\eqref{eq:informacao-mutua-4}$, com $Z$ no lugar de $X$,

$$I(X; Z) = \tfrac{1}{2} D_{KL}(P \Vert M) + \tfrac{1}{2} D_{KL}(Q \Vert M) = \mathrm{JSD}(P, Q) \label{eq:jensen-shannon-e-limitada-por-2}$$

A informação mútua não passa da entropia de nenhuma das duas variáveis, e $H(Z) = \ln 2$, então

$$\boxed{0 \leq \mathrm{JSD}(P, Q) \leq \ln 2} \label{eq:jensen-shannon-e-limitada-por-3}$$

O nome e as cotas são de Lin[^lin1991], e $\sqrt{\mathrm{JSD}}$ é uma métrica[^endres2003]. O nome junta Jensen, da [desigualdade][w_jensen] que prova $\mathrm{JSD} \geq 0$ (a entropia é côncava, e a da mistura não fica abaixo da média das entropias), e Shannon, da entropia.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 4</summary>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Seja $P = \mathcal{N}(0, 1)$ e $Q = \mathcal{N}(\mu, 1)$, com $\mu$ de 0 a 6. As duas KL valem $\mu^2 / 2$, e a Jeffreys vale $\mu^2$. A JSD não tem forma fechada entre gaussianas, porque $M$ é uma mistura, e sai por integração numérica. A curva tracejada é um limitante superior de Durrieu et al., que só usa as duas KL[^durrieu2012].

Com $\mu = 1$, a JSD vale $0.1114$. Com $\mu = 6$, ela vale $0.6893$, perto do teto $\ln 2 = 0.6931$, enquanto a KL já está em $18$ e a Jeffreys em $36$[^script_divergencias].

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
<summary markdown="span">Ilustração 7</summary>

Volta o modelo de crédito do começo da seção: 20 mil clientes de desenvolvimento, com score de média 600 e desvio 50. A produção chega de quatro jeitos, e o PSI usa os 10 decis do desenvolvimento como bins, exceto no último cenário, com bins fixos de 20 pontos:

<br/>

| Cenário da produção | PSI | JSD | KS | p-valor do KS |
|:--|:--|:--|:--|:--|
| média 15 pontos acima, 20 mil clientes | 0.083 | 0.0103 | 0.121 | $4 \times 10^{-129}$ |
| sem drift, 200 clientes | 0.041 | 0.0051 | 0.056 | 0.54 |
| média 2 pontos acima, 1 milhão de clientes | 0.0021 | 0.0003 | 0.019 | $1 \times 10^{-6}$ |
| 3% dos clientes entre 320 e 340, bin vazio no desenvolvimento | $\infty$ | 0.0109 | 0.030 | $3 \times 10^{-8}$ |

<br/>

Uma leitura por linha da tabela:

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Um deslocamento de 0.3 desvio fica abaixo de 0.1, o corte de alerta do PSI, enquanto o teste KS o rejeita com p-valor de $10^{-129}$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_16a.svg" alt="histograma de score de 300 a 850, desenvolvimento em cinza e produção em contorno vermelho, com a média da produção 15 pontos acima, PSI 0.083 e KS 0.121" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

200 clientes sem drift nenhum dão PSI de 0.041, metade do deslocamento real. É o piso de ruído de Yurdakul e Naranjo: $(1/200 + 1/20\,000) \times 9 = 0.045$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_16b.svg" alt="histograma de score de 300 a 850, desenvolvimento em cinza e produção em contorno vermelho, sem drift, com 200 clientes na produção, contorno serrilhado, PSI 0.041" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com 1 milhão de clientes, 2 pontos de deslocamento, irrelevantes para qualquer decisão, saem com p-valor de $10^{-6}$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_16c.svg" alt="histograma de score de 300 a 850, desenvolvimento em cinza e produção em contorno vermelho, com a média 2 pontos acima e 1 milhão de clientes na produção, curvas sobrepostas, PSI 0.002" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A cauda nova leva ao infinito o PSI e a $D_{KL}(\text{produção} \Vert \text{desenvolvimento})$, enquanto a JSD fica em 0.0109, num teto de $\ln 2 = 0.69$, e o KS em 0.030, num teto de 1[^script_ilustracoes].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_16d.svg" alt="histograma de score de 300 a 850, desenvolvimento em cinza e produção em contorno vermelho, com 3% dos clientes da produção numa barra isolada entre 320 e 340, PSI infinito e JSD 0.0109" loading="lazy"/>

</div>
</div>
</div>
</div>

O resumo de cada medida:

<br/>

| Medida | Vê | Ponto fraco |
|:--|:--|:--|
| PSI | mudança de massa entre bins, nas duas direções | depende dos bins; bin vazio dá infinito; piso de ruído com amostra pequena |
| KL | o mesmo, com uma referência fixa | assimétrica; infinita com valor novo |
| JSD | o mesmo, sempre finita, teto $\ln 2$ | depende dos bins; perto do teto, deixa de separar mudança forte de extrema |
| KS | maior distância entre as funções de distribuição, sem bins | uma variável por vez; pouco sensível às caudas; p-valor sempre pequeno com amostra grande |

<br/>

As fraquezas da JSD e do KS estão na comparação de métodos de _drift_ do NannyML[^nannyml_drift]; as do PSI, em Yurdakul e Naranjo[^lpc_yurdakul].

</details>

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 8</summary>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

O táxi dá um caso real. Cada dia de janeiro a junho de 2016 é comparado com janeiro inteiro pela distribuição da hora do embarque, em 24 bins. A mediana é de 7 986 corridas por dia, e a do PSI, 0.062. Dos 26 domingos, 25 passam de 0.1 sem que nada tenha mudado, contra 1 dos 130 dias úteis, porque janeiro mistura dias úteis e fins de semana, e o domingo tem outro perfil de hora, o da Ilustração 2.

Em 23 de janeiro, um sábado, uma nevasca levou o governo do estado a proibir a circulação de veículos na cidade por volta do meio-dia[^wiki_nevasca2016]. Saíram 1 617 corridas, nenhuma depois das 18h: 6 bins vazios. Para não dividir por zero, soma-se um $\varepsilon$ às frações, e o PSI do dia passa a depender dele: 5.33 com $\varepsilon = 10^{-6}$, 3.78 com $10^{-4}$ e 1.88 com $10^{-2}$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_17a.svg" alt="PSI diário da hora do embarque contra a data, de janeiro a julho de 2016, em escala logarítmica, a maioria dos dias entre 0.02 e 0.3, com linhas pontilhadas em 0.1 e 0.25 e dois pontos vermelhos isolados, 5.33 e 1.42, nos dias 23 e 24 de janeiro da nevasca" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A JSD do mesmo dia é 0.42 bit, sem $\varepsilon$ nenhum, num teto de 1 bit[^script_taxi].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_17b.svg" alt="JSD diária em bits contra a data, de janeiro a julho de 2016, quase zero em todos os dias, com os pontos vermelhos dos dias 23 e 24 de janeiro em 0.42 e 0.11, abaixo da linha do teto de 1 bit" loading="lazy"/>

</div>
</div>
</div>
</div>

</details>
