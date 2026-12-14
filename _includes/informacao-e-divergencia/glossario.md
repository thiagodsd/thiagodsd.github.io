<p class="topico">Termos</p>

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
| característica de Euler | _Euler characteristic_ | $\chi$ é a soma alternada do número de simplexos de cada dimensão: vértices menos arestas mais triângulos, e assim por diante. Num poliedro convexo, $V - A + F = 2$. Também é $\beta_0 - \beta_1 + \beta_2 - \dots$, pelos números de Betti. |
| cardinalidade $\lvert \mathcal{A}_X \rvert$ | _cardinality_ | É o número de elementos do conjunto; para um dado, 6. |
| carteira de ações | _stock portfolio_ | É um conjunto de ações com pesos; o risco dela é $w^\top \Sigma w$, uma forma quadrática da covariância dos retornos. |
| caudas | _tails_ | As caudas são as regiões extremas da distribuição, com valores raros; num score de média 600 e desvio 50, abaixo de 450 ou acima de 750. |
| clique, complexo de cliques | _clique, clique complex_ | Uma clique é um conjunto de vértices de um grafo ligados dois a dois. O complexo de cliques tem um simplexo para cada clique. |
| código binário, código de Huffman | _binary code, Huffman code_ | Um código binário troca cada resultado por uma sequência de 0 e 1. O de Huffman (1952) é o código de prefixo de menor comprimento médio. No dado viciado, gasta 2.20 bits por jogada, contra a entropia de 2.16. |
| coeficiente binomial e fatorial | _binomial coefficient, factorial_ | $N! = 1 \cdot 2 \cdots N$, e o coeficiente conta de quantas ordens $n_B$ pretas cabem em $N$ sorteios; com $N = 4$ e $n_B = 2$, são 6. |
| coeficiente de correlação informacional de Linfoot | _informational coefficient of correlation_ | $r = \sqrt{1 - e^{-2I}}$, em que $I$ é a informação mútua em nats. Na gaussiana, é o $\lvert \rho \rvert$ de Pearson: 0.5 nos 6 pontos. |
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
| curva de Euler | _Euler characteristic curve_ | A característica de Euler do complexo de uma matriz de correlação como função do limiar $t$. |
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
| distância de Mahalanobis | _Mahalanobis distance_ | $\sqrt{(x - \mu)^\top \Sigma^{-1} (x - \mu)}$, a distância ao centro em desvios da amostra. Nos 6 pontos, $(2, 2)$ está a 1.63 desvio, e $(2, -2)$, a 2.83, embora os dois estejam à mesma distância euclidiana do centro. |
| distância euclidiana | _Euclidean distance_ | É a distância da régua, $\sqrt{\sum_i (x_i - y_i)^2}$; de $(0, 0)$ a $(3, 4)$ vale 5. |
| distância, métrica | _metric, distance function_ | Uma métrica $d$ cumpre $d(a, b) \geq 0$, $d(a, b) = 0$ só se $a = b$, $d(a, b) = d(b, a)$ e $d(a, c) \leq d(a, b) + d(b, c)$. A KL falha a simetria e a desigualdade triangular. |
| distribuição beta | _beta distribution_ | É uma distribuição em $[0, 1]$ para uma proporção. Beta(1, 1) é a uniforme, e Beta$(a, b)$ tem média $a/(a+b)$. |
| distribuição qui-quadrado | _chi-squared distribution_ | É a distribuição da soma dos quadrados de $k$ normais padrão independentes. Ela tem média $k$, e com $k = 9$ passa de 16.9 em só 5% das vezes. |
| divergência KL, entropia relativa | _Kullback-Leibler divergence, relative entropy_ | $D_{KL}(P \Vert Q) = \sum_x P(x) \log_2 \frac{P(x)}{Q(x)}$: a surpresa média a mais de quem usa o modelo $Q$ com dados de $P$. $D_{KL}(\text{viciado} \Vert \text{honesto}) = 0.42$ bit. |
| drift | _data drift, distribution shift_ | Drift é a mudança da distribuição dos dados entre a amostra em que o modelo foi desenvolvido e a produção, os clientes que chegam depois. Na Ilustração 7, um score com média 15 pontos acima dá PSI 0.083. |
| elipse, semieixos | _ellipse, semi-axes_ | Os semieixos são as metades dos dois diâmetros perpendiculares da elipse: o maior e o menor. |
| encolhimento | _shrinkage_ | Encolher é puxar uma estimativa ruidosa na direção de um alvo simples, trocando um pouco de viés por muito menos variância. |
| entropia | _entropy_ | $H(X) = \sum_x P(x) \log_2 \frac{1}{P(x)}$: a surpresa média de um resultado. O dado honesto tem 2.58 bits, e o viciado, 2.16. |
| entropia cruzada | _cross-entropy_ | $H(P, Q) = \sum_x P(x) \log_2 \frac{1}{Q(x)}$: a surpresa média de quem usa o modelo $Q$ com dados de $P$; vale $H(P) + D_{KL}(P \Vert Q)$. Com dados do viciado e o modelo honesto, 2.58 bits. |
| $\mathbb{E}_P$ | _expectation under P_ | O índice diz qual distribuição pondera a média: $\mathbb{E}_P[g] = \int p(x) g(x)\,dx$. |
| entropia de von Neumann | _von Neumann entropy_ | $H(\rho) = -\operatorname{Tr} \rho \ln \rho$, a entropia de Shannon dos autovalores da matriz densidade $\rho$; na física se escreve $S(\rho)$. Nos 6 pontos, com autovalores 0.75 e 0.25, vale 0.562 nat. |
| entropia relativa quântica | _quantum relative entropy_ | $D(\rho \Vert \sigma) = \operatorname{Tr}[\rho (\ln \rho - \ln \sigma)]$, proposta por Umegaki em 1962. Pela desigualdade de Klein, é $\geq 0$, com zero só em $\rho = \sigma$. |
| equação de Sackur-Tetrode, gás ideal monoatômico | _Sackur-Tetrode equation, monatomic ideal gas_ | Num gás ideal monoatômico, como o hélio, os átomos não interagem; a equação dá a sua entropia sem constante arbitrária. |
| equação funcional de Cauchy | _Cauchy's functional equation_ | É a equação $g(s + t) = g(s) + g(t)$; entre as funções contínuas, só as retas pela origem, $g(t) = ct$, a resolvem. |
| $\pm$, erro-padrão | _standard error_ | É o desvio-padrão da estimativa entre amostras repetidas. |
| espaço amostral $\Omega$ | _sample space_ | $\Omega$ é o conjunto de todos os resultados possíveis; num dado, {1, 2, 3, 4, 5, 6}. |
| espaço de fase | _phase space_ | Cada ponto do espaço de fase é um estado mecânico completo: posição $q$ e momento $p$ de cada partícula. Com $N$ partículas em 3D, ele tem $6N$ dimensões. |
| esperança $\mathbb{E}$ | _expectation, expected value_ | $\mathbb{E}[g(X)] = \sum_x P(x) g(x)$, ou $\int f(x) g(x)\,dx$, é a média de $g$ ponderada pelas probabilidades. No dado honesto, $\mathbb{E}[X] = 3.5$. O índice diz qual distribuição pondera: $\mathbb{E}_P[g] = \int p(x) g(x)\,dx$. |
| estimador de máxima verossimilhança | _maximum likelihood estimator, MLE_ | A verossimilhança é a probabilidade dos dados vista como função do parâmetro. O EMV é o parâmetro que a maximiza; 7 caras em 10 lançamentos dão $\hat{p} = 0.7$. |
| estimativa, estimador | _estimate, estimator_ | Um estimador é uma fórmula aplicada à amostra para adivinhar um parâmetro da população, como $\bar{x}$ para $\mu$; o número que sai é a estimativa. |
| evento | _event_ | Um evento é um conjunto de resultados, como "o dado deu par" = {2, 4, 6}. |
| evidência | _evidence, marginal likelihood_ | O denominador da fórmula de Bayes, $P(\text{dados}) = \sum_h P(h) P(\text{dados} \mid h)$; não depende da hipótese e só faz a posterior somar 1. Com o dado honesto e o viciado escolhidos ao acaso, a evidência de um 6 é $P(6) = 1/3$. |
| filtração | _filtration_ | É uma sequência de complexos encaixados, cada um contido no seguinte; descer $t$ só acrescenta arestas e cliques. |
| forma quadrática $v^\top S v$ | _quadratic form_ | É o número $\sum_{i,j} v_i S_{ij} v_j$. Com $S$ de linhas $(2, 1)$ e $(1, 2)$ e $v = (1, 1)$, vale 6. |
| forward KL | _forward KL_ | Ajustar o modelo $Q$ minimizando $D_{KL}(P \Vert Q)$, com os pesos de $P$; o ajuste cobre toda a massa de $P$. Na Ilustração 4, sai $\mathcal{N}(0, 2.09^2)$, sobre as duas corcovas. Bishop e Murphy trocam os nomes _forward_ e _reverse_. |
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
| KSG, estimador de Kraskov | _Kraskov-Stögbauer-Grassberger estimator_ | Estimador da informação mútua por $k$ vizinhos mais próximos na norma do máximo, de 2004. Nos 6 pontos, com $k = 1$, dá 0.617 nat, contra 0.144 da gaussiana. |
| lei da probabilidade total | _law of total probability_ | Com eventos $A_i$ que partem $\Omega$, $P(B) = \sum_i P(A_i) P(B \mid A_i)$: a chance de $B$ somada caso a caso. Com um dado honesto e um viciado que dá 6 metade das vezes, escolhidos ao acaso, $P(6) = \tfrac{1}{2} \cdot \tfrac{1}{6} + \tfrac{1}{2} \cdot \tfrac{1}{2} = \tfrac{1}{3}$. |
| lei de inércia de Sylvester | _Sylvester's law of inertia_ | Trocar $S$ por $C^\top S C$, com $C$ inversível, muda os autovalores, mas não quantos são positivos, negativos ou nulos. A sela de autovalores 3 e $-1$ vira uma de $14.81$ e $-0.81$. |
| lei dos grandes números | _law of large numbers_ | A fração de vezes que um evento ocorre se aproxima da sua probabilidade quando o número de ensaios cresce; 10 mil lançamentos de moeda dão cara entre 49% e 51% em 95% das vezes. |
| limiar | _threshold_ | É o corte $t$: pares com $\lvert r \rvert \geq t$ ganham aresta, e os outros não. |
| limitante superior | _upper bound_ | É um número que se garante ser maior ou igual ao valor verdadeiro. |
| log loss | _log loss, binary cross-entropy_ | Um exemplo com rótulo $$y \in \{0, 1\}$$ e probabilidade prevista $q$ custa $-[y \ln q + (1 - y)\ln(1 - q)]$; com $y = 1$, $q = 0.9$ custa 0.105 nat, e $q = 0.1$ custa 2.30. |
| logaritmo da razão de verossimilhança | _log-likelihood ratio_ | $\log_2 \frac{P(x)}{Q(x)}$: os bits de evidência que o resultado $x$ dá a favor de $P$ contra $Q$; a KL é a média dele sob $P$. Para honesto contra viciado, uma face de 1 a 5 dá 0.74 bit, e um 6, $-1.58$. |
| logaritmo e raiz de matriz | _matrix logarithm, matrix square root_ | São definidos aplicando a função a cada autovalor. A raiz de $\operatorname{diag}(4, 9)$ é $\operatorname{diag}(2, 3)$. |
| mass-covering | _mass-covering, inclusive_ | Comportamento do ajuste por forward KL: o modelo põe massa onde $P$ tem massa, mesmo que isso o espalhe sobre os vales. |
| matriz de inércia | _inertia tensor_ | É a matriz $3 \times 3$ que diz quanto um corpo resiste a girar em torno de cada eixo; seus autovetores são os eixos em que ele gira sem bambolear. |
| matriz densidade, mecânica quântica | _density matrix_ | Matriz simétrica, semidefinida positiva e de traço 1. Na física, descreve o estado de um sistema quântico, e seus autovalores são as probabilidades dos estados puros. Uma covariância dividida pelo traço é uma: nos 6 pontos, $S/4$ tem autovalores 0.75 e 0.25. |
| matriz diagonal, $\operatorname{diag}$ | _diagonal matrix_ | Uma matriz diagonal só tem números na diagonal e zero no resto. $\operatorname{diag}(a, b)$ multiplica a primeira coordenada por $a$ e a segunda por $b$. |
| matriz duplamente estocástica | _doubly stochastic matrix_ | Matriz de entradas $\geq 0$ em que cada linha e cada coluna somam 1. |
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
| norma do máximo, distância de Chebyshev | _maximum norm, Chebyshev distance_ | $\max(\lvert x - x' \rvert, \lvert y - y' \rvert)$. A bola dessa norma é um quadrado. |
| normal bivariada | _bivariate normal_ | É a gaussiana multivariada com $d = 2$, definida por duas médias, duas variâncias e uma correlação $\rho$. |
| normalizar, vetor unitário | _normalize, unit vector_ | Normalizar é dividir o vetor pelo seu comprimento, e $(1, 1)$ vira $(1, 1)/\sqrt{2}$, de comprimento 1. |
| notação $\mathcal{N}(\mu, \sigma^2)$ | _normal distribution notation_ | É a gaussiana de média $\mu$ e variância $\sigma^2$; o segundo argumento é a variância, e não o desvio. |
| notação $X \sim$ | _distributed as_ | "$X \sim D$" se lê "$X$ segue a distribuição $D$". |
| $\ln$, número $e$ | _natural logarithm, Euler's number_ | $e = 2.718$, e $\ln$ é o logaritmo nessa base: $\ln e = 1$, $\ln 1 = 0$. |
| número de Betti | _Betti number_ | $\beta_0$ conta os pedaços (componentes conexas), $\beta_1$ os laços independentes e $\beta_2$ as cavidades. |
| p-valor | _p-value_ | É a probabilidade de ver um afastamento igual ou maior se a hipótese nula fosse verdade; $4 \times 10^{-129}$ diz que isso praticamente nunca aconteceria. |
| palavra de código, código de prefixo | _codeword, prefix code_ | Palavra de código é a sequência de bits de cada símbolo. Num código de prefixo nenhuma palavra começa outra, e por isso a sequência se decodifica sem separador. |
| PCA, componentes principais | _principal component analysis_ | Acha as direções de maior variância de um conjunto de pontos: os autovetores da covariância, em ordem de autovalor. Nos 6 pontos, a primeira componente é $(1, 1)/\sqrt{2}$, com variância 3, 75% da total. |
| poliedro convexo | _convex polyhedron_ | É um sólido de faces planas sem reentrâncias, como o cubo. |
| posterior | _posterior_ | A posterior $P(x \mid y)$ é a probabilidade de cada hipótese depois de ver o dado $y$; a prior é $P(x)$, antes. No Exemplo 1, a posterior da urna 6, com 6 pretas em 10, é 0.276, contra 1/11 = 0.091 de prior. |
| postos | _ranks_ | O posto é a posição do valor na lista ordenada; os valores (3.1, 10, 0.5) têm postos (2, 3, 1). |
| princípio da máxima entropia | _maximum entropy principle_ | Entre as distribuições que respeitam o que se sabe, escolhe-se a de maior entropia, que supõe menos. |
| prior | _prior_ | $P(h)$, a crença sobre a hipótese antes dos dados. No Exemplo 1, cada urna tem prior $1/11 = 0.091$. |
| probabilidade marginal, regra do produto, regra da soma | _marginal probability, product rule, sum rule_ | Regra do produto: $P(a, b) = P(a)P(b \mid a)$. Regra da soma: $P(a) = \sum_b P(a, b)$. Marginal é a probabilidade de uma variável com a outra somada fora. |
| produto de matrizes | _matrix multiplication_ | A entrada $(i, j)$ de $AB$ é a soma dos produtos da linha $i$ de $A$ pela coluna $j$ de $B$. |
| produto interno | _inner product, dot product_ | $u^\top v = \sum_i u_i v_i = \lVert u \rVert \lVert v \rVert \cos\theta$; $(1, 0)$ e $(1, 1)$ dão 1. |
| projeção $u_i^\top(x - \mu)$ | _projection, coordinate in eigenbasis_ | Com $u_i$ de comprimento 1, $u_i^\top z$ é o comprimento da sombra de $z$ sobre o eixo $u_i$, a coordenada de $z$ nesse eixo. |
| projetor $x_i x_i^\top$ | _rank-one projector_ | Com $x_i$ de comprimento 1, $x_i x_i^\top$ leva qualquer vetor à sua sombra sobre $x_i$. $\rho$ é a soma desses projetores, com pesos $p_i$. |
| propriedade cíclica do traço | _cyclic property of the trace_ | É $\operatorname{Tr}(ABC) = \operatorname{Tr}(BCA) = \operatorname{Tr}(CAB)$. O caso usado é $z^\top B z = \operatorname{Tr}(B z z^\top)$; com $z = (2, 1)$ e $B = S^{-1}$, a inversa da covariância dos 6 pontos, os dois lados dão 2. |
| quantil | _quantile_ | O quantil de $q$% é o valor com $q$% dos dados abaixo dele. Os de 25%, 50% e 75% são os quartis, e o de 50% é a mediana. |
| quociente de Rayleigh | _Rayleigh quotient_ | $R(v) = v^\top S v / v^\top v$, a forma quadrática na direção $v$; fica entre o menor e o maior autovalor. Com $S$ de linhas $(2, 1)$ e $(1, 2)$, $R(1, 0) = 2$ e $R(1, 1) = 3$. |
| razão de verossimilhança | _likelihood ratio_ | É $P(\text{dado} \mid H_1) / P(\text{dado} \mid H_2)$: quantas vezes o dado é mais provável sob uma hipótese que sob a outra. Nos dois dados de [informação](#informação), nenhum 6 em 10 jogadas é $(5/6)^{10} / (1/2)^{10} = 165$ vezes mais provável no honesto. |
| regra da cadeia | _chain rule_ | $H(X, Y) = H(X) + H(Y \mid X)$: a incerteza do par é a de uma variável mais a que sobra da outra. Sai de $P(x, y) = P(x) P(y \mid x)$ tomada em log e em média, e não tem relação com a regra da cadeia da derivada. Com o dado e 10 jogadas, $3.463 = 3.055 + 0.408$. |
| regularização ridge | _ridge / Tikhonov regularization_ | Somar uma constante à diagonal, $S + c I$, soma $c$ a cada autovalor e mantém os autovetores. Na deleção por pares dos 6 pontos, somar 0.486 leva o autovalor $-0.386$ a 0.1. |
| rejeitar a hipótese nula | _reject the null hypothesis_ | Rejeitar é concluir que a hipótese nula não explica os dados, em geral quando o p-valor fica abaixo de 0.05. |
| relação monótona | _monotonic relationship_ | Numa relação monótona, $y$ só sobe (ou só desce) quando $x$ sobe, mesmo que não em linha reta, como $y = e^x$. |
| reparametrização inversível e suave | _diffeomorphism, smooth invertible transformation_ | É uma troca de escala que se desfaz e tem derivada contínua, como $x \mapsto e^x$ ou metros para centímetros. |
| réplicas | _replications, simulation runs_ | Cada réplica sorteia uma amostra nova do mesmo modelo e refaz a estimativa; a média das 300 estima o viés. |
| reverse KL | _reverse KL_ | Ajustar $Q$ minimizando $D_{KL}(Q \Vert P)$, com os pesos de $Q$; o ajuste se fixa num modo de $P$. Na Ilustração 4, sai $\mathcal{N}(2.00, 0.61^2)$, sobre uma corcova só. |
| rotação | _rotation_ | É uma matriz ortogonal de determinante 1. Em 2D ela tem linhas $(\cos\theta, -\sin\theta)$ e $(\sin\theta, \cos\theta)$ e gira o plano de $\theta$ sem mudar comprimentos. |
| scikit-learn, `mutual_info_*` | _scikit-learn_ | É uma biblioteca Python de aprendizado de máquina. As duas funções `mutual_info_*` estimam a informação mútua por vizinhos mais próximos e devolvem nats. |
| score de crédito | _credit score_ | É o número, de 300 a 850 na Ilustração 7, que o modelo dá a cada cliente; score maior significa menor risco previsto. |
| scorecard | _credit scorecard_ | É um modelo de crédito em forma de tabela de pontos: cada faixa de cada variável soma pontos, e o total é o score. |
| segundo momento | _second moment_ | O $k$-ésimo momento é $\mathbb{E}[X^k]$. O primeiro dá a média, o segundo (centrado) a variância e a covariância, o terceiro a assimetria e o quarto as caudas. |
| semidefinida positiva | _positive semidefinite, PSD_ | $S$ é semidefinida positiva quando $v^\top S v \geq 0$ para todo $v$: admite variância zero numa direção, mas nunca negativa. Equivale a autovalores $\geq 0$. A matriz da deleção por pares dos 6 pontos, de linhas $(1, 2)$ e $(2, 2.5)$, não é: tem autovalor $-0.386$. |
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
| verossimilhança | _likelihood_ | $P(\text{dados} \mid h)$ vista como função da hipótese $h$. No Exemplo 1, com 6 pretas em 10, a urna 6 tem verossimilhança $\binom{10}{6} 0.6^6 0.4^4 = 0.251$. |
| vetor, $\mathbb{R}^p$ | _p-dimensional real space, vector_ | Um vetor de $\mathbb{R}^p$ é uma lista de $p$ números reais. Uma corrida de táxi com (ln distância, ln duração) é um vetor de $\mathbb{R}^2$. |
| viés, não viesado | _bias, unbiased_ | Viés é a diferença entre a média do estimador, em muitas amostras, e o valor verdadeiro; um estimador não viesado tem viés zero. Com $n = 5$, dividir por $n$ dá em média 80% da variância, um viés de $-20\%$. |
| whitening | _whitening_ | Multiplicar $x - \mu$ por $L^{-1}$, com $L L^\top = \Sigma$, deixa as variáveis sem correlação e com variância 1: é a padronização $(x - \mu)/\sigma$ em várias dimensões. |

<br/>
