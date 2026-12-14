### Entropia relativa quântica

<div class="ilustracao" markdown="1">

Os 6 pontos da [seção de uma variável a várias](#de-uma-variável-a-várias) têm covariância $S$ de traço 4, a variância total. Pela [teoria espectral](#autovalores-autovetores-e-a-decomposição), 3 dessas 4 unidades ficam ao longo de $u_1 = (1, 1)/\sqrt{2}$, e 1 ao longo de $u_2 = (1, -1)/\sqrt{2}$. Dividir $S$ pelo traço dá as frações:

$$\begin{aligned} \rho = \frac{S}{4} &= \begin{pmatrix} 0.5 & 0.25 \\ 0.25 & 0.5 \end{pmatrix} \\ &= 0.75 \, u_1 u_1^\top + 0.25 \, u_2 u_2^\top \end{aligned} \label{eq:entropia-relativa-quantica-1}$$

Deslocar os 6 pontos ou multiplicá-los por 2 não muda $\rho$. Girá-los muda.

</div>

A [KL entre gaussianas](#a-kl-entre-gaussianas) mede três diferenças de uma vez: a da média, a da escala e a da forma. Às vezes só a forma interessa, isto é, se os eixos principais e a fração da variância em cada eixo mudaram. A pergunta desta seção é como comparar duas matrizes como $\rho$.

Em 1927, [John von Neumann][w_vonneumann_p] queria uma mecânica estatística quântica, em que o estado de um sistema só se conhece com probabilidades: o sistema está no estado $u_i$ com probabilidade $p_i$. Ele descreveu essa mistura pela matriz $\rho = \sum_i p_i \, u_i u_i^\top$, a [matriz densidade][w_matdens], e definiu a entropia dela por analogia com uma mistura de gases ideais[^wiki_vn_entropia].

Uma matriz densidade é simétrica, semidefinida positiva e de traço 1. Toda covariância dividida pelo traço cumpre as três condições, e os autovalores dela são números $\geq 0$ que somam 1: uma distribuição de probabilidade sobre direções perpendiculares[^carlen2010]. **A matriz $\rho$ dos 6 pontos é a mistura de $u_1$ com peso 0.75 e $u_2$ com peso 0.25.**

#### A entropia de von Neumann é a de Shannon dos autovalores

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Os 6 pontos, a elipse de 1 desvio e as setas vermelhas nas direções $u_1$ e $u_2$, com os pesos de $\rho$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_55a.svg" alt="os 6 pontos pretos, a elipse de 1 desvio inclinada a 45 graus e duas setas vermelhas, a longa na diagonal (1, 1) com p1 igual a 0.75 e a curta na diagonal (1, -1) com p2 igual a 0.25" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em vermelho, os autovalores de $\rho$, $(0.75, 0.25)$, e em cinza a diagonal de $\rho$, $(0.5, 0.5)$, a fração da variância total em cada variável[^script_entropia_relativa_quantica].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_55b.svg" alt="barras dos autovalores 0.75 e 0.25 em vermelho, com H de rho igual a 0.562, ao lado das barras da diagonal 0.5 e 0.5 em cinza, com 0.693" loading="lazy"/>

</div>
</div>
</div>
</div>

Como na [teoria espectral](#traço-determinante-e-funções-de-matriz), uma função de matriz age nos autovalores e mantém os autovetores. O logaritmo de $\rho$ tem autovalores $\ln p_i$, o produto $\rho \ln \rho$ tem autovalores $p_i \ln p_i$, e o traço soma esses números. A [entropia de von Neumann][w_vonneumann] é

$$H(\rho) = -\operatorname{Tr} \rho \ln \rho = -\sum_i p_i \ln p_i \label{eq:entropia-relativa-quantica-2}$$

a entropia de Shannon dos autovalores. Na física ela se escreve $S(\rho)$; aqui fica $H$, porque $S$ é a covariância dos 6 pontos.

Nos 6 pontos, $\ln \rho =$ $\ln 0.75 \, u_1 u_1^\top + \ln 0.25 \, u_2 u_2^\top$ tem linhas $(-0.837, 0.549)$ e $(0.549, -0.837)$, e $H(\rho) =$ $-(0.75 \ln 0.75 + 0.25 \ln 0.25) = 0.562$ nat.
{: .ilustracao}

O não exemplo é a entropia de Shannon da diagonal. A diagonal $(0.5, 0.5)$ diz que cada variável tem metade da variância total, e a entropia dela é $\ln 2 = 0.693$ nat. Girar os eixos muda a diagonal e mantém os autovalores: **a diagonal depende de quais variáveis foram medidas, e os autovalores, só da forma da elipse**.
{: .ilustracao}

#### A entropia relativa mistura as KL dos autovalores

Seja $\sigma$ a matriz densidade de uma amostra com as variâncias dos 6 pontos, 2 e 2, e correlação zero, a $Q$ da [KL de gaussianas](#entropia-e-kl-de-gaussianas): $\sigma = 2I/4 = I/2$. Na base $u_1, u_2$, a comparação é entre os pesos $(0.75, 0.25)$ e $(0.5, 0.5)$.
{: .ilustracao}

Na [parte unidimensional](#divergência-kl-e-informação-mútua), a KL é a surpresa média com o modelo errado menos a surpresa média com o modelo certo. Com matrizes, a média ponderada vira o traço do produto com $\rho$: a surpresa média com o modelo certo é $H(\rho) = -\operatorname{Tr} \rho \ln \rho$, e com o modelo $\sigma$ é $-\operatorname{Tr} \rho \ln \sigma$. A diferença é a [entropia relativa quântica][w_entrelq] (_quantum relative entropy_):

$$D(\rho \Vert \sigma) = \operatorname{Tr}\left[ \rho (\ln \rho - \ln \sigma) \right] \label{eq:entropia-relativa-quantica-3}$$

Hisaharu Umegaki a definiu em 1962, num artigo sobre entropia e informação em álgebras de operadores[^umegaki1962][^vedral2002].

Nos 6 pontos, $\ln \sigma = -\ln 2 \, I$, e $-\operatorname{Tr} \rho \ln \sigma = \ln 2 = 0.693$. Com $H(\rho) = 0.562$, $D(\rho \Vert \sigma) = 0.131$ nat, a KL entre $(0.75, 0.25)$ e $(0.5, 0.5)$. A KL entre as gaussianas $P$ e $Q$ dos mesmos pontos deu 0.144 nat. A direção inversa, $D(\sigma \Vert \rho)$, dá 0.144 nat: como a KL, a entropia relativa não é simétrica. Os dois números coincidem por uma identidade: com $Q$ de variâncias iguais e o mesmo traço de $P$, a KL entre as gaussianas é $(d/2) \, D(I/d \Vert \rho)$, e em duas dimensões o fator $d/2$ vale 1. Em três, com autovalores $(0.5, 0.3, 0.2)$, a entropia relativa $D(I/3 \Vert \rho)$ dá 0.0702, e a KL, 0.1054, 1.5 vez maior.
{: .ilustracao}

Quando $\sigma$ não tem os autovetores de $\rho$, o traço passa a depender dos ângulos entre eles. Com $\rho = \sum_i p_i \, u_i u_i^\top$ e $\sigma = \sum_j q_j \, v_j v_j^\top$, o logaritmo é $\ln \sigma = \sum_j \ln q_j \, v_j v_j^\top$, e cada traço $\operatorname{Tr}(u_i u_i^\top v_j v_j^\top)$ vale $(u_i^\top v_j)^2$, o quadrado do cosseno do ângulo entre $u_i$ e $v_j$. Juntando:

$$\begin{aligned} D(\rho \Vert \sigma) &= \sum_i p_i \ln p_i - \sum_{i, j} W_{ij} \, p_i \ln q_j \\ W_{ij} &= (u_i^\top v_j)^2 \end{aligned} \label{eq:entropia-relativa-quantica-4}$$

Como $u_i$ tem comprimento 1 e os $v_j$ são perpendiculares entre si, a soma de $W_{ij}$ em $j$ é $\lVert u_i \rVert^2 = 1$, pelo teorema de Pitágoras, e o mesmo vale nas colunas. Uma matriz de entradas $\geq 0$ com linhas e colunas que somam 1 é [duplamente estocástica][w_dupla].

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Seja $\sigma_\theta$ a matriz densidade dos 6 pontos girados de $\theta$: os mesmos pesos, 0.75 e 0.25, e os autovetores girados de $\theta$. O ângulo entre $u_i$ e $v_j$ é $\theta$ ou $90^\circ - \theta$, e

$$W = \begin{pmatrix} \cos^2 \theta & \sin^2 \theta \\ \sin^2 \theta & \cos^2 \theta \end{pmatrix} \label{eq:entropia-relativa-quantica-5}$$

Com $p = q = (0.75, 0.25)$, a $\eqref{eq:entropia-relativa-quantica-4}$ dá

$$\begin{aligned} D(\rho \Vert \sigma_\theta) &= \sin^2 \theta \, (0.75 - 0.25) \ln \tfrac{0.75}{0.25} \\ &= 0.5 \ln 3 \, \sin^2 \theta \\ &= 0.549 \sin^2 \theta \text{ nat} \end{aligned} \label{eq:entropia-relativa-quantica-6}$$

Com $\theta = 45^\circ$, os 6 pontos girados têm variâncias 1 e 3 e covariância zero, $W$ tem todas as entradas 0.5, e $D = 0.275$. Com $\theta = 90^\circ$, os eixos trocam de lugar, $\sigma$ é a dos 6 pontos refletidos, de correlação $-0.5$, e $D = 0.549$ é a KL entre $(0.75, 0.25)$ e $(0.25, 0.75)$. Em cinza, a KL entre as gaussianas, que chega a 0.667[^script_entropia_relativa_quantica].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_57.svg" alt="curva vermelha da entropia relativa contra o giro theta, de 0 em 0 grau a 0.549 em 90 graus, com pontos pretos em 45 graus, 0.275, e em 90 graus, 0.549; acima dela, a curva cinza tracejada da KL entre as gaussianas, que chega a 0.667" loading="lazy"/>

</div>
</div>
</div>
</div>

Da $\eqref{eq:entropia-relativa-quantica-4}$ saem quatro propriedades:

1. **desigualdade de Klein:** $D(\rho \Vert \sigma) \geq 0$, com zero só em $\rho = \sigma$;
2. se $\rho$ e $\sigma$ comutam ($\rho \sigma = \sigma \rho$, o mesmo que ter os mesmos autovetores), $W$ é a identidade, com os autovetores pareados, e $D$ é a KL entre os autovalores; a $\sigma = I/2$ e a girada de 90° são esse caso;
3. $D(\rho \Vert \sigma) = \infty$ se $\sigma$ tem uma direção de variância zero em que $\rho$ põe peso, como na KL entre gaussianas;
4. girar as duas matrizes juntas não muda nada: $D(R \rho R^\top \Vert R \sigma R^\top) = D(\rho \Vert \sigma)$ para toda rotação $R$.

A primeira sai da $\eqref{eq:entropia-relativa-quantica-4}$ em duas desigualdades. O logaritmo é côncavo, então a média ponderada dos logaritmos fica abaixo do logaritmo da média: $\sum_j W_{ij} \ln q_j \leq \ln r_i$, com $r_i = \sum_j W_{ij} q_j$. Como as colunas de $W$ somam 1, os $r_i$ somam 1 e formam uma distribuição. Logo

$$D(\rho \Vert \sigma) \geq \sum_i p_i \ln \frac{p_i}{r_i} = D_{KL}(p \Vert r) \geq 0 \label{eq:entropia-relativa-quantica-7}$$

e a última desigualdade é a de Gibbs, da [parte unidimensional](#divergência-kl-e-informação-mútua).

Com $\theta = 45^\circ$, $r = (0.5, 0.5)$, e a cota dá $D_{KL}(p \Vert r) = 0.131$, abaixo dos 0.275 da conta exata.
{: .ilustracao}

O não exemplo da terceira é a covariância de correlação 1, de linhas $(2, 2)$ e $(2, 2)$, o cilindro parabólico da [teoria espectral](#o-quociente-de-rayleigh-e-o-sinal-dos-autovalores). A matriz densidade dela tem autovalores 1 e 0, e o autovetor do zero é $u_2$, em que $\rho$ põe peso 0.25. O termo $-0.25 \ln 0$ faz $D = \infty$.
{: .ilustracao}

#### A entropia relativa só vê a forma

Os 6 pontos mudam de seis jeitos, um por figura. Cada figura desenha, em vermelho, a elipse da matriz densidade do conjunto mudado, com semieixos $\sqrt{q_j}$, sobre a dos 6 pontos, pontilhada. O título de cada uma dá $D(\rho \Vert \sigma)$ e a KL entre as gaussianas, $D_{KL}$.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Deslocar os 6 pontos em $(2, 2)$ deixa a matriz densidade igual, e a elipse vermelha cobre a pontilhada: $D = 0$ e $D_{KL} = 1.33$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_56a.svg" alt="elipse pontilhada cinza dos 6 pontos coberta pela elipse vermelha igual do conjunto deslocado; D igual a 0 e KL 1.33" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Multiplicar os 6 pontos por 2 também deixa a matriz densidade igual: $D = 0$ e $D_{KL} = 0.64$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_56b.svg" alt="elipse pontilhada cinza dos 6 pontos coberta pela elipse vermelha igual do conjunto vezes 2; D igual a 0 e KL 0.64" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Girar os 6 pontos de 90° põe a elipse vermelha perpendicular à pontilhada: $D = 0.55$ e $D_{KL} = 0.67$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_56c.svg" alt="elipse pontilhada cinza dos 6 pontos e a elipse vermelha do conjunto girado 90 graus, perpendicular a ela; D 0.55 e KL 0.67" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Tirar a correlação, com as variâncias 2 e 2, faz da elipse vermelha um círculo: $D = 0.13$ e $D_{KL} = 0.14$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_56d.svg" alt="elipse pontilhada cinza dos 6 pontos e um círculo vermelho do conjunto sem correlação; D 0.13 e KL 0.14" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Multiplicar $x_1$ por 10 deixa a elipse vermelha fina e quase horizontal: $D = 1.77$ e $D_{KL} = 1.94$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_56e.svg" alt="elipse pontilhada cinza dos 6 pontos e a elipse vermelha do conjunto com x1 vezes 10, fina e quase horizontal; D 1.77 e KL 1.94" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Na correlação 1, a elipse vira um segmento, e as duas medidas vão a infinito: $D = D_{KL} = \infty$[^script_entropia_relativa_quantica].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_56f.svg" alt="elipse pontilhada cinza dos 6 pontos e um segmento vermelho na diagonal, do conjunto de correlação 1; D e KL infinitos" loading="lazy"/>

</div>
</div>
</div>
</div>

A fatoração $\Sigma = (\operatorname{Tr} \Sigma) \, \rho$ separa um número, a variância total, de uma forma: os eixos principais e a fração da variância em cada eixo. **A entropia relativa só vê a forma**, e por isso ignora:

1. a média, que não entra na covariância;
2. a escala: $\rho(c \Sigma) = \rho(\Sigma)$ para todo $c > 0$, e a variância total some na divisão;
3. tudo além do segundo momento: duas distribuições com a mesma covariância têm a mesma $\rho$.

O não exemplo é mudar a unidade de uma variável só. Medir $x_1$ numa unidade 10 vezes menor, como no não exemplo dos [componentes principais](#componentes-principais), multiplica a primeira linha e a primeira coluna de $S$ por 10, e a covariância passa a ter linhas $(200, 10)$ e $(10, 2)$. A matriz densidade nova tem autovalores 0.993 e 0.007 e o eixo maior a 2.9° de $x_1$, e $D = 1.77$ nat, embora a correlação continue 0.5.
{: .ilustracao}

Como a soma da diagonal é o traço, a matriz $M = \rho (\ln \rho - \ln \sigma)$ reparte $D(\rho \Vert \sigma)$ em parcelas $M_{jj}$, uma por variável. As parcelas dependem da base: girar as variáveis troca a diagonal e mantém o traço.

Com $\sigma = I/2$, as parcelas nos eixos $x_1$ e $x_2$ são 0.065 e 0.065. Nos eixos $u_1$ e $u_2$, são $0.75 \ln 1.5 = 0.304$ e $0.25 \ln 0.5 = -0.173$. As duas somam 0.131.
{: .ilustracao}

Uma parcela pode ser negativa, e o logaritmo de matriz mistura as variáveis: cada $M_{jj}$ carrega as correlações da variável $j$ com as outras, e por isso não se lê como a contribuição da variável $j$ sozinha.
