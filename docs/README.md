# Modelo matemático: grafos, espacios y agrupamiento

## Propósito

Este documento plantea una base matemática para modelar una estructura de datos como un grafo cuyos nodos están asociados con espacios euclidianos. El objetivo es estudiar cómo la geometría de esos espacios, las relaciones del grafo y la estructura topológica pueden ayudar a comparar y agrupar nodos.

Es una formulación inicial: antes de elegir un algoritmo hay que precisar qué representa cada nodo, qué significan las aristas y qué datos viven en cada espacio.

## 1. Grafo y espacios asociados

Sea un grafo ponderado no dirigido

$$
G=(V,E,w),
$$

donde $V$ es el conjunto de nodos, $E$ el conjunto de aristas y $w:E\to\mathbb{R}_{>0}$ asigna un peso a cada arista. Si una arista representa similitud, un peso alto significa una relación más fuerte; si representa costo o distancia, la interpretación puede ser la opuesta y debe fijarse explícitamente.

A cada nodo $v\in V$ se le asocia un espacio euclidiano finito-dimensional

$$
\mathcal{E}_v=(\mathbb{R}^{d_v},\langle\cdot,\cdot\rangle_v),
$$

con norma inducida

$$
\|x\|_v=\sqrt{\langle x,x\rangle_v}.
$$

Un dato o estado en el nodo se representa por $x_v\in\mathcal{E}_v$. Si los espacios tienen la misma dimensión y las coordenadas son comparables, se puede usar la distancia euclidiana usual. Si las dimensiones, bases o unidades difieren, restar directamente dos vectores de nodos distintos no está definido o carece de significado.

### Relaciones entre espacios

Para comparar estados de nodos diferentes, se necesita declarar una correspondencia. Una opción es llevarlos a un espacio común de representación $\mathcal{H}$, por ejemplo un espacio de Hilbert:

$$
\phi_v:\mathcal{E}_v\to\mathcal{H},\qquad z_v=\phi_v(x_v).
$$

Entonces la distancia entre dos nodos se define como

$$
d(u,v)=\|z_u-z_v\|_{\mathcal{H}}.
$$

Otra posibilidad es definir mapas de transporte $T_{uv}:\mathcal{E}_u\to\mathcal{E}_v$ para pares relacionados y medir discrepancias después del transporte. En ambos casos, las correspondencias y sus unidades forman parte del modelo; no se deducen del grafo por sí solas.

## 2. Funciones sobre los nodos

Para estudiar señales, coordenadas o características distribuidas en el grafo, se puede considerar el espacio de funciones vectoriales

$$
\mathcal{F}(V;\mathbb{R}^p)=\{f:V\to\mathbb{R}^p\}.
$$

Una función $f$ asigna un vector $f(v)$ a cada nodo. Para pesos positivos $m_v$, un producto interno discreto es

$$
\langle f,g\rangle_V=\sum_{v\in V}m_v\, f(v)^\top g(v).
$$

Este espacio funcional permite formular suavidad, interpolación, difusión y regularización sobre la red. Si cada nodo conserva un espacio $\mathcal{E}_v$ distinto, las funciones con valores en $\mathbb{R}^p$ pueden interpretarse como representaciones en un espacio común; para operar directamente con valores $f(v)\in\mathcal{E}_v$ hacen falta mapas de transporte entre fibras.

## 3. Cálculo diferencial discreto

Elija una orientación arbitraria para las aristas. El gradiente discreto de una función escalar $f:V\to\mathbb{R}$ en una arista orientada $(u,v)$ puede escribirse como

$$
(\nabla_G f)(u,v)=\sqrt{w_{uv}}\,[f(v)-f(u)].
$$

La orientación cambia el signo, pero no la energía cuadrática. La energía de Dirichlet del grafo es

$$
\mathcal{E}_G(f)=\frac{1}{2}\sum_{\{u,v\}\in E}w_{uv}\,[f(u)-f(v)]^2.
$$

Para un grafo no dirigido, sea $W$ la matriz de pesos, $D$ la matriz diagonal de grados ponderados y $L=D-W$ el laplaciano combinatorio. Entonces

$$
\mathcal{E}_G(f)=\frac{1}{2}f^\top Lf.
$$

Para $f:V\to\mathbb{R}^p$, se suman las energías de sus componentes. El laplaciano describe variación local y difusión sobre el grafo; no sustituye la métrica que se necesite para comparar espacios distintos.

## 4. Agrupamiento geométrico

Supóngase que los estados de los nodos ya se llevaron a un espacio común $\mathcal{H}$ mediante mapas $\phi_v$, de modo que $z_v=\phi_v(x_v)$. Primero se puede tratar $z_v$ como una representación fija y agruparla con una función de compactación:

$$
\min_{c,\mu}\quad \sum_{v\in V}\|z_v-\mu_{c_v}\|_{\mathcal{H}}^2,
\qquad c_v\in\{1,\dots,K\},\quad \mu_k\in\mathcal{H}.
$$

Este objetivo minimiza la dispersión dentro de cada grupo, pero no usa por sí solo la conectividad de $G$. Para incorporar esa estructura puede añadirse una penalización de corte:

$$
\gamma\sum_{\{u,v\}\in E}w_{uv}\,\mathbf{1}[c_u\ne c_v],\qquad \gamma\ge 0.
$$

