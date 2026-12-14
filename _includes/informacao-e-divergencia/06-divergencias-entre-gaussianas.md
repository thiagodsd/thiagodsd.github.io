### Divergências entre gaussianas

Quando duas amostras são resumidas só pela média e pela covariância, compará-las vira comparar duas gaussianas. A escolha da gaussiana tem motivo. Shannon provou em 1948 que, entre todas as distribuições com a mesma covariância, a gaussiana é a de maior entropia, e usou o resultado para mostrar que o ruído branco gaussiano é o de maior entropia para uma potência dada[^shannon1948b]. A $\eqref{eq:informacao-em-variaveis-4}$ é esse máximo[^cover_maxent]. Qualquer outra forma com a mesma média e a mesma covariância supõe algo que os dois resumos não dizem.

Seja $P$ a gaussiana dos 6 pontos da [seção de uma variável a várias](#de-uma-variável-a-várias), com média $(0, 0)$ e covariância $S$, de linhas $(2, 1)$ e $(1, 2)$. Seja $Q$ a gaussiana da [KL de gaussianas](#entropia-e-kl-de-gaussianas), de variâncias 2 e 2 sem correlação, agora com a média no ponto $(1, -1)$ da amostra. Com as médias iguais, a KL era 0.144 nat. Quanto o deslocamento acrescenta, e o número muda quando $P$ e $Q$ trocam de papel?
{: .ilustracao}

#### A KL entre gaussianas

Sejam $P = \mathcal{N}(\mu_P, \Sigma_P)$ e $Q = \mathcal{N}(\mu_Q, \Sigma_Q)$ em $\mathbb{R}^d$, com $\delta = \mu_P - \mu_Q$. O logaritmo de cada densidade sai da $\eqref{eq:gaussiana-1}$, o $(2 \pi)^{d/2}$ cancela, e o logaritmo da razão é

$$\begin{aligned} \ln \frac{p(x)}{q(x)} = {} & \tfrac{1}{2} (x - \mu_Q)^\top \Sigma_Q^{-1} (x - \mu_Q) \\ & - \tfrac{1}{2} (x - \mu_P)^\top \Sigma_P^{-1} (x - \mu_P) \\ & + \tfrac{1}{2} \ln \frac{\det \Sigma_Q}{\det \Sigma_P} \end{aligned} \label{eq:kl-gaussianas-1}$$

A KL é a esperança disso sob $P$. Os dois primeiros termos são formas quadráticas num vetor aleatório, e a esperança delas sai com uma identidade do traço.

No ponto $(2, 1)$ da amostra, a Mahalanobis ao quadrado é $z^\top S^{-1} z = (8 - 4 + 2)/3 = 2$. O mesmo número sai por outro caminho. O produto externo $z z^\top$, de linhas $(4, 2)$ e $(2, 1)$, é a $\eqref{eq:media-covariancia-1}$; multiplicado por $S^{-1}$, dá a matriz de linhas $(2, 1)$ e $(0, 0)$, cujo traço é 2. Os 6 pontos têm todos Mahalanobis ao quadrado 2, e a média deles, 2, é $\operatorname{Tr}(S^{-1} S) = \operatorname{Tr} I = d$[^script_divergencias_entre_gaussianas].
{: .ilustracao}

A identidade é $z^\top B z = \operatorname{Tr}(B z z^\top)$. O número $z^\top B z$ é uma matriz 1 por 1, igual ao próprio traço, e o traço não muda quando o primeiro fator passa para o fim: $\operatorname{Tr}(z^\top (B z)) = \operatorname{Tr}((B z) z^\top)$, a propriedade cíclica do traço. O ganho é que $z$ sai do meio do produto e se junta em $z z^\top$. A esperança passa a agir só nesse fator, e a média dele é a covariância, $\mathbb{E}_P[(x - \mu_P)(x - \mu_P)^\top] = \Sigma_P$. Os três termos da $\eqref{eq:kl-gaussianas-1}$ ficam assim:

1. o segundo tem esperança $-\tfrac{1}{2} \operatorname{Tr}(\Sigma_P^{-1} \Sigma_P) = -d/2$, a conta dos 6 pontos acima, e vira o $-d$;
2. no primeiro, $x - \mu_Q = (x - \mu_P) + \delta$; o termo cruzado tem média zero, e sobra $\tfrac{1}{2} \operatorname{Tr}(\Sigma_Q^{-1} \Sigma_P) + \tfrac{1}{2} \delta^\top \Sigma_Q^{-1} \delta$;
3. o log-determinante não depende de $x$ e sai da esperança como está.

Juntando:

$$\boxed{D_{KL}(P \Vert Q) = \tfrac{1}{2} \left[ \delta^\top \Sigma_Q^{-1} \delta + \operatorname{Tr}(\Sigma_Q^{-1} \Sigma_P) + \ln \frac{\det \Sigma_Q}{\det \Sigma_P} - d \right]} \label{eq:kl-gaussianas-2}$$

O primeiro termo é a Mahalanobis ao quadrado entre as médias, medida na régua de $Q$. Os outros três só dependem das covariâncias e somam $\tfrac{1}{2} \sum_i (\lambda_i - \ln \lambda_i - 1)$, a $\eqref{eq:entropia-gaussianas-1}$, com $\lambda_i$ os autovalores de $\Sigma_Q^{-1} \Sigma_P$.

Nos 6 pontos, $\delta = (-1, 1)$ e $\Sigma_Q^{-1} = I/2$. O deslocamento custa $\tfrac{1}{2} \cdot 2/2 = 0.5$ nat. As covariâncias custam o mesmo que com as médias iguais, $\tfrac{1}{2} (2 + \ln \tfrac{4}{3} - 2) = 0.144$ nat. A KL é 0.644 nat[^script_divergencias_entre_gaussianas].
{: .ilustracao}

Trocando os papéis, $D_{KL}(Q \Vert P)$ mede o mesmo $\delta$ na régua de $P$.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em $D_{KL}(P \Vert Q)$, na régua de $Q$, o centro de $P$ cai no círculo vermelho de 1 desvio de $Q$: $\delta^\top \Sigma_Q^{-1} \delta = 1$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_45a.svg" alt="os 6 pontos pretos e uma seta preta do centro de Q, em (1, -1), ao centro de P, na origem; D_KL(P||Q) igual a 0.644 com a régua de Q: círculos vermelhos de 1 e 2 desvios de Q centrados em (1, -1), a elipse tracejada cinza de P, e a origem sobre o círculo de 1 desvio" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Em $D_{KL}(Q \Vert P)$, na régua de $P$, o centro de $Q$ é o ponto $(1, -1)$ e cai na elipse que passa pelos 6 pontos, a 1.41 desvio: $\delta^\top S^{-1} \delta = 2$. O deslocamento aponta na direção em que os 6 pontos se apertam, e a régua de $P$ o conta em dobro.

Com a parte das covariâncias, 0.189 nat em $D_{KL}(Q \Vert P)$, a KL nesse sentido vale 1.189 nats, contra 0.644. **A KL é assimétrica porque cada direção mede com a régua do segundo argumento**[^script_divergencias_entre_gaussianas].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_45b.svg" alt="os 6 pontos pretos e uma seta preta do centro de Q, em (1, -1), ao centro de P, na origem; D_KL(Q||P) igual a 1.189 com a régua de P: elipses vermelhas de 1 desvio e de 1.41 desvio de P, a segunda passando pelos 6 pontos e por (1, -1), e o círculo tracejado cinza de Q" loading="lazy"/>

</div>
</div>
</div>
</div>

O não exemplo é a distância euclidiana entre os centros, $\sqrt{2} = 1.41$ nas duas direções. Ela não vê a forma de nenhuma das duas gaussianas.
{: .ilustracao}

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

A parte das covariâncias tem a mesma assimetria. Trocar $P$ e $Q$ troca $\Sigma_Q^{-1} \Sigma_P$, com autovalores 1.5 e 0.5, por $\Sigma_P^{-1} \Sigma_Q$, com os inversos, 2/3 e 2. Cada autovalor paga a parcela $\lambda - \ln \lambda - 1$, a distância vertical entre a reta $\lambda - 1$ e a curva $\ln \lambda$, a mesma tangente da prova da [desigualdade de Gibbs](#divergência-kl-e-informação-mútua). A KL leva metade de cada parcela. A parcela é zero em $\lambda = 1$ e cresce dos dois lados, mas não por igual.

Ao longo de $u_2 = (1, -1)/\sqrt{2}$, $P$ tem variância 1, e $Q$, 2. Em $D_{KL}(P \Vert Q)$, o modelo $Q$ é largo demais, $\lambda = 0.5$, e paga 0.193, que vira 0.097 na KL, como em [entropia e KL de gaussianas](#entropia-e-kl-de-gaussianas). Em $D_{KL}(Q \Vert P)$, o modelo $P$ é estreito demais, $\lambda = 2$, e paga 0.307. Os pontos cinza, em $\lambda = 1/4$ e 4, pagam 0.64 e 1.61. **Um modelo estreito, que deixa dados de fora, custa mais que um largo, que sobra**, a preferência da _forward KL_ na [divergência KL](#divergência-kl-e-informação-mútua)[^script_divergencias_entre_gaussianas].

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_46.svg" alt="a curva lambda menos ln lambda menos 1 em escala logarítmica de lambda, de 0.2 a 5, com mínimo zero em 1; pontos pretos em 0.5 e 1.5, com parcelas 0.193 e 0.095, de D_KL(P||Q); pontos vermelhos em 2/3 e 2, com parcelas 0.072 e 0.307, de D_KL(Q||P); pontos cinza em 1/4 e 4, com 0.64 e 1.61" loading="lazy"/>

</div>
</div>
</div>
</div>

#### O log-determinante não se reparte por variável

Nos 6 pontos, as duas variáveis têm variância 2 em $P$ e em $Q$, e o deslocamento tem tamanho 1 nas duas. Mesmo assim, 0.144 nat da KL vem da correlação entre elas, e a correlação é do par, não de uma variável.
{: .ilustracao}

Depois do valor da KL, a pergunta prática é qual variável mudou. Os termos de média e de traço são somas sobre as variáveis:

$$\delta^\top A \delta = \sum_i \delta_i (A \delta)_i, \qquad \operatorname{Tr}(A \Sigma_P) = \sum_i (A \Sigma_P)_{ii} \label{eq:kl-por-variavel-1}$$

em que $A = \Sigma_Q^{-1}$. Essa divisão é natural, mas não é a única: outras somam o mesmo total. O log-determinante nem isso tem. Ele é o logaritmo do produto dos autovalores, os autovalores misturam as variáveis, e qualquer divisão dele por variável é uma convenção. Repartir igualmente soma a mesma constante a todas e não diz qual mudou.

Nos 6 pontos, cada variável recebe 0.25 do termo de média e 0.5 do de traço, e o traço cancela com a parte $-\tfrac{1}{2}$ do $-d$. Sobra o log-determinante, 0.144 nat, que a divisão igual reparte em 0.072 para cada uma. A soma, $0.322 + 0.322$, é a KL de 0.644. **Toda a parte das covariâncias da KL dos 6 pontos está no termo que não se reparte**[^script_divergencias_entre_gaussianas].
{: .ilustracao}

Com mais variáveis e uma mudança diferente em cada uma, a parcela de uma variável pode ser negativa, embora a soma seja $\geq 0$.

<details class="exercicio" markdown="1">
<summary markdown="span">Exemplo 5</summary>

Em 3 variáveis, $P$ tem média zero e covariância com correlações $0.6$, $0.3$ e $0.5$. $Q$ desloca a média da variável 1 em $0.5$, perde a correlação entre as variáveis 2 e 3 e tem desvio-padrão $1.5$ vezes maior na variável 3. Com $c_i$ igual à soma das três parcelas da variável $i$ menos $1/2$ (a parte do $-d$):

<br/>

| Variável | Média | Traço | Log-det (repartido) | $c_i$ |
|:--|:--|:--|:--|:--|
| 1 | 0.2273 | 0.5273 | 0.1578 | 0.4124 |
| 2 | 0 | 0.5545 | 0.1578 | 0.2124 |
| 3 | 0 | 0.2586 | 0.1578 | $-0.0836$ |

<br/>

A soma dá $0.541208$, igual à forma fechada; Monte Carlo com 400 mil pontos dá $0.5395 \pm 0.0015$. A variável 3, a única com variância mudada, tem parcela negativa. A variável 2, que não mudou nada sozinha, tem parcela positiva, porque perdeu a correlação com a 3.

O não exemplo é a conta que ignora as correlações: $\tfrac{1}{2} \delta_1^2 / \Sigma_{Q,11} = \tfrac{1}{2} \cdot 0.25 = 0.125$ para o termo de média da variável 1. A métrica de $Q$ leva as correlações em conta e dá $0.4545 / 2 = 0.2273$[^script_decomposicao_kl].

</details>

#### Covariância singular leva a KL ao infinito

A covariância de correlação 1, de linhas $(2, 2)$ e $(2, 2)$, é o não exemplo da [seção do determinante](#o-determinante-é-um-volume). Os autovalores dela são 4, ao longo de $u_1 = (1, 1)/\sqrt{2}$, e 0, ao longo de $u_2$. Seja agora $Q$ a gaussiana de média zero com essa covariância. Ela põe toda a massa na reta $x_1 = x_2$. A gaussiana dos 6 pontos põe massa fora da reta, onde $q = 0$ e $p > 0$.
{: .ilustracao}

Se $\Sigma_Q$ é singular, como quando uma variável é constante na referência, $Q$ vive num subespaço de medida zero. Se $P$ põe massa fora dele, a KL é infinita, como a do dado adulterado da [divergência KL](#divergência-kl-e-informação-mútua). Na base dos autovetores $v_j$ de $\Sigma_Q$, com autovalores $\kappa_j$, a $\eqref{eq:kl-gaussianas-2}$ vira

$$\begin{aligned} D_{KL}(P \Vert Q) = {} & \tfrac{1}{2} \sum_j \left[ \frac{(v_j^\top \delta)^2 + v_j^\top \Sigma_P v_j}{\kappa_j} + \ln \kappa_j \right] \\ & - \tfrac{1}{2} \ln \det \Sigma_P - \tfrac{d}{2} \end{aligned} \label{eq:kl-singular-1}$$

em que $v_j^\top \delta$ é o deslocamento das médias ao longo de $v_j$ e $v_j^\top \Sigma_P v_j$ é a variância de $P$ nessa direção. Com $\kappa_j \to 0$, a parcela de $v_j$ vai ao infinito, a não ser que $P$ também não tenha variância nem deslocamento ali. Um piso, $\kappa_j \to \max(\kappa_j, \varepsilon)$, o mesmo da [regularização](#dados-faltantes-e-regularização), torna a conta finita, mas a direção cortada contribui com $\frac{(v_j^\top \delta)^2 + v_j^\top \Sigma_P v_j}{2 \varepsilon}$. O valor cresce como $1/\varepsilon$.

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Nos 6 pontos, a direção cortada é $u_2$, em que $P$ tem variância 1, e $\delta = 0$. A elipse preta é a de 1 desvio de $P$. As vermelhas são as de $Q$ com os pisos $\varepsilon = 0.02$, 1% da variância média de $Q$, e $\varepsilon = 0.002$, cada vez mais finas ao longo de $x_1 = x_2$.

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_47a.svg" alt="os 6 pontos pretos, a elipse preta de 1 desvio de P e duas elipses vermelhas muito finas ao longo da reta pontilhada x1 igual a x2, as de 1 desvio de Q com piso 0.02 e 0.002" loading="lazy"/>

</div>
</div>
</div>
</div>

<div class="two-column-section imagem-esquerda">
<div class="two-column-row">
<div class="two-column-column">
<div class="left-column" markdown="1">

Com $\varepsilon = 0.02$, a KL vale 22.56 nats, e só a parcela de $u_2$ vale $1/(2 \cdot 0.02) = 25$. Com $\varepsilon = 0.002$, os dois números vão a 246.41 e 250. Contra o piso, a KL fica colada à reta tracejada $1/(2 \varepsilon)$ quando $\varepsilon$ é pequeno[^script_divergencias_entre_gaussianas]. **Com o piso, a KL passa a medir o piso escolhido.**

</div>
</div>
<div class="two-column-column">
<div class="right-column" markdown="1">

<img src="/img/informacao-e-divergencia_47b.svg" alt="em escala log-log, a KL contra o piso epsilon de 0.0001 a 0.3, uma curva vermelha colada à reta tracejada cinza 1/(2 epsilon) para epsilon pequeno" loading="lazy"/>

</div>
</div>
</div>
</div>

#### A Jeffreys entre gaussianas não tem log-determinante

Nos 6 pontos, as duas direções da KL deram 0.644 e 1.189 nat. O log-determinante entra na primeira com $+\tfrac{1}{2} \ln \tfrac{4}{3}$ e na segunda com $-\tfrac{1}{2} \ln \tfrac{4}{3}$.
{: .ilustracao}

A divergência de Jeffreys da [comparação de duas amostras](#comparar-duas-amostras-jeffreys-psi-ks-e-jsd) é a soma das duas direções, a $\eqref{eq:jeffreys-e-a-soma-das-duas-1}$. Para gaussianas, os log-determinantes das duas direções têm sinais opostos e se cancelam, e sobram as médias e os traços:

$$\boxed{J(P, Q) = \tfrac{1}{2} \delta^\top (\Sigma_P^{-1} + \Sigma_Q^{-1}) \delta + \tfrac{1}{2} \operatorname{Tr}\left( \Sigma_Q^{-1} \Sigma_P + \Sigma_P^{-1} \Sigma_Q - 2 I \right)} \label{eq:jeffreys-gaussianas-1}$$

**A Jeffreys fica só com os termos que se repartem por variável.**

Nos 6 pontos, a parte da média é $\tfrac{1}{2} \delta^\top (S^{-1} + I/2) \delta =$ $\tfrac{1}{2} (2 + 1) = 1.5$, e a do traço, $\tfrac{1}{2} \operatorname{Tr}(S/2 + 2 S^{-1} - 2I) =$ $\tfrac{1}{2} (2 + \tfrac{8}{3} - 4) = 0.333$. A soma, 1.833, é $0.644 + 1.189$[^script_divergencias_entre_gaussianas].
{: .ilustracao}

Com covariâncias iguais, $\Sigma_P = \Sigma_Q = \Sigma$, o traço zera e $J = \delta^\top \Sigma^{-1} \delta$, o $D^2$ de Mahalanobis de 1936 entre as duas médias[^mahalanobis1936].

Com $P$, a gaussiana dos 6 pontos, e a mesma gaussiana deslocada para $(1, -1)$, $J = 2$, a Mahalanobis ao quadrado desse ponto.
{: .ilustracao}

Na definição de 1946, $J$ é a soma, sem fator $\tfrac{1}{2}$[^jeffreys1946]. Há textos que chamam de Jeffreys a média $J/2$, e aí os coeficientes da $\eqref{eq:jeffreys-gaussianas-1}$ viram $\tfrac{1}{4}$.
