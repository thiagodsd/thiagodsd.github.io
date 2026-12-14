Um cliente de crédito chega com renda, idade, dívida e score ao mesmo tempo, e uma corrida de táxi, com distância, duração e hora. A observação passa a ser um vetor, e a variância passa a ser uma matriz.

### De uma variável a várias

Esta seção inteira usa a mesma amostra: 6 pontos do plano, cada um com duas medidas, $x_1$ e $x_2$, e média $(0, 0)$:

$$(2, 1), \quad (-2, -1), \quad (1, 2), \quad (-1, -2), \quad (1, -1), \quad (-1, 1) \nonumber$$

Cada objeto da parte unidimensional tem uma versão para vetores. A tabela dá a correspondência e o valor de cada objeto nos 6 pontos, e as subseções constroem as linhas uma a uma.

<br/>

| Uma variável | Várias variáveis | Nos 6 pontos |
|:--|:--|:--|
| média $\mu$ | vetor de médias $\mu$ | $(0, 0)$ |
| variância $\sigma^2$ | matriz de covariância $\Sigma$ | linhas $(2, 1)$ e $(1, 2)$ |
| padronização $(x - \mu)/\sigma$ | _whitening_ $L^{-1}(x - \mu)$ | $(2, 2) \mapsto (1.41, 0.82)$ |
| $(x - \mu)^2 / \sigma^2$ | Mahalanobis ao quadrado | 2.67 em $(2, 2)$ |
| intervalo $\mu \pm \sigma$, com 68% da massa | elipse de 1 desvio, com 39% | área 5.44 |
| fator $\lvert a \rvert$ de $y = a x$ | fator $\lvert \det A \rvert$ de $y = A x$ | $\det L = 1.73$ |
| entropia $\tfrac{1}{2} \ln (2 \pi e \sigma^2)$ | $\tfrac{1}{2} \ln ((2 \pi e)^d \det \Sigma)$ | 3.39 nats |
| razão de variâncias | autovalores de $\Sigma_Q^{-1} \Sigma_P$ | 1.5 e 0.5 |
| correlação | cosseno entre vetores | $0.5 = \cos 60^\circ$ |

<br/>

#### Média, covariância e combinações lineares

Com uma variável, a variância é a média do quadrado do desvio, $\sigma^2 = \mathbb{E}[(x - \mu)^2]$, em que $\mathbb{E}$ é a esperança (_expectation_), a média ponderada pelas probabilidades. O ponto $(2, 1)$ tem dois desvios, e o "quadrado" que guarda os dois e o cruzamento entre eles é o produto externo (_outer product_) do desvio com ele mesmo:

$$\begin{pmatrix} 2 \\ 1 \end{pmatrix} \begin{pmatrix} 2 & 1 \end{pmatrix} = \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix} \label{eq:media-covariancia-1}$$

Na diagonal ficam os quadrados de cada desvio, 4 e 1, e fora dela, o produto dos dois, 2. A média das 6 matrizes, uma por ponto, é a matriz de covariância:

$$\Sigma = \mathbb{E}\big[(x - \mu)(x - \mu)^\top\big] = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} \label{eq:media-covariancia-2}$$

em que $^\top$ é a transposta, que troca linhas por colunas. A entrada $(i, j)$ é a covariância $\operatorname{Cov}(x_i, x_j)$, e a matriz é simétrica, porque o produto de dois desvios não depende da ordem. Nos 6 pontos, cada variável tem variância 2, e as duas têm covariância 1.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Os 6 pontos se espalham ao longo da reta vermelha e se apertam ao longo da tracejada.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_33a.svg" alt="os 6 pontos da amostra no plano, rotulados com as coordenadas, a reta x1 + x2 em vermelho e a reta x1 - x2 tracejada" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A soma $x_1 + x_2$ dos 6 pontos vale 3, $-3$, 3, $-3$, 0 e 0, e a diferença $x_1 - x_2$ vale 1, $-1$, $-1$, 1, 2 e $-2$. As duas têm média zero, e a média dos quadrados dá variância 6 para a soma e 2 para a diferença. Se $x_1$ e $x_2$ não andassem juntas, as duas dariam $2 + 2 = 4$.

