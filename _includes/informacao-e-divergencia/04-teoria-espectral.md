### Teoria espectral

A amostra de 6 pontos da [seção de uma variável a várias](#de-uma-variável-a-várias), $\pm(2, 1)$, $\pm(1, 2)$ e $\pm(1, -1)$, tem covariância

$$S = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} \label{eq:teoria-espectral-1}$$

Projetada numa direção de comprimento 1, $v = (\cos \theta, \sin \theta)$, a amostra tem variância $v^\top S v = 2 + \sin 2\theta$. A variância vale 2 nos eixos, sobe até 3 em $\theta = 45^\circ$, na direção de $(1, 1)$, e desce até 1 em $\theta = 135^\circ$, na direção de $(1, -1)$. As duas direções extremas são perpendiculares.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Nos eixos de $x$, os 6 pontos têm variâncias 2 e 2 e covariância 1. A elipse de 1 desvio está inclinada, e as setas vermelhas apontam as direções de variância máxima e mínima.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_38a.svg" alt="os 6 pontos nos eixos x1 e x2, com a elipse de 1 desvio inclinada a 45 graus e duas setas vermelhas, raiz de 3 vezes u1 na diagonal (1, 1) e u2 na diagonal (1, -1); título var 2 e 2, cov 1" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Girando os eixos 45°, com $y_1 = (x_1 + x_2)/\sqrt{2}$ e $y_2 = (x_1 - x_2)/\sqrt{2}$, os 6 pontos passam a ter variâncias 3 e 1 e covariância 0. Nos eixos girados, a elipse fica alinhada aos eixos[^script_espectral].

