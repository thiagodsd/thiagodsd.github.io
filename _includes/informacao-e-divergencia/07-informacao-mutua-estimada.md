### Informação mútua estimada

Nos 6 pontos, a correlação entre $x_1$ e $x_2$ é 0.5, e na [gaussiana com a covariância deles](#entropia-e-kl-de-gaussianas) a informação mútua vale 0.144 nat. Os dois números dizem que $x_1$ e $x_2$ andam juntas.
{: .ilustracao}

Ficam duas perguntas: o que a informação mútua vê que a correlação não vê, e como calculá-la quando só se têm os pontos, sem a densidade.

O não exemplo da correlação é a parábola, como em [correlação é cosseno](#correlação-é-cosseno). Com $x$ gaussiana padrão, $z$ um ruído gaussiano de desvio 0.5 e $y = x^2 + z$, 5 000 pontos têm correlação $-0.0016$, embora $y$ seja quase função de $x$. A informação mútua, estimada pelo método da próxima subseção (o chapéu em $\hat{I}$ marca a estimativa), dá 0.79 nat.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Na gaussiana dos 6 pontos, 1 000 pontos sorteados, com os 6 em preto, têm correlação 0.49 e estimativa 0.15 nat.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_50a.svg" alt="mil pontos cinza de uma gaussiana inclinada na diagonal e os 6 pontos da amostra em preto, título rho igual a 0.49 e I estimada igual a 0.15 nat" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Da parábola, a figura mostra 1 000 dos 5 000 pontos, em volta da curva $y = x^2$[^script_informacao_mutua_estimada]. **A correlação mede o alinhamento com uma reta, e a informação mútua mede quanto uma variável reduz a incerteza sobre a outra, seja qual for a forma.**

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_50b.svg" alt="mil pontos cinza em forma de U em volta da curva vermelha y igual a x ao quadrado, título rho igual a 0.00 e I estimada igual a 0.79 nat" loading="lazy"/>

</div>
</div>
</div>
</div>

Na gaussiana dos 6 pontos, cada variável tem variância 2 e [entropia diferencial](#variáveis-contínuas) $\tfrac{1}{2} \ln (2 \pi e \cdot 2) = 1.766$ nat. O par tem $\det \Sigma = 3$ e entropia 3.387 nats. As duas marginais somam 3.531 nats, 0.144 a mais que o par.
{: .ilustracao}

Para variáveis contínuas, a informação mútua é a KL entre a densidade conjunta $f(x, y)$ e o produto das marginais, e a conta acima é a forma dela com entropias diferenciais:

$$I(X; Y) = \iint f(x, y) \ln \frac{f(x, y)}{f(x) f(y)} \, dx \, dy = h(X) + h(Y) - h(X, Y) \label{eq:informacao-mutua-estimada-1} $$

em que $h$ é a entropia diferencial. Como a KL, ela não muda com nenhuma troca inversível e suave de cada variável (unidade, logaritmo, cubo), porque os jacobianos se cancelam[^cover2006].

Medindo $x_1$ numa unidade 10 vezes menor, $h(x_1)$ sobe $\ln 10 = 2.303$ nats, $h(x_1, x_2)$ sobe os mesmos 2.303, e a diferença continua 0.144 nat.
{: .ilustracao}

Na gaussiana bivariada qualquer, com desvios $\sigma_X$ e $\sigma_Y$ e correlação $\rho$, o determinante da covariância é $\sigma_X^2 \sigma_Y^2 (1 - \rho^2)$, e as variâncias se cancelam na $\eqref{eq:informacao-mutua-estimada-1}$:

$$
\begin{aligned}
I(X; Y) &= \tfrac{1}{2} \ln (2 \pi e \sigma_X^2) + \tfrac{1}{2} \ln (2 \pi e \sigma_Y^2) \\
&\quad - \tfrac{1}{2} \ln \big( (2 \pi e)^2 \sigma_X^2 \sigma_Y^2 (1 - \rho^2) \big) \\
&= \boxed{-\tfrac{1}{2} \ln (1 - \rho^2)}
\end{aligned} \label{eq:informacao-mutua-estimada-2}
$$

Com $\rho = 0.5$, $-\tfrac{1}{2} \ln 0.75 = 0.144$ nat, o número dos 6 pontos. Com $\rho = 0$, dá zero; com $\rho \to 1$, vai a infinito, porque o determinante vai a zero.

Invertida, a $\eqref{eq:informacao-mutua-estimada-2}$ devolve a correlação a partir da informação mútua. Nos 6 pontos, $e^{-2 \cdot 0.144} = 0.75 = 1 - 0.5^2$, e $\sqrt{1 - 0.75} = 0.5$.
{: .ilustracao}

[Edward Linfoot][w_linfoot], matemático britânico, propôs em 1957 usar essa inversão em qualquer distribuição, gaussiana ou não, para ter uma medida de correlação feita de informação[^linfoot1957][^shevlyakov2017]. É o coeficiente de correlação informacional:

$$r = \sqrt{1 - e^{-2 I(X; Y)}} \label{eq:informacao-mutua-estimada-3} $$

que leva $I \in [0, \infty)$ a $r \in [0, 1)$. Na parábola, a estimativa de 0.79 nat dá $r = 0.89$, contra a correlação de $-0.0016$. Três propriedades:

1. na gaussiana, $r = \lvert \rho \rvert$ exatamente: 0.5 nos 6 pontos;
2. $r$ não tem sinal: os 6 pontos refletidos, com $x_2$ trocado por $-x_2$, têm correlação $-0.5$, a mesma informação mútua de 0.144 nat e $r = 0.5$;
3. perto de zero, $r \approx \sqrt{2 I}$, uma curva que sai de $I = 0$ na vertical e amplifica qualquer erro de $I$.

#### Vizinhos mais próximos estimam a informação mútua

Com dados, a densidade não é conhecida, e as entropias da $\eqref{eq:informacao-mutua-estimada-1}$ têm de sair dos pontos. Alexander Kraskov, Harald Stögbauer e [Peter Grassberger][w_grassberger] publicaram em 2004 o estimador KSG, das iniciais deles[^kraskov2004]. Eles queriam conferir se as componentes de uma [análise de componentes independentes][w_ica] (ICA, _independent component analysis_), método que separa sinais misturados, saíam de fato independentes, e partiram do estimador de entropia por vizinhos de Kozachenko e Leonenko, de 1987[^kozachenko1987].

A ideia é medir densidade por contagem. A distância usada é a norma do máximo, $\lVert z - z' \rVert =$ $\max(\lvert x - x' \rvert, \lvert y - y' \rvert)$, também chamada [distância de Chebyshev][w_chebyshev], e nela a bola em volta de um ponto é um quadrado. O quadrado que vai até o $k$-ésimo vizinho de um ponto guarda $k$ dos outros pontos, então a massa de probabilidade $p$ dele é perto de $k/N$, e massa dividida por área é a densidade local.

A entropia usa a média de $\ln p$, e não o logaritmo da média $k/N$. O logaritmo é côncavo, e pela [desigualdade de Jensen][w_jensen], $\mathbb{E}[\ln p] < \ln \mathbb{E}[p]$. A massa $p$ tem [distribuição beta][w_beta] de parâmetros $k$ e $N - k$, e a correção exata troca $\ln(k/N)$ por $\psi(k) - \psi(N)$, em que $\psi$ é a [função digama][w_digama], a derivada de $\ln \Gamma$. Ela vale $\psi(1) = -0.5772$ e cresce pela regra $\psi(n + 1) = \psi(n) + 1/n$.

Com $k = 1$ e $N = 2$, só há um outro ponto, e a massa até ele é uniforme em $[0, 1]$. A média de $\ln p$ é $\int_0^1 \ln p \, dp = -1$, que é $\psi(1) - \psi(2)$, enquanto $\ln(1/2) = -0.69$.
{: .ilustracao}

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Nos 6 pontos, com $k = 1$, o vizinho mais próximo de $(2, 1)$ é $(1, 2)$, a $\max(1, 1) = 1$, e o quadrado vermelho tem meio-lado $\epsilon = 1$. Na faixa vertical $\lvert x_1 - 2 \rvert < 1$ não cai nenhum outro ponto, e $n_x = 0$. Na horizontal $\lvert x_2 - 1 \rvert < 1$ cai $(-1, 1)$, e $n_y = 1$. A contagem é estrita, e $(1, 2)$, na borda, fica fora. Os pontos $\pm(2, 1)$ e $\pm(1, 2)$ dão todos um 0 e um 1.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_51a.svg" alt="os 6 pontos pretos da amostra e o ponto (2, 1) em vermelho, com um quadrado vermelho de meio-lado 1, uma faixa vertical e uma horizontal cinza da largura do quadrado e o ponto (-1, 1) circulado em vermelho; título epsilon igual a 1, n_x igual a 0, n_y igual a 1" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

O ponto $(1, -1)$ está isolado. O vizinho mais próximo está a 2, o quadrado é maior, e cada faixa pega 2 pontos: $n_x = n_y = 2$[^script_informacao_mutua_estimada].

**Onde os pontos seguem a diagonal, o vizinho no plano está perto nas duas coordenadas, e as faixas ficam quase vazias**, e é isso que a fórmula abaixo lê como dependência.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_51b.svg" alt="os 6 pontos pretos da amostra e o ponto (1, -1) em vermelho, com um quadrado vermelho de meio-lado 2, as faixas cinza e quatro pontos circulados; título epsilon igual a 2, n_x igual a 2, n_y igual a 2" loading="lazy"/>

</div>
</div>
</div>
</div>

Com $N$ pontos $z_i = (x_i, y_i)$, o KSG faz em cada ponto a conta feita em $(2, 1)$ e $(1, -1)$:

1. achar a distância $\epsilon_i$ ao $k$-ésimo vizinho no plano, com a norma do máximo;
2. contar $n_x(i)$, os pontos com $\lvert x_j - x_i \rvert < \epsilon_i$, e $n_y(i)$, o mesmo em $y$;
3. calcular

$$\hat{I}(X; Y) = \psi(k) + \psi(N) - \left\langle \psi(n_x + 1) + \psi(n_y + 1) \right\rangle \label{eq:vizinhos-mais-proximos-1} $$

em que $\langle \cdot \rangle$ é a média sobre os pontos.

<div class="ilustracao" markdown="1">

Nos 6 pontos, $\psi(n_x + 1) + \psi(n_y + 1)$ vale $\psi(1) + \psi(2) = -0.1544$ nos quatro pontos de $\pm(2, 1)$ e $\pm(1, 2)$, e $2 \psi(3) = 1.8456$ em $\pm(1, -1)$. A média é 0.5122, e com $\psi(6) = 1.7061$:

$$
\begin{aligned}
\hat{I} &= -0.5772 + 1.7061 - 0.5122 \\
&= 0.6167 \text{ nat}
\end{aligned} \label{eq:vizinhos-mais-proximos-2}
$$

São 4.3 vezes os 0.144 nat da gaussiana: com 6 pontos, o estimador erra muito. Com os 1 000 pontos sorteados da gaussiana, os da primeira figura desta seção, dá 0.147.

</div>

Usar o mesmo $\epsilon_i$ no plano e nas faixas faz os erros das três entropias da $\eqref{eq:informacao-mutua-estimada-1}$ se cancelarem em boa parte. O quadrado se adapta aos dados: tem meio-lado 1 entre $\pm(2, 1)$ e $\pm(1, 2)$, que estão próximos, e 2 em $\pm(1, -1)$, que estão isolados. Os autores recomendam $k$ entre 2 e 4, exceto para testar independência, caso em que um $k$ maior reduz a variância.

Na gaussiana dos 6 pontos, o rótulo $c$, igual a 1 quando $x_1 > 0$ e a 0 no resto, tem entropia $\ln 2 = 0.693$ nat. Conhecer $x_2$ baixa essa incerteza para 0.606, e a informação mútua entre $c$ e $x_2$ é 0.087 nat[^script_informacao_mutua_estimada].
{: .ilustracao}

Para uma variável discreta e uma contínua, Brian Ross adaptou o KSG em 2014[^ross2014]. O raio sai do $k$-ésimo vizinho entre os pontos com o mesmo rótulo, e $m_i$ conta os pontos de todo o conjunto dentro desse raio:

$$\hat{I} = \psi(N) - \langle \psi(N_c) \rangle + \psi(k) - \langle \psi(m) \rangle \label{eq:vizinhos-mais-proximos-3} $$

em que $N_c$ é o número de pontos com o rótulo do ponto $i$. Em 100 sorteios de 1 000 pontos, com $k = 3$, a estimativa média é 0.087, com desvio-padrão 0.020. O scikit-learn, biblioteca Python de aprendizado de máquina, implementa os dois estimadores em `mutual_info_regression` e `mutual_info_classif`, com $k = 3$, e troca estimativas negativas por zero.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 6</summary>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Gaussianas bivariadas com $\rho$ de 0 a 0.95 e $n = 1\,000$, estimadas com o KSG e convertidas no $r$ de Linfoot.

Com $\rho = 0.5$, o KSG dá 0.1470 nat, igual ao do scikit-learn, contra 0.1438 exatos. Com $\rho = 0.05$, a informação mútua exata é 0.0013, a estimativa dá 0.0376, e o $r$ de Linfoot sai 0.27: o erro pequeno de $I$ vira um erro grande de $r$, como na propriedade 3[^script_informacao_mutua].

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

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Na curva da $\eqref{eq:informacao-mutua-estimada-3}$, o ponto preto é a gaussiana dos 6 pontos, com $I = 0.144$ e $r = 0.5$. O erro do Exemplo 6 em $\rho = 0.05$ é de 0.036 nat e leva $r$ de 0.05 a 0.27. O mesmo erro somado aos 0.144 leva $r$ de 0.5 a 0.55[^script_informacao_mutua_estimada]. **Perto da independência, o mesmo erro de estimativa move o coeficiente de Linfoot 4.4 vezes mais.**

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_52.svg" alt="curva preta do r de Linfoot contra I em nat, de 0 a 0.6, que sai da origem quase na vertical; o ponto preto dos 6 pontos em I igual a 0.144 e r igual a 0.5; tracejados vermelhos levam I de 0.0013 a 0.0376 a r de 0.05 a 0.27, e o mesmo acréscimo a partir de 0.144 a r igual a 0.55" loading="lazy"/>

</div>
</div>
</div>
</div>

Esse viés não é acaso de uma amostra. Em 300 réplicas com $\rho = 0$, a estimativa cortada em zero tem viés de $+0.0083$ nat com $n = 1\,000$, e o $r$ médio fica em 0.0793[^script_ksg_vies]. Variáveis independentes aparecem com "correlação" perto de 0.08.
{: .ilustracao}

#### A matriz de coeficientes pode não ser uma covariância

Com o $r$ de Linfoot em mãos, a tentação é montar com ele uma matriz, par a par, e usá-la onde se usaria a matriz de correlação, por exemplo na [KL entre gaussianas](#a-kl-entre-gaussianas). Uma matriz de covariância é sempre [semidefinida positiva](#média-covariância-e-combinações-lineares). Uma matriz montada par a par com coeficientes de Linfoot não tem essa garantia.

Com as duas variáveis dos 6 pontos, a matriz de Linfoot tem 1 na diagonal e 0.5 fora, igual à de correlação, com autovalores 1.5 e 0.5. Com duas variáveis ela nunca falha: os autovalores da matriz de linhas $(1, r)$ e $(r, 1)$ são $1 \pm r$, e $r < 1$.
{: .ilustracao}

O não exemplo precisa de quatro variáveis. Para quatro variáveis de uma gaussiana com correlações $R_{ij} = 0.9 \cos(\theta_i - \theta_j)$ fora da diagonal, 1 na diagonal e $\theta = 0^\circ, 45^\circ, 90^\circ, 135^\circ$, a matriz $R$ tem autovalores 0.1, 0.1, 1.9 e 1.9. A matriz de Linfoot, que é $\lvert R \rvert$, tem autovalor $1 - 0.9 \sqrt{2} = -0.2728$; estimada pelo KSG com $n = 2\,000$, $-0.2683$[^script_informacao_mutua_estimada].
{: .ilustracao}

<details class="exercicio" markdown="1">
<summary markdown="span">Ilustração 9</summary>

<div class="two-column-section imagem-esquerda">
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

Multiplicar pelos desvios-padrão dos dois lados não conserta, porque a [lei de inércia](#a-lei-de-inércia-e-os-autovalores-generalizados) preserva o número de autovalores negativos[^higham2002]. Com desvios 1, 2, 5 e 10, a matriz resultante continua com um autovalor negativo, $-1.21$[^script_informacao_mutua_estimada].

A informação mútua vê dependências que a covariância não vê, mas não todas. Uma medida feita só de informação mútua par a par não distingue os 6 pontos dos refletidos, pela propriedade 2, nem vê dependência que só aparece em três variáveis juntas.

Sejam $x$ e $y$ sinais independentes, cada um $+1$ ou $-1$ com probabilidade 1/2, e $z = x y$. Os três pares têm informação mútua zero: saber $x$ sem $y$ não diz nada sobre $z$. Mesmo assim, $z$ é função de $(x, y)$, e $I(z; (x, y)) = H(z) = \ln 2 = 0.693$ nat[^script_informacao_mutua_estimada].
{: .ilustracao}
