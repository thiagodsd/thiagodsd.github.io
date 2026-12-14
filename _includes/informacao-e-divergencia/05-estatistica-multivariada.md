### Estatística multivariada

As [divergências entre gaussianas](#divergências-entre-gaussianas) veem os dados só pela média e pela covariância, e as duas são estimadas de uma amostra. Esta seção trata de três problemas dessa estimativa, com os 6 pontos de [de uma variável a várias](#de-uma-variável-a-várias): o denominador da covariância, um autovalor pequeno, que faz a distância de Mahalanobis explodir, e um autovalor negativo, que aparece quando faltam dados.

#### Covariância e correlação

Os desvios de $x_1$ nos 6 pontos são 2, $-2$, 1, $-1$, 1 e $-1$, e somam zero, porque a média sai deles mesmos. Conhecidos 5 desvios, o sexto está decidido: só 5 variam livremente.
{: .ilustracao}

Com $n$ observações $x_1, \dots, x_n \in \mathbb{R}^d$ e média $\bar{x}$, a covariância amostral é

$$S = \frac{1}{n - \text{ddof}} \sum_{k=1}^{n} (x_k - \bar{x})(x_k - \bar{x})^\top \label{eq:covariancia-e-correlacao-1}$$

em que ddof (_delta degrees of freedom_, o nome do parâmetro no NumPy) é o que se tira de $n$ no denominador, 0 ou 1. Nos 6 pontos, ddof = 0 dá a matriz de linhas $(2, 1)$ e $(1, 2)$, usada até aqui, e ddof = 1 dá linhas $(2.4, 1.2)$ e $(1.2, 2.4)$.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A razão de tirar 1 aparece com $n = 2$. Uma amostra de duas observações, $x_a$ e $x_b$, é um ponto do plano. A média é a projeção dele na diagonal $x_a = x_b$, e o desvio é a parte perpendicular a ela: a amostra $(3, 1)$ tem média 2 e desvio $(1, -1)$. Os pontos cinza são 400 amostras de uma gaussiana de variância 1 por eixo. Cada eixo contribui com 1 para o quadrado da distância ao centro verdadeiro, e o desvio só fica com uma das duas direções: em média, o quadrado dele vale 1, e não 2. Com $n$ observações, os desvios ficam no subespaço de dimensão $n - 1$ perpendicular a $(1, \dots, 1)$, e a soma dos quadrados tem média $(n - 1) \sigma^2$. **O grau de liberdade perdido é a dimensão que a média ocupa.**

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_40a.svg" alt="o plano x_a por x_b com 400 pontos cinza sorteados em torno da origem, a diagonal x_a igual a x_b, uma seta preta da origem até (2, 2), a média, e uma seta vermelha de (2, 2) até a amostra (3, 1), o desvio, perpendicular à diagonal" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A média de cada estimativa, contra $n$, sai de 50 000 amostras de uma gaussiana de variância 2, a de $x_1$ nos 6 pontos. Dividindo por $n$, a média é $(n - 1)/n$ vezes a variância verdadeira, 1.67 com $n = 6$. Dividindo por $n - 1$, é 2 para todo $n$[^script_estatistica_multivariada].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_40b.svg" alt="a média da estimativa da variância contra n de 2 a 20: dividindo por n - 1, pontos pretos em 2; dividindo por n, pontos vermelhos que sobem de 1 em n igual a 2 até 1.9 em n igual a 20" loading="lazy"/>

</div>
</div>
</div>
</div>

Com ddof = 0 sai o estimador de máxima verossimilhança sob um modelo normal. Com ddof = 1, a [correção de Bessel][w_bessel], o estimador é não viesado para amostras iid (independentes e identicamente distribuídas). O padrão muda entre bibliotecas: `np.var` divide por $n$, e `np.cov` e o pandas (`.var()`, `.cov()`) dividem por $n - 1$.

Nos 6 pontos, a correlação de $x_1$ e $x_2$ é $1/\sqrt{2 \cdot 2} = 0.5$ com ddof = 0 e $1.2/\sqrt{2.4 \cdot 2.4} = 0.5$ com ddof = 1.
{: .ilustracao}

A correlação de Pearson, o cosseno da [seção de correlação](#correlação-é-cosseno), é $r_{ij} = S_{ij} / \sqrt{S_{ii} S_{jj}}$, e o denominador da $\eqref{eq:covariancia-e-correlacao-1}$ se cancela. Com $D$ a matriz diagonal dos desvios-padrão e $R$ a matriz de correlações, $S = D R D$. Nos 6 pontos, $D = \sqrt{2} I$, e $R$ tem linhas $(1, 0.5)$ e $(0.5, 1)$.

A covariância amostral é [semidefinida positiva](#média-covariância-e-combinações-lineares) por uma conta direta. Para qualquer vetor $v$,

$$v^\top S v = \frac{1}{n - \text{ddof}} \sum_{k} \left( v^\top (x_k - \bar{x}) \right)^2 \geq 0 \label{eq:covariancia-e-correlacao-2}$$

isto é, $v^\top S v$ é a variância amostral da combinação $v^\top x$, uma soma de quadrados. A conta pede que todas as entradas de $S$ saiam das mesmas $n$ linhas, e a [subseção de dados faltantes](#dados-faltantes-e-regularização) mostra o que acontece sem isso.

Elevando $x_2$ ao cubo, os 6 valores viram 1, $-1$, 8, $-8$, $-1$ e 1. Os pontos $\pm(1, 8)$ ficam longe dos outros e puxam a correlação de Pearson de 0.5 para 0.452. A ordem dos valores não muda, e a correlação calculada sobre a ordem fica em 0.485 antes e depois (valores repetidos recebem o posto médio).
{: .ilustracao}

A [correlação de Spearman][w_spearman] é a de Pearson calculada sobre os postos (_ranks_), a posição de cada valor na lista ordenada, e capta qualquer relação monótona. [Charles Spearman][w_cspearman], psicólogo britânico, propôs em 1904 trocar as medidas pelos postos ao correlacionar capacidades mentais: na correlação de Pearson, os casos extremos, que são os mais sujeitos a erro, pesam demais[^spearman1904]. Para a normal bivariada, $\rho_S = \frac{6}{\pi} \arcsin(\rho / 2)$, que difere de $\rho$ em no máximo $0.018$, perto de $\rho = 0.594$[^lu2024]. Na gaussiana dos 6 pontos, $\rho = 0.5$ e $\rho_S = 0.483$.

#### Autovalores pequenos e a distância de Mahalanobis

Mantenha a variância dos 6 pontos em 3 ao longo de $u_1 = (1, 1)/\sqrt{2}$ e encolha a variância ao longo de $u_2 = (1, -1)/\sqrt{2}$. O ponto $(2, 2)$ fica a 1.63 desvio do centro em todos os casos. O ponto $(2, -2)$ fica a 2.83 desvios com variância 1, a 5.66 com 0.25 e a 14.1 com 0.04.
{: .ilustracao}

Na [teoria espectral](#traço-determinante-e-funções-de-matriz), a inversa de $S$ saiu como soma de projeções com peso $1/\lambda_i$, e a [Mahalanobis](#padronização-whitening-e-mahalanobis) dos 6 pontos, como $y_1^2 / 3 + y_2^2$. Em $d$ dimensões,

$$d_M^2(x) = (x - \mu)^\top \Sigma^{-1} (x - \mu) = \sum_{i=1}^{d} \frac{y_i^2}{\lambda_i} \label{eq:autovalores-pequenos-1}$$

em que $y_i = u_i^\top (x - \mu)$ é a coordenada do desvio ao longo do autovetor $u_i$ de $\Sigma$, e $\lambda_i$ é o autovalor, a variância nessa direção.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A figura mostra as elipses de 1 desvio com variância 1, 0.25 e 0.04 ao longo de $u_2$. O ponto $(2, 2)$ está sobre $u_1$, com $y = (2.83, 0)$, e não sente a mudança. O ponto $(2, -2)$ está sobre $u_2$, com $y = (0, 2.83)$, e a $\eqref{eq:autovalores-pequenos-1}$ dá $d_M^2 = 8/\lambda_2$: 8, 32 e 200[^script_estatistica_multivariada].

**Uma direção de variância quase zero faz qualquer desvio nela valer muito.** A Mahalanobis é a primeira parcela da KL entre gaussianas, que explode pelo mesmo motivo nas [divergências entre gaussianas](#divergências-entre-gaussianas).

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_41.svg" alt="os 6 pontos cinza no plano x1 por x2 e três elipses de 1 desvio, todas com semieixo raiz de 3 na diagonal (1, 1) e cada vez mais finas na diagonal (1, -1), para variância 1, 0.25 e 0.04 nessa direção; ponto vermelho em (2, 2), rotulado 1.63, e ponto vermelho em (2, -2), rotulado 2.83, 5.66 e 14.1" loading="lazy"/>

</div>
</div>
</div>
</div>

Na prática, $d_M^2$ sai sem inverter $\Sigma$: resolve-se $L z = x - \mu$, que é triangular, e soma-se $z_i^2$, como no [_whitening_](#padronização-whitening-e-mahalanobis).

#### Dados faltantes e regularização

<div class="ilustracao" markdown="1">

Suponha que, nos 6 pontos, $x_1$ não foi medido em $\pm(2, 1)$, e $x_2$ não foi medido em $\pm(1, -1)$. A deleção por pares (_pairwise deletion_) calcula cada entrada com as linhas em que as duas variáveis dela foram observadas: a variância de $x_1$ com $\pm(1, 2)$ e $\pm(1, -1)$, a de $x_2$ com $\pm(2, 1)$ e $\pm(1, 2)$, e a covariância só com $\pm(1, 2)$. Cada subconjunto tem média zero, e sai

$$M = \begin{pmatrix} 1 & 2 \\ 2 & 2.5 \end{pmatrix} \label{eq:dados-faltantes-1}$$

A correlação seria $2/\sqrt{2.5} = 1.26$, acima de 1. Os autovalores são 3.886 e $-0.386$, e a combinação $-0.822 x_1 + 0.570 x_2$ teria variância $-0.386$. A decomposição de Cholesky falha.

</div>

Usar só as linhas completas, $\pm(1, 2)$, dá uma matriz semidefinida positiva, de linhas $(1, 2)$ e $(2, 4)$, mas de determinante zero: os dois pontos caem numa reta, e a gaussiana deles não tem densidade no plano.
{: .ilustracao}

A $\eqref{eq:covariancia-e-correlacao-2}$ precisa de uma única matriz de dados centrada por trás de $S$. Na deleção por pares, cada entrada sai de um conjunto de linhas diferente, e **a matriz pode ter autovalor negativo, coisa que nenhuma covariância tem**. [Nicholas Higham][w_higham], analista numérico britânico, tratou em 2002 o problema como ele chega das finanças: correlações entre ações calculadas com dados incompletos saem com autovalores negativos, e é preciso achar a matriz de correlação válida mais próxima[^higham2002]. Com três variáveis, a tabela impossível de correlações 0.9, 0.9 e $-0.9$ da [seção de correlação](#correlação-é-cosseno) aparece do mesmo jeito, com cada par observado num bloco diferente de linhas.

Com $M = U \Lambda U^\top$, a decomposição da [teoria espectral](#autovalores-autovetores-e-a-decomposição), três consertos comuns mexem só nos autovalores e mantêm os autovetores:

1. **ridge**, $M + c I$, soma $c$ a todos os autovalores. Arthur Hoerl e Robert Kennard, da Universidade de Delaware e da DuPont, propuseram em 1970 somar uma constante à diagonal de $X^\top X$ na regressão linear, em que $X$ é a matriz das variáveis explicativas, quando as variáveis explicativas são tão correlacionadas que a matriz fica perto de singular[^hoerl1970];
2. **encolhimento de Ledoit e Wolf**[^ledoit2004], uma média ponderada entre $M$ e $m I$, com $m = \operatorname{Tr}(M)/d$: cada autovalor vira $\alpha m + (1 - \alpha) \lambda_i$, com a intensidade $\alpha \in [0, 1]$ escolhida pelos dados. Olivier Ledoit e Michael Wolf trabalhavam com carteiras de ações, em que a covariância amostral de centenas de ativos tem erro grande[^ledoit2004honey]. O peso $\alpha$ é a fração do quadrado da distância entre a covariância amostral e $m I$ que se atribui a ruído amostral, e o ruído se mede pela dispersão das matrizes $x_k x_k^\top$ de uma observação só em torno da covariância amostral;
3. **piso de autovalores**, $U \operatorname{diag}(\max(\lambda_i, \varepsilon)) U^\top$, que só muda os autovalores abaixo de $\varepsilon$; com $\varepsilon = 0$, é a matriz semidefinida mais próxima na norma de Frobenius[^higham2002].

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Os três consertos levam o autovalor $-0.386$ de $M$ a 0.1:

1. o ridge soma 0.486 aos dois autovalores, que vão a 4.372 e 0.1, e a diagonal vai de $(1, 2.5)$ a $(1.486, 2.986)$;
2. Ledoit-Wolf, com $m = 1.75$ e $\alpha = 0.228$, escolhido aqui para chegar a 0.1, leva o autovalor maior a 3.4 e a diagonal a $(1.171, 2.329)$, e mantém o traço, 3.5;
3. o piso só troca o $-0.386$ por 0.1, e a diagonal vai a $(1.328, 2.658)$.

Cada matriz $A$ desenha a curva $x^\top A x = 1$. Com os dois autovalores positivos, ela é uma elipse de semieixos $1/\sqrt{\lambda_i}$. Com o autovalor negativo de $M$, a equação não tem solução nas direções perto da dele, e a curva vermelha se abre numa hipérbole. O eixo longo das elipses depende só do autovalor menor, 0.1 nos três consertos, e por isso elas quase coincidem.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_42a.svg" alt="no plano x1 por x2, a hipérbole vermelha de x transposto M x igual a 1 e três elipses quase coincidentes, alongadas na direção de 145 graus, do ridge, de Ledoit-Wolf e do piso" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Na variância $v^\top A v$ de cada direção $v = (\cos \theta, \sin \theta)$, a curva vermelha desce abaixo de zero perto de 145°, e as outras ficam acima.

**Os três consertos mudam as variâncias da diagonal**, que eram valores medidos[^script_estatistica_multivariada].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_42b.svg" alt="a variância v transposto A v contra a direção de 0 a 180 graus, com a curva vermelha da deleção por pares abaixo de zero perto de 145 graus e as três curvas regularizadas acima de zero" loading="lazy"/>

</div>
</div>
</div>
</div>

Na Mahalanobis, o ridge põe um teto no peso $1/\lambda_i$ da $\eqref{eq:autovalores-pequenos-1}$: $1/c$. Com variância 0.04 ao longo de $u_2$ e $c = 0.25$, o ponto $(2, -2)$ volta de 14.1 para 5.25 desvios.
{: .ilustracao}