**A soma varia mais que 4 e a diferença menos, porque as duas variáveis sobem juntas.** Na soma, os desvios se reforçam; na diferença, se cancelam[^script_amostra6].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_33b.svg" alt="os valores das duas combinações numa régua de -4 a 4: a soma, em vermelho, em -3, 0 e 3, com variância 6; a diferença, em preto, em -2, -1, 1 e 2, com variância 2" loading="lazy"/>

</div>
</div>
</div>
</div>

Uma combinação linear $a^\top x = a_1 x_1 + \dots + a_d x_d$ é de novo uma variável de um número só. O desvio dela é $a^\top (x - \mu)$, o quadrado do desvio é $a^\top (x - \mu)(x - \mu)^\top a$, e a média dá

$$\operatorname{Var}(a^\top x) = a^\top \Sigma a, \qquad \operatorname{Cov}(A x + b) = A \Sigma A^\top \label{eq:media-covariancia-3}$$

em que $A$ é uma matriz com uma combinação por linha e $b$ é um vetor fixo, que desloca os pontos sem mudar os desvios.

Com $a = (1, -1)$, a $\eqref{eq:media-covariancia-3}$ dá $a^\top \Sigma a = 2 - 1 - 1 + 2 = 2$, a variância da diferença, sem passar pelos 6 pontos. Com $a = (1, 1)$, dá $2 + 1 + 1 + 2 = 6$.
{: .ilustracao}

Os três números 2, 2 e 1 são os coeficientes de um polinômio de grau 2 nos pesos, $2 a_1^2 + 2 a_1 a_2 + 2 a_2^2$, uma [forma quadrática][w_fq]. A tabela de coeficientes é antiga. O produto de matrizes nasceu no começo do século XIX, de uma pergunta sobre formas quadráticas: como os coeficientes mudam quando as variáveis mudam. A história tem quatro passos[^mactutor_matrizes]:

1. **cálculo:** o [_Nove Capítulos da Arte Matemática_][w_nove], texto chinês escrito entre 200 e 100 a.C., já resolvia sistemas lineares escrevendo só os coeficientes numa tabela e eliminando linha contra linha. [Carl Friedrich Gauss][w_gauss] usou o mesmo método nas 6 equações da órbita do asteroide [Palas][w_palas], com observações de 1803 a 1809;
2. **troca de variáveis:** nas [_Disquisitiones Arithmeticae_][w_disq], de 1801, Gauss estudou expressões como $a x^2 + 2 b x y + c y^2$ e o que acontece com $a$, $b$ e $c$ quando $x$ e $y$ viram combinações lineares de outras variáveis. Ele dispôs os coeficientes em arranjos retangulares, e a regra dele para compor duas trocas seguidas é o produto de matrizes;
3. **álgebra:** [Gotthold Eisenstein][w_eisenstein], em 1844, chamou cada troca de variáveis por uma letra e multiplicou as letras como números, com uma ressalva: a ordem dos fatores não pode mudar;
4. **objeto:** [Arthur Cayley][w_cayley], em 1858, fez da grade um objeto com soma, produto e inversa, e mostrou que os arranjos das formas quadráticas e os das trocas de variáveis são casos do mesmo conceito[^cayley1858].

A variância das combinações dos 6 pontos é a forma quadrática de Gauss com os pesos $a$ no lugar de $x$ e $y$, e a $\eqref{eq:media-covariancia-3}$, $\operatorname{Cov}(A x + b) = A \Sigma A^\top$, responde à pergunta dele. O tensor veio da mesma pergunta na geometria. [Gregorio Ricci-Curbastro][w_ricci] criou, entre 1887 e 1896, um cálculo para escrever equações que valessem em qualquer sistema de coordenadas, e um [tensor][w_tensor] é um arranjo de números que muda por uma regra fixa quando as coordenadas mudam. O artigo dele com [Tullio Levi-Civita][w_levicivita], de 1900, divulgou o método[^ricci1900]. A covariância é um tensor de ordem 2: a $A \Sigma A^\top$ é a regra dela.

Uma variância nunca é negativa, então $a^\top \Sigma a \geq 0$ para todo $a$. Uma matriz simétrica com essa propriedade é semidefinida positiva (_positive semidefinite_, PSD); com $a^\top \Sigma a > 0$ para todo $a \neq 0$, é definida positiva. Toda covariância é PSD.