El término favorece que los nodos conectados permanezcan en el mismo grupo; se omite si la adyacencia no debe implicar pertenencia común. Si además se quiere una separación mínima $\delta$ entre centros, se puede añadir

$$
\rho\sum_{1\le k<\ell\le K}\max\!\left(0,\,\delta-\|\mu_k-\mu_\ell\|_{\mathcal{H}}\right)^2,
\qquad \rho\ge 0.
$$

En conjunto, estos términos definen una variante de agrupamiento geométrico sobre una representación compartida. Los parámetros y la cantidad de grupos deben elegirse y validarse con datos.

El laplaciano también puede regularizar las representaciones $z_v$ mediante una energía como $\sum_{\{u,v\}\in E}w_{uv}\|z_u-z_v\|_{\mathcal{H}}^2$. Si los mapas $\phi_v$ se aprenden junto con el agrupamiento, esa regularización requiere restricciones o un término de ajuste que evite la solución trivial en la que todos los nodos se proyectan al mismo punto. Por eso conviene separar la construcción/validación de las representaciones de la etapa de agrupamiento.

Como líneas base pueden compararse $k$-means en el espacio común, agrupamiento espectral sobre $L$ y métodos de corte de grafo. La elección depende de si el objetivo principal son grupos geométricamente compactos o comunidades definidas por conectividad.

## 5. Topología y geometría discreta

El grafo $G$ registra vértices y relaciones por aristas. Como objeto topológico también puede verse como un complejo simplicial de dimensión uno. Si las relaciones incluyen triángulos u otras interacciones de orden superior, se puede ampliar a un complejo simplicial $K$ o a un complejo celular.

La homología puede describir componentes conexas y ciclos de la estructura. Esos invariantes dependen de la organización combinatoria y no contienen por sí solos distancias, ángulos ni una incrustación geométrica. Para estudiar geometría hacen falta datos métricos adicionales, como longitudes de arista, productos internos o mapas entre espacios.

La geometría diferencial discreta estudia operadores análogos a gradiente, divergencia, laplaciano y curvatura en estructuras discretas. En este proyecto, el laplaciano y la energía de Dirichlet son un primer puente entre las señales sobre el grafo y sus relaciones locales. La incorporación de curvatura u operadores sobre complejos de mayor dimensión se deja para una etapa posterior, una vez fijada la interpretación de las aristas.

## 6. Decisiones que requiere el modelo

1. ¿Un nodo representa un espacio completo, una observación dentro de un espacio o un conjunto de datos?
2. ¿Qué significa una arista: similitud, dependencia, comunicación, vecindad geométrica o una relación funcional?
3. ¿Todos los espacios tienen la misma dimensión, unidades y sistema de coordenadas?
4. ¿Qué dato $x_v$ se compara en cada nodo y cómo se construyen los mapas $\phi_v$ o $T_{uv}$?
5. ¿Se buscan grupos compactos, comunidades del grafo, regiones geométricas o una combinación de estos objetivos?
6. ¿Las relaciones de orden superior justifican representar el problema con un complejo simplicial en vez de un grafo simple?

## 7. Ruta de trabajo

1. Definir formalmente los nodos, estados, aristas y pesos con un ejemplo pequeño.
2. Verificar dimensiones, unidades y mapas de comparación entre espacios.
3. Construir una línea base euclidiana y otra basada en el laplaciano del grafo.
4. Medir compactación, separación, estabilidad ante cambios de pesos y preservación de relaciones.
5. Añadir estructura topológica de orden superior solo si los datos y las preguntas de investigación la necesitan.
6. Documentar conjuntos de datos, supuestos, parámetros y resultados reproducibles.

## Referencias

La bibliografía específica de teoría de grafos, topología y geometría diferencial discreta queda por integrar después de verificar los textos y artículos seleccionados para el proyecto. No se atribuyen aquí resultados a fuentes que aún no se han revisado.


## Relación con el modelo operativo de ComercIA

El whitepaper de este repositorio describe una red operativa de productores, compradores, transportistas y centros de acopio. Una representación posible es

$$
G_{\mathrm{op}}=(V_P\sqcup V_C\sqcup V_T\sqcup V_H, E_{\mathrm{feas}}, c),
$$

donde los conjuntos de vértices corresponden a esos participantes y hubs, las aristas representan asignaciones o tramos logísticos factibles y $c$ recoge costos o tiempos observados. El whitepaper plantea resolver primero asignación y ruteo con capacidad y ventanas de tiempo, y ampliar después a flujo de costo mínimo.

Ese grafo operativo y el grafo geométrico de este README son modelos relacionados, pero distintos. Aquí cada vértice $v$ lleva asociado un espacio $\mathcal{E}_v$ para estudiar representaciones, distancias y agrupamiento. En el modelo operativo, los vértices representan actores o ubicaciones y las aristas tienen restricciones y costos logísticos.

Una conexión posible es describir cada actor o región con características $x_v$ (por ejemplo, oferta, demanda o capacidad) y mapearlas a un espacio común para análisis. La distancia geométrica entre esas representaciones no reemplaza el costo de ruta: este debe calcularse con datos de red, tiempos, capacidad, ventanas y demás restricciones del problema logístico.