A forma quadrática (_quadratic form_) das [combinações lineares](#média-covariância-e-combinações-lineares), $2 a_1^2 + 2 a_1 a_2 + 2 a_2^2$, vira $3 b_1^2 + b_2^2$ nos eixos girados, sem o termo cruzado: duas direções independentes, cada uma com a sua variância.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_38b.svg" alt="os mesmos pontos nos eixos girados y1 e y2, com a elipse alinhada aos eixos e as setas sobre os eixos; título var 3 e 1, cov 0" loading="lazy"/>

</div>
</div>
</div>
</div>

A pergunta da teoria espectral é se toda matriz simétrica real tem um par de direções assim, e a resposta é sim.

A pergunta nasceu na mecânica, antes das matrizes. Num corpo rígido que gira em torno de um eixo qualquer, o momento angular aponta numa direção diferente da do eixo. [Euler][w_leuler] mostrou, em trabalho lido em 1751 e publicado em 1760, que todo corpo rígido tem três eixos principais, perpendiculares entre si, em que o momento angular fica paralelo ao eixo de rotação. [Lagrange][w_lagrange] viu que esses eixos são as direções que a matriz de inércia só estica, sem girar. Lagrange e Laplace levaram a mesma conta às pequenas oscilações dos planetas, e a estabilidade do sistema solar passou a depender de as raízes de uma equação algébrica serem reais. [Cauchy][w_acauchy] provou em 1829 que elas são reais para toda matriz simétrica e que uma rotação a deixa diagonal. O problema dele era o desta abertura: maximizar $x^\top A x$ com $x^\top x = 1$[^hawkins1975].

[Lord Rayleigh][w_rayleigh], em _The Theory of Sound_ (1877), estimou frequências de vibração com o quociente que leva o nome dele[^rayleigh1877]. [David Hilbert][w_hilbert] chamou os autovalores de _Eigenwerte_ em 1904 e usou _Spektrum_ em 1906, para formas quadráticas em infinitas variáveis[^mactutor_eigen][^hilbert1906]. Uns vinte anos depois, a mecânica quântica mostrou que as linhas espectrais do átomo são autovalores de um operador, e o nome coincidiu por sorte[^wiki_spectral]. John von Neumann estendeu a teoria aos operadores e fez dela a base matemática da mecânica quântica, por volta de 1930[^wiki_spectral].

#### Autovalores, autovetores e a decomposição

A matriz $S$ leva $(1, 1)$ em $(3, 3)$: a mesma direção, esticada 3 vezes. Leva $(1, -1)$ nele mesmo. Leva $(1, 0)$ em $(2, 1)$, e aí a direção muda.
{: .ilustracao}

As direções que a matriz só estica, sem girar, são os autovetores (_eigenvectors_):

$$S u = \lambda u \label{eq:autovalores-1}$$

em que o fator $\lambda$ é o autovalor (_eigenvalue_). O _eigen_ vem do alemão, "próprio". Em $S$, $u_1 = (1, 1)/\sqrt{2}$ tem autovalor 3, e $u_2 = (1, -1)/\sqrt{2}$, autovalor 1. O vetor $(1, 0)$ não é autovetor.

Se $S$ é simétrica e real, todo autovalor é real, e autovetores de autovalores diferentes são perpendiculares. A segunda parte tem prova de uma linha: $\lambda_1 \, u_2^\top u_1 = u_2^\top S u_1 = (S u_2)^\top u_1 = \lambda_2 \, u_2^\top u_1$, e com $\lambda_1 \neq \lambda_2$ sobra $u_2^\top u_1 = 0$. Em $2 \times 2$, os autovalores são as raízes de $\det(S - \lambda I) = 0$. Para $S$ de linhas $(a, b)$ e $(b, c)$, o discriminante dessa equação de grau 2 é $(a - c)^2 + 4 b^2$, que nunca é negativo, e as raízes são sempre reais.

O não exemplo é a rotação de 90°, de linhas $(0, -1)$ e $(1, 0)$, que não é simétrica. Ela gira todo vetor, nenhuma direção fica parada, e os autovalores dela são $i$ e $-i$, complexos.
{: .ilustracao}

Juntando os autovetores nas colunas de uma matriz $U$, ortogonal (colunas de comprimento 1, perpendiculares entre si, de modo que $U^\top U = I$), sai o [teorema espectral][w_espectral] (_spectral theorem_):

$$\boxed{S = U \Lambda U^\top = \sum_i \lambda_i \, u_i u_i^\top} \label{eq:autovalores-2}$$

em que $\Lambda = \operatorname{diag}(\lambda_i)$. Cada $u_i u_i^\top$ é a projeção sobre a reta de $u_i$: aplicada a um vetor, devolve só a componente dele nessa direção. Lida da direita para a esquerda, a fatoração age em três passos: $U^\top$ gira o vetor até os eixos de $S$, $\Lambda$ estica cada eixo, e $U$ gira de volta. Numa covariância, cada autovalor é a variância ao longo do seu autovetor, e a elipse de 1 desvio tem semieixos $\sqrt{\lambda_i}$: $\sqrt{3} = 1.73$ e 1 nos 6 pontos.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

As duas peças de $S$ são $3 u_1 u_1^\top$, de linhas $(1.5, 1.5)$ e $(1.5, 1.5)$, e $u_2 u_2^\top$, de linhas $(0.5, -0.5)$ e $(-0.5, 0.5)$, e a soma dá $S$. Cada peça leva o círculo pontilhado num segmento vermelho, de meio-comprimento 3 ao longo de $u_1$ e 1 ao longo de $u_2$, e a soma leva o círculo na elipse preta. Com $v = (1, 0)$, as peças dão $(1.5, 1.5)$ e $(0.5, -0.5)$, e a soma é $S v = (2, 1)$[^script_multidimensional].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_30.svg" alt="círculo pontilhado cinza de raio 1 e elipse preta inclinada a 45 graus com semieixos 3 e 1; dois segmentos vermelhos, um longo ao longo da diagonal (1, 1) e um curto ao longo da outra diagonal; setas do vetor v igual a (1, 0) em cinza, das peças 3 u1 u1 transposto v e u2 u2 transposto v em vermelho e da soma S v igual a (2, 1) em preto" loading="lazy"/>

</div>
</div>
</div>
</div>

#### O quociente de Rayleigh e o sinal dos autovalores

Projetados em $v = (1, 0)$, os 6 pontos têm a variância de $x_1$, 2. Em $(2, 1)/\sqrt{5}$, têm 2.8. Em $u_1$, têm 3, e nenhuma direção dá mais.
{: .ilustracao}

A variância da projeção numa direção $v$ qualquer é o quociente de Rayleigh (_Rayleigh quotient_):

$$R(v) = \frac{v^\top S v}{v^\top v} \label{eq:rayleigh-1}$$

Escrevendo $v$ na base dos autovetores, com coordenadas $y_i$, ele vira $\sum_i \lambda_i y_i^2 / \sum_i y_i^2$, uma média ponderada dos autovalores com pesos $y_i^2 / \sum_j y_j^2$. Uma média ponderada não passa do maior termo nem fica abaixo do menor: **o máximo de $R$ é o maior autovalor, atingido no autovetor dele, e o mínimo é o menor**. Com $v = (2, 1)$, os pesos são 0.9 e 0.1, e $R = 0.9 \cdot 3 + 0.1 \cdot 1 = 2.8$. É o problema de Cauchy de 1829 e o princípio de Rayleigh de 1877.

O sinal dos autovalores decide a forma da superfície $z = x^\top S x$. Nos eixos principais, $z = \lambda_1 y_1^2 + \lambda_2 y_2^2$, e cada $\lambda$ diz se a superfície sobe ou desce ao longo do seu eixo:

1. com todos os autovalores positivos, a superfície é um paraboloide elíptico, que sobe em toda direção, e a matriz é definida positiva;
2. com autovalores de sinais opostos, é um paraboloide hiperbólico, a sela, que sobe ao longo de um eixo e desce ao longo do outro;
3. com um autovalor zero e os outros positivos, é um cilindro parabólico, plano ao longo do autovetor do zero.

**Uma matriz simétrica é semidefinida positiva se, e só se, todos os autovalores são $\geq 0$.**

Em cada superfície, a curva vermelha é a forma sobre o círculo de raio 1, o quociente de Rayleigh, e os pontos pretos, nos autovetores, são o máximo e o mínimo dela.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com $S$, de autovalores 3 e 1, $z = x^\top S x$ é o paraboloide elíptico.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_29a.svg" alt="superfície tridimensional em cinza, um paraboloide elíptico, z igual a x transposto S x com autovalores 3 e 1; a curva vermelha da forma quadrática sobre o círculo unitário e quatro pontos pretos nos autovetores, onde a curva atinge o máximo e o mínimo" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

O não exemplo das [combinações lineares](#média-covariância-e-combinações-lineares), a matriz de linhas $(1, 2)$ e $(2, 1)$, tem autovalores 3 e $-1$ e os mesmos autovetores: é a sela, que desce ao longo de $(1, -1)$. A variância $-2$ que ela daria a $x_1 - x_2$ é esse autovalor $-1$ vezes $\lVert (1, -1) \rVert^2 = 2$[^script_multidimensional].

O não exemplo da [seção do determinante](#o-determinante-é-um-volume), a covariância de correlação 1 com linhas $(2, 2)$ e $(2, 2)$, tem autovalores 4 e 0: o cilindro parabólico. Ao longo de $(1, -1)$, a variância é zero, e os pontos caem numa reta.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_29b.svg" alt="superfície tridimensional em cinza, uma sela, com autovalores 3 e -1; a curva vermelha da forma quadrática sobre o círculo unitário e quatro pontos pretos nos autovetores, onde a curva atinge o máximo e o mínimo" loading="lazy"/>

</div>
</div>
</div>
</div>

#### Traço, determinante e funções de matriz

A variância total dos 6 pontos, somada nos dois eixos, é $2 + 2 = 4$ nos eixos de $x$ e $3 + 1 = 4$ nos eixos girados. Girar os eixos muda cada variância, mas não a soma.
{: .ilustracao}

O traço, a soma da diagonal, e o determinante não mudam quando se giram os eixos, e na base dos autovetores a matriz é diagonal. Logo

$$\operatorname{Tr} S = \sum_i \lambda_i, \qquad \det S = \prod_i \lambda_i \label{eq:traco-1}$$

Nos 6 pontos, $4 = 3 + 1$ e $3 = 3 \times 1$. O determinante 3 é o $\det \Sigma$ da [seção do determinante](#o-determinante-é-um-volume), o quadrado do fator de área.

Para $A$ simétrica, $A = U \Lambda U^\top$, e uma função de matriz aplica a função a cada autovalor e mantém os autovetores: $f(A) = U \operatorname{diag}(f(\lambda_i)) U^\top$. A raiz quadrada, a inversa, o logaritmo (que exige todo $\lambda_i > 0$) e a exponencial são todas assim.

<div class="ilustracao" markdown="1">

Nos 6 pontos, a inversa é

$$S^{-1} = \tfrac{1}{3} \, u_1 u_1^\top + u_2 u_2^\top \label{eq:traco-2}$$

e dá peso $\tfrac{1}{3}$ à direção de variância 3 e peso 1 à de variância 1. É por isso que, na [distância de Mahalanobis](#padronização-whitening-e-mahalanobis), o ponto $(2, -2)$ ficou mais longe que $(2, 2)$. Nos eixos girados, a Mahalanobis ao quadrado é $y_1^2 / 3 + y_2^2$: $(2, 2)$ tem $y = (2.83, 0)$ e dá $8/3$; $(2, -2)$ tem $y = (0, 2.83)$ e dá 8.

A raiz, $S^{1/2} = \sqrt{3} \, u_1 u_1^\top + u_2 u_2^\top$, tem linhas $(1.366, 0.366)$ e $(0.366, 1.366)$, e o quadrado dela devolve $S$. O logaritmo, $\ln 3 \, u_1 u_1^\top$, tem todas as entradas 0.549, e o traço dele é $\ln 3$.

</div>

O não exemplo é a raiz entrada por entrada, de linhas $(\sqrt{2}, 1)$ e $(1, \sqrt{2})$. O quadrado dela tem linhas $(3, 2.83)$ e $(2.83, 3)$, e não $S$.
{: .ilustracao}

Com o determinante como produto dos autovalores,

$$\boxed{\ln \det A = \sum_i \ln \lambda_i = \operatorname{Tr} \ln A = 2 \sum_i \ln L_{ii}} \label{eq:traco-3}$$

em que $L$ é o fator de Cholesky de $A$ definida positiva. Como $\det A = \det L \det L^\top$ e o determinante de uma triangular é o produto da diagonal, $\det A = \prod_i L_{ii}^2$. A última forma é a usada na prática, porque evita o produto dos autovalores, que transborda ou zera em dimensão alta.

Nos 6 pontos, a diagonal de $L$ é $\sqrt{2}$ e $\sqrt{3/2}$, e $2(\ln \sqrt{2} + \ln \sqrt{3/2}) = \ln 2 + \ln 1.5 = \ln 3$.
{: .ilustracao}

#### A lei de inércia e os autovalores generalizados

Com $C$ de linhas $(1, 1)$ e $(0, 2)$, a troca de coordenadas $x = C w$ leva a forma $x^\top S x$ em $w^\top (C^\top S C) w$. A matriz nova tem linhas $(2, 4)$ e $(4, 14)$ e autovalores 0.79 e 15.21, outros números, mas os dois positivos. A sela de linhas $(1, 2)$ e $(2, 1)$ vira a matriz de linhas $(1, 5)$ e $(5, 13)$, com autovalores $-0.81$ e 14.81: ainda um de cada sinal.
{: .ilustracao}

A [lei de inércia de Sylvester][w_sylvester], de 1852[^sylvester1852], diz que trocar $S$ por $C^\top S C$, com $C$ inversível, muda os autovalores, mas não quantos são positivos, negativos ou nulos. Uma mudança linear de coordenadas estica e entorta o paraboloide, mas não o vira do avesso: paraboloide elíptico continua elíptico, e sela continua sela.

Duas formas quadráticas ao mesmo tempo, como as covariâncias $\Sigma_P$ e $\Sigma_Q$ de duas gaussianas, também se diagonalizam juntas, em dois passos:

1. o _whitening_ de $Q$ transforma o elipsoide dela numa esfera;
2. uma rotação alinha o elipsoide de $P$ aos eixos, e a rotação não estraga a esfera.

Nos eixos finais, $P$ é a esfera de $Q$ esticada por $\sqrt{\lambda_i}$ em cada eixo. Os $\lambda_i$ são os autovalores de $\Sigma_Q^{-1} \Sigma_P$, chamados autovalores generalizados (_generalized eigenvalues_) do par: as razões entre a variância de $P$ e a de $Q$ em cada direção. O maior e o menor são o máximo e o mínimo dessa razão.

Na [KL de gaussianas](#entropia-e-kl-de-gaussianas), $\Sigma_P = S$ e $\Sigma_Q = 2I$. O _whitening_ de $Q$ divide tudo por $\sqrt{2}$, e $P$ vira $S/2$, de linhas $(1, 0.5)$ e $(0.5, 1)$, já com os eixos em $u_1$ e $u_2$. Os autovalores generalizados são 1.5 e 0.5, as razões de variância que deram a KL de 0.144 nat.
{: .ilustracao}

#### Componentes principais

[Karl Pearson][w_kpearson] procurou, em 1901, a reta mais próxima de um conjunto de pontos no plano ou no espaço[^pearson1901], e [Harold Hotelling][w_hotelling] chamou de componentes principais, em 1933, as direções que ela define[^hotelling1933]. A [análise de componentes principais][w_pca] (PCA, _principal component analysis_) procura a direção de comprimento 1, $v$, que maximiza a variância da projeção, $v^\top \Sigma v$. Pelo quociente de Rayleigh, é o autovetor do maior autovalor, e a variância capturada é esse autovalor. A segunda componente maximiza a mesma coisa entre as direções perpendiculares à primeira, e assim por diante.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Nos 6 pontos, a primeira componente é $u_1$, e a variância dela, 3, é 75% da total, 4. A reta vermelha é $u_1$, os pontos vermelhos são as projeções, e os tracejados são as distâncias até a reta.

A soma dos quadrados das distâncias ao centro é $5 + 5 + 5 + 5 + 2 + 2 = 24$. Pelo teorema de Pitágoras, cada quadrado se divide em projeção ao quadrado mais distância à reta ao quadrado: $24 = 18 + 6$. **Maximizar a parte na reta é o mesmo que minimizar a parte fora dela**, e por isso a reta de Pearson e a direção de Hotelling coincidem.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_39a.svg" alt="os 6 pontos pretos, a reta vermelha da primeira componente na diagonal (1, 1), as projeções dos pontos sobre ela em vermelho e segmentos tracejados cinza dos pontos até a reta" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

O não exemplo são os mesmos pontos com $x_1$ medido numa unidade 10 vezes menor. A primeira componente fica a 2.9° do eixo de $x_1$ e captura 99.3% da variância[^script_espectral]. Ela mede a unidade, não a relação entre as variáveis, que continua com correlação 0.5. PCA de variáveis em unidades diferentes se faz na matriz de correlação.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_39b.svg" alt="os mesmos pontos com o eixo horizontal multiplicado por 10, em escala igual nos dois eixos, e a reta vermelha da primeira componente quase horizontal" loading="lazy"/>

</div>
</div>
</div>
</div>