O não exemplo é a matriz de linhas $(1, 2)$ e $(2, 1)$. Ela é simétrica e tem variâncias positivas na diagonal, mas daria à diferença $x_1 - x_2$ a variância $1 - 2 - 2 + 1 = -2$, e nenhum conjunto de pontos tem essa covariância. Na [teoria espectral](#teoria-espectral), ela é a sela.
{: .ilustracao}

#### Padronização, whitening e Mahalanobis

Os pontos $(2, 2)$ e $(2, -2)$ estão à mesma distância euclidiana do centro, $\sqrt{8} = 2.83$. O primeiro fica na direção em que os 6 pontos se espalham, e o segundo, na direção em que eles se apertam. Uma distância que leve a forma da amostra em conta precisa pôr o segundo mais longe.

Padronizar cada variável não basta, e esse é o não exemplo. Dividir $x_1$ e $x_2$ pelo desvio $\sqrt{2}$ deixa os dois pontos a 2.00 desvios, porque cada variável sozinha não vê a covariância.
{: .ilustracao}

Com uma variável, $z = (x - \mu)/\sigma$ tem média 0 e variância 1. Com um vetor, dividir por $\sigma$ vira multiplicar pela inversa de uma "raiz" de $\Sigma$: uma matriz $L$ com $L L^\top = \Sigma$. Pela $\eqref{eq:media-covariancia-3}$, $z = L^{-1}(x - \mu)$ tem covariância $L^{-1} \Sigma L^{-\top} = I$, a identidade, ou seja, variáveis sem correlação e de variância 1. A operação é o _whitening_.

A escolha mais barata de $L$ é o fator da [decomposição de Cholesky][w_cholesky], triangular inferior (zeros acima da diagonal). [André-Louis Cholesky][w_alcholesky], oficial de artilharia e geodesista francês, criou a fatoração para resolver à mão as equações de mínimos quadrados dos levantamentos de terreno, com menos contas que a eliminação de Gauss. Ele morreu em combate em 1918, e o comandante Benoît publicou o método em 1924[^benoit1924]. Há infinitas outras raízes, e cada uma dá um _whitening_ diferente, todos com covariância $I$[^kessy2018].

<div class="ilustracao" markdown="1">

Nos 6 pontos, o fator de Cholesky é

$$L = \begin{pmatrix} \sqrt{2} & 0 \\ 1/\sqrt{2} & \sqrt{3/2} \end{pmatrix} = \begin{pmatrix} 1.41 & 0 \\ 0.71 & 1.22 \end{pmatrix} \label{eq:whitening-1}$$

A primeira linha de $L L^\top$ é $(2, 1)$, e a segunda é $(1, \tfrac{1}{2} + \tfrac{3}{2}) = (1, 2)$: a $\Sigma$ dos 6 pontos.

</div>

Depois do _whitening_, a distância euclidiana ao centro é a [distância de Mahalanobis][w_mahal]:

$$\lVert z \rVert^2 = (x - \mu)^\top L^{-\top} L^{-1} (x - \mu) = (x - \mu)^\top \Sigma^{-1} (x - \mu) \label{eq:whitening-2}$$

o análogo de $(x - \mu)^2 / \sigma^2$. [Prasanta Chandra Mahalanobis][w_pcmahal], fundador do Instituto Indiano de Estatística, a propôs nos anos 1930 para comparar medidas antropométricas de populações da Índia, numa forma que não depende das unidades de cada medida; a versão geral é de 1936[^mahalanobis1936].

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A inversa da $\Sigma$ dos 6 pontos tem linhas $(2, -1)/3$ e $(-1, 2)/3$. No ponto $(2, 2)$, a $\eqref{eq:whitening-2}$ dá $(8 - 8 + 8)/3 = 2.67$, e a distância é 1.63 desvio. No ponto $(2, -2)$, dá $(8 + 8 + 8)/3 = 8$, e a distância é 2.83 desvios.

Antes de $L^{-1}$, os dois pontos vermelhos estão no mesmo círculo pontilhado, e a elipse preta passa pelos 6 pontos.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_34a.svg" alt="os 6 pontos pretos da amostra sobre uma elipse inclinada, e dois pontos vermelhos em (2, 2) e (2, -2), rotulados 1.63 e 2.83, sobre o mesmo círculo pontilhado de raio 2.83" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Depois de $L^{-1}$, a amostra fica redonda e os dois pontos vermelhos se separam. **Os 6 pontos caem todos a 1.41 desvio do centro**, embora a distância euclidiana deles seja 2.24 ou 1.41: a elipse que passava pelos 6 vira um círculo[^script_amostra6].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_34b.svg" alt="depois de L inverso, os 6 pontos sobre um círculo de raio 1.41, o ponto 1.63 logo fora dele e o ponto 2.83 longe, embaixo" loading="lazy"/>

</div>
</div>
</div>
</div>

#### A gaussiana em várias dimensões

A densidade de várias variáveis sai da de uma em três passos[^deisenroth2020]:

1. a gaussiana padronizada de uma variável tem densidade $(2 \pi)^{-1/2} e^{-z^2/2}$;
2. com $d$ cópias independentes, a densidade conjunta é o produto, $(2 \pi)^{-d/2} e^{-\lVert z \rVert^2 / 2}$, e as curvas de nível são esferas, porque só $\lVert z \rVert$ aparece;
3. fazendo $x = \mu + L z$, a $\eqref{eq:whitening-2}$ troca $\lVert z \rVert^2$ pela Mahalanobis, e a mudança de variável divide a densidade por $\lvert \det L \rvert = \sqrt{\det \Sigma}$, o fator de volume da próxima subseção.

Juntando:

$$\boxed{p(x) = \frac{1}{(2 \pi)^{d/2} \sqrt{\det \Sigma}} \exp\left( -\tfrac{1}{2} (x - \mu)^\top \Sigma^{-1} (x - \mu) \right)} \label{eq:gaussiana-1}$$

Com $d = 1$ e $\Sigma = \sigma^2$, é a gaussiana de sempre. As esferas de $z$ viram elipsoides em $x$, com eixos nas direções que a [teoria espectral](#teoria-espectral) encontra.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Na gaussiana de uma variável, o intervalo $\mu \pm \sigma$ guarda 68.3% da massa.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_35a.svg" alt="a densidade gaussiana de uma variável com a faixa de mu menos sigma a mu mais sigma em vermelho, 68.3 por cento" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Na gaussiana com a $\Sigma$ dos 6 pontos, $\det \Sigma = 3$, e o pico vale $1/(2 \pi \sqrt{3}) = 0.092$. Os dois pontos de teste estão à mesma distância euclidiana do centro, mas a densidade em $(2, 2)$ é 0.024 e em $(2, -2)$ é 0.0017. A razão é $e^{(8 - 8/3)/2} = 14.4$: **o ponto na direção em que a amostra se espalha é 14 vezes mais provável que o outro**.

A elipse de 1 desvio está em vermelho, e a de 2 desvios, em cinza, no chão e na altura em que cortam a superfície da densidade[^script_amostra6].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_35b.svg" alt="a densidade de duas variáveis dos 6 pontos como superfície em tons de cinza, alongada na diagonal, com a elipse de 1 desvio em vermelho e a de 2 desvios em cinza escuro, desenhadas no chão e sobre a superfície" loading="lazy"/>

</div>
</div>
</div>
</div>

#### O determinante é um volume

As duas covariâncias desta subseção têm as mesmas variâncias, 2 e 2, e correlações 0.5 e 0.95. O fator $L$ de cada uma leva o quadrado cinza, de lado 1, no paralelogramo vermelho, e o círculo pontilhado, de raio 1, na elipse de 1 desvio.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com correlação 0.5, a dos 6 pontos, $L$ é triangular, e o determinante é o produto da diagonal: $\sqrt{2} \cdot \sqrt{3/2} = \sqrt{3} = 1.73$. A área do paralelogramo é 1.73, e a da elipse, $1.73 \pi = 5.44$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_36a.svg" alt="o quadrado unitário cinza, o paralelogramo vermelho em que L o transforma e o círculo unitário pontilhado com a elipse vermelha em que L o transforma; correlação 0.5 e det L igual a 1.73, paralelogramo e elipse largos" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com correlação 0.95, as duas áreas caem para 0.62 e 1.96[^script_amostra6]. **Quanto mais correlacionadas as variáveis, menor o volume que a amostra ocupa.**

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_36b.svg" alt="o quadrado unitário cinza, o paralelogramo vermelho em que L o transforma e o círculo unitário pontilhado com a elipse vermelha em que L o transforma; correlação 0.95 e det L igual a 0.62, paralelogramo e elipse finos ao longo da diagonal" loading="lazy"/>

</div>
</div>
</div>
</div>

Com uma variável, $y = a x$ estica comprimentos pelo fator $\lvert a \rvert$. Com vetores, $y = A x$ leva o cubo de lado 1 num paralelepípedo, e o volume dele é $\lvert \det A \rvert$: o determinante de uma matriz quadrada é o volume, com sinal, do paralelepípedo formado pelas colunas dela[^deisenroth2020]. Por isso a densidade da $\eqref{eq:gaussiana-1}$ é dividida por $\sqrt{\det \Sigma} = \det L$: a probabilidade se conserva, e se os volumes crescem por esse fator, a densidade cai pelo mesmo fator. O mesmo $\lvert \det A \rvert$ é o $\lvert \det J_g \rvert$ da mudança de variável em [variáveis contínuas](#variáveis-contínuas), com $g(x) = A x$.

Nos 6 pontos, $\det \Sigma = 2 \cdot 2 - 1 \cdot 1 = 3$, o quadrado de $\det L = 1.73$.
{: .ilustracao}

O não exemplo é a correlação 1. Com variâncias 2 e covariância 2, $\det \Sigma = 4 - 4 = 0$, todos os pontos caem numa reta, e a $\eqref{eq:gaussiana-1}$ divide por zero. Pontos sobre uma reta ocupam área zero e não têm densidade no plano.
{: .ilustracao}

#### Muitas dimensões

Na gaussiana dos 6 pontos, a elipse de 1 desvio guarda $1 - e^{-1/2} = 39\%$ da massa, e não os 68% do intervalo $\mu \pm \sigma$ de uma variável.

A massa dentro do elipsoide de $k$ desvios é a probabilidade de $\lVert z \rVert^2 \leq k^2$. A soma de $d$ quadrados de gaussianas padronizadas independentes segue a qui-quadrado com $d$ graus de liberdade (_chi-squared_), e a massa muda com a dimensão:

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

**A regra 68-95-99.7 só vale em uma dimensão.** Com 10 variáveis, o elipsoide de 3 desvios guarda 47% da massa. O comprimento típico de $z$ é $\sqrt{d}$, e, em muitas dimensões, quase todo ponto sorteado da gaussiana fica a uma distância perto de $\sqrt{d}$ do centro, longe do centro, onde a densidade é máxima[^bishop_casca].

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A massa dentro do elipsoide de 1 desvio, em vermelho, cai de 0.68 a quase zero antes de $d = 10$. As de 2 e 3 desvios caem mais devagar.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_37a.svg" alt="três curvas da massa de probabilidade contra a dimensão d de 1 a 30: dentro de 1 desvio, em vermelho, cai de 0.68 a quase zero antes de d igual a 10; dentro de 2 desvios, preta, e de 3 desvios, cinza tracejada, caem mais devagar" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com $d = 2$, a distância ao centro mais comum é 1. Com $d = 100$, a média é 9.97, e 95% dos pontos ficam entre 8.62 e 11.38. A chance de um ponto cair a 3 desvios do centro, ou menos, é $1.8 \times 10^{-34}$[^script_amostra6].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_37b.svg" alt="a densidade da distância ao centro, em preto para d igual a 2, com pico em 1, e em vermelho para d igual a 100, um pico estreito em torno de 10" loading="lazy"/>

</div>
</div>
</div>
</div>

Num modelo de crédito com 100 variáveis, quase nenhum cliente está perto da média em todas ao mesmo tempo.
{: .ilustracao}

#### Entropia e KL de gaussianas

Seja $P$ a gaussiana com a $\Sigma$ dos 6 pontos, e $Q$ uma gaussiana de mesmas variâncias, 2 e 2, sem correlação. A elipse de 1 desvio de $Q$ é um círculo de raio $\sqrt{2}$, com área $2 \pi = 6.28$, e a de $P$ tem área 5.44.

A entropia diferencial da gaussiana em $d$ dimensões, das [variáveis contínuas](#variáveis-contínuas), é $\tfrac{1}{2} \ln ((2 \pi e)^d \det \Sigma)$: a variância de uma variável vira o determinante, o volume que a amostra ocupa. $P$ tem 3.387 nats, e $Q$, 3.531. A diferença é $\tfrac{1}{2} \ln (4/3) = 0.144$ nat, e é a incerteza que a correlação tira.
{: .ilustracao}

A KL também se decompõe por direção. Ao longo de $x_1 + x_2$, $P$ tem variância 6, e $Q$ prevê 4: razão 1.5. Ao longo de $x_1 - x_2$, 2 contra 4: razão 0.5. Com médias iguais, a [KL entre gaussianas de uma variável](#variáveis-contínuas) com razão de variâncias $\lambda = \sigma_P^2 / \sigma_Q^2$ vale $\tfrac{1}{2}(\lambda - \ln \lambda - 1)$, e cada direção paga a sua:

$$D_{KL}(P \Vert Q) = \frac{1}{2} \sum_{i=1}^{d} (\lambda_i - \ln \lambda_i - 1) \label{eq:entropia-gaussianas-1}$$

em que os $\lambda_i$ são os autovalores de $\Sigma_Q^{-1} \Sigma_P$, as razões de variância nas direções em que as duas covariâncias se separam; a [teoria espectral](#teoria-espectral) mostra por que essas direções existem.

Nos 6 pontos, $\Sigma_Q^{-1} \Sigma_P = \Sigma / 2$, com autovalores 1.5 e 0.5. As parcelas valem 0.047 e 0.097, e a KL, 0.144 nat, o mesmo número da diferença de entropias. $Q$ é o produto das marginais de $P$, e a KL entre a conjunta e o produto das marginais é a [informação mútua](#divergência-kl-e-informação-mútua) entre $x_1$ e $x_2$. Na gaussiana, ela só depende da correlação: $-\tfrac{1}{2} \ln (1 - 0.5^2) = 0.144$ nat.
{: .ilustracao}

Com médias diferentes, entra mais uma parcela: o deslocamento $\delta = \mu_P - \mu_Q$ medido na régua de $Q$, $\tfrac{1}{2} \delta^\top \Sigma_Q^{-1} \delta$, metade da Mahalanobis ao quadrado. A fórmula completa está na [KL entre gaussianas](#a-kl-entre-gaussianas).

#### Correlação é cosseno

Os 6 valores de $x_1$ formam um vetor de $\mathbb{R}^6$, $(2, -2, 1, -1, 1, -1)$, e os de $x_2$, outro, $(1, -1, 2, -2, -1, 1)$. O produto escalar dos dois é $2 + 2 + 2 + 2 - 1 - 1 = 6$, e cada um tem comprimento $\sqrt{12}$. O cosseno do ângulo entre eles é $6 / 12 = 0.5$, e o ângulo, 60°.
{: .ilustracao}

Centrando e padronizando cada variável, as $n$ observações dela formam um vetor $\tilde{x}$ de $\mathbb{R}^n$, e a [correlação de Pearson][w_pearson] entre duas variáveis é o cosseno do ângulo $\theta$ entre os dois vetores:

$$\rho = \cos \theta = \frac{\tilde{x}_1 \cdot \tilde{x}_2}{\lVert \tilde{x}_1 \rVert \, \lVert \tilde{x}_2 \rVert} \label{eq:correlacao-1}$$

Correlação 1 é ângulo zero; correlação zero, ângulo reto; $-1$, sentidos opostos.

O cosseno só mede alinhamento, e o primeiro não exemplo é a parábola. Com $x$ em $-1$, 0 e 1 e $y = x^2$, o vetor centrado de $y$ é $(1/3, -2/3, 1/3)$, e o produto com $(-1, 0, 1)$ dá zero: ângulo reto, correlação zero. Mesmo assim, $y$ é função de $x$. Correlação zero não é independência.
{: .ilustracao}

A matriz de correlação é a tabela desses cossenos, uma [matriz de Gram][w_gram], e por isso é PSD.

O segundo não exemplo é uma tabela de "correlações" que nenhum conjunto de vetores realiza. Três variáveis com correlação 0.9 entre a primeira e cada uma das outras pedem ângulos de 25.8° entre elas. A segunda e a terceira, então, estão a no máximo $25.8^\circ + 25.8^\circ = 51.7^\circ$ uma da outra, e uma correlação de $-0.9$ entre elas pediria 154.2°. A tabela tem um autovalor negativo, $-0.8$, e não é PSD.
{: .ilustracao}
