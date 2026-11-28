> From: https://chatgpt.com/g/g-p-6b07c0db23bc819199addfd379ded9f4-unified-physical-computational/c/dc6b3173-8510-8327-a7f8-b8346cc5b9d2

# chatgpt response

Voy a separar la idea física de cómo se ejecutan hoy las redes y contrastarla con los chips que intentan implementar justamente lo que estás proponiendo.

Tu intuición es muy buena porque estás llegando, desde primeros principios, a una de las preguntas más importantes que existen actualmente en arquitectura de computadores e inteligencia artificial\:

**¿Por qué simular una red neuronal mediante un computador de propósito general, si podemos construir físicamente la red neuronal y dejar que la propia física haga las operaciones?**

Y la respuesta corta es que **sí, se está haciendo**\. Existen varias líneas de investigación, algunas incluso comercializadas, que buscan precisamente eliminar capas de abstracción y utilizar directamente las propiedades físicas de un sistema para realizar computaciones neuronales.

Pero hay diferencias importantes entre lo que hace un computador tradicional, lo que hace una GPU moderna y lo que tú estás imaginando. Y entender esas diferencias permite ver por qué tu propuesta tiene tanto potencial y, al mismo tiempo, por qué es difícil llevarla a escalas gigantescas.

## 1. Tu razonamiento desde la unidad más básica

Un computador tradicional comienza con transistores, estados eléctricos que representan ceros y unos y operaciones lógicas elementales.

Una red neuronal artificial, por su parte, comienza con operaciones matemáticas relativamente simples\:

$$
y=f\left(\sum_{i=1}^{n}w_ix_i+b\right)
$$

Donde tenemos inputs, pesos, una suma y una función de activación, como ReLU\:

$$
f(x)=\max(0,x)
$$

Circuito lógico AND

```svg
<svg viewBox="0 0 170 160" width="100%" xmlns="http://www.w3.org/2000/svg"><g stroke="currentColor" stroke-width="1.8" fill="none"><path d="M20 55 H65 M20 95 H65 M65 35 H95 A40 40 0 0 1 95 115 H65 Z M135 75 H159" /></g><g font-size="12" fill="currentColor"><text x="15" y="45">1</text><text x="15" y="86">0</text><text x="148" y="65">0</text><text x="99" y="79" text-anchor="middle">AND</text></g></svg>
```

Dos estados binarios y una operación lógica.

Neurona artificial

Inputs ponderados, suma y activación.

De hecho, una neurona suficientemente sencilla puede reproducir operaciones lógicas como AND, OR y NOT. Una combinación de neuronas puede reproducir operaciones más complejas.

La diferencia es que una puerta lógica convencional opera normalmente sobre estados binarios, mientras que una neurona artificial suele operar sobre valores numéricos y pesos ajustables.

Pero tu conexión conceptual es correcta: en ambos casos tenemos unidades computacionales simples cuya combinación permite producir comportamientos enormemente complejos.

## 2. La primera sorpresa: PyTorch ya está haciendo parcialmente lo que propones

Supongamos que escribes esto en Python\:

```python
y = torch.relu(x @ W + b)
```

Python no está interpretando individualmente los miles de millones de multiplicaciones necesarias para ejecutar esa operación.

Lo que ocurre es aproximadamente esto\:

**Python / PyTorch**

Define qué operación queremos realizar

**C++ / CUDA / compiladores**

Seleccionan y preparan las operaciones optimizadas

**GPU / Tensor Cores**

Ejecutan masivamente operaciones matemáticas mediante circuitos especializados

Es decir, Python funciona principalmente como una interfaz de control. No existe necesariamente una traducción repetida de Python a C++ y de C++ a lenguaje máquina por cada multiplicación. Gran parte del código optimizado ya está compilado.  [PyTorch main documentation](https://docs.pytorch.org/cppdocs/?utm_source=chatgpt.com) [PyTorch 2.14 documentation](https://docs.pytorch.org/docs/stable/notes/cuda.html?utm_source=chatgpt.com)

De hecho, las TPU de Google tienen estructuras físicas denominadas *systolic arrays*, que son matrices de circuitos específicamente construidos para multiplicar y acumular números. Los resultados fluyen directamente de una unidad computacional a otra.  [Google Cloud Documentation](https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm?utm_source=chatgpt.com) [Google Cloud Documentation](https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm?hl=en&utm_source=chatgpt.com)

Pero aquí viene la distinción fundamental\:

**Una GPU tiene circuitos diseñados para ejecutar cualquier red neuronal compatible. Tú estás proponiendo circuitos que sean la propia red neuronal.**

Son dos paradigmas diferentes.

## 3. ¿Cómo sería una red neuronal puramente eléctrica?

Aquí es donde tu idea se vuelve especialmente interesante.

Imagina que queremos calcular una neurona\:

$$
y=x_1w_1+x_2w_2+x_3w_3
$$

En vez de programar esas multiplicaciones, podemos aprovechar directamente dos leyes fundamentales de la electricidad\:

- Ley de Ohm: $I=V\cdot G$, donde G es la conductancia.
- Ley de Kirchhoff: las corrientes que llegan a un nodo se suman.

Podemos representar los inputs mediante voltajes y los pesos mediante conductancias eléctricas.

## Una neurona como circuito eléctrico

Modifica los voltajes y las conductancias para observar cómo el circuito calcula la salida.

---

Suma ponderada resultante

# mA

$$
=
$$

[Restablecer valores]

**No necesitamos ejecutar ninguna instrucción de multiplicación. La multiplicación ocurre por la propia naturaleza de la electricidad.**

Tampoco necesitamos ejecutar una instrucción para sumar. La corriente se suma físicamente.

Luego podríamos agregar un circuito no lineal para implementar la activación y conectar la salida a la siguiente capa de neuronas.

Este ejemplo es idealizado: representa pesos positivos y una lectura de corriente ideal. Los pesos negativos y otras operaciones requieren circuitos adicionales. Sin embargo, el principio físico es exactamente ese.

Ahora imagina millones de estos componentes funcionando simultáneamente.

Eso tiene un nombre: *Analog In-Memory Computing*\.

## 4. Las tecnologías que están haciendo exactamente esto

### A. Taalas: convertir directamente un LLM en un chip

## Taalas HC1

Presentado en febrero de 2026

Probablemente el proyecto comercial más parecido a tu descripción literal.

La filosofía de esta empresa es\:

**“The Model is The Computer”.**

En febrero de 2026 presentaron un chip que incorpora físicamente los pesos de Llama 3.1 8B en el silicio.

Parámetros del modelo

# 8.000 M

Velocidad reportada

# 17.000

tokens/s por usuario

No es simplemente una GPU optimizada para Llama: es hardware fabricado para un modelo determinado, con sus pesos incorporados en el chip.

La empresa incluso ofrece una interfaz de inferencia, que es prácticamente lo que tú describías: comunicarse con el modelo físico mediante una API.

¿El problema? No puedes cargar libremente otro modelo base ni reentrenar todos sus pesos. Admite ciertas modificaciones mediante adaptadores LoRA, y utiliza una cuantización agresiva que sacrifica parte de la calidad. Además, la velocidad anunciada corresponde a pruebas del fabricante bajo condiciones específicas.  [Taalas](https://taalas.com/the-path-to-ubiquitous-ai/?utm_source=chatgpt.com) [TrendForce](https://www.trendforce.com/insights/ai-inference-chip-architecture?utm_source=chatgpt.com) [EE Times](https://www.eetimes.com/taalas-specializes-to-extremes-for-extraordinary-token-speed/?utm_source=chatgpt.com)

Puedes ver su propuesta en [Taalas.com](https://taalas.com/)\.

### B. IBM: memorias que calculan utilizando la física

## Analog AI

Computación analógica en memoria

Los pesos se representan mediante propiedades físicas ajustables de materiales.

IBM ha desarrollado chips basados en memorias de cambio de fase (*phase-change memory*\). Estos materiales permiten modificar su conductancia eléctrica y conservarla.

En otras palabras, **el material físico almacena el peso de la red y participa directamente en el cálculo.**

Una matriz crossbar. Cada intersección contiene una conductancia que representa un peso. Las entradas se combinan físicamente para producir las salidas en paralelo.

En 2023 IBM presentó en *Nature* un chip con 35 millones de dispositivos de memoria de cambio de fase. Demostraron aplicaciones de reconocimiento y transcripción de voz.

En 2025 también se publicó una demostración de un modelo Transformer ALBERT utilizando un chip analógico de 14 nm.  [IBM Research](https://research.ibm.com/publications/an-analog-ai-chip-for-energy-efficient-speech-recognition-and-transcription?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41928-023-01035-6?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41467-025-63794-4?utm_source=chatgpt.com)

Esta tecnología se aproxima mucho a tu idea de un circuito que, además de ejecutar un modelo, eventualmente pueda modificar sus propios pesos.

### C. Intel: computadores neuromórficos

## Intel Hala Point / Loihi 2

Computación neuromórfica

Procesadores inspirados directamente en la manera en que las neuronas biológicas se comunican.

En vez de realizar constantemente multiplicaciones matriciales convencionales, estos sistemas pueden representar información mediante pulsos y activar neuronas cuando reciben determinados estímulos.

Neuronas artificiales

# 1.150 M

Procesadores Loihi 2

# 1.152

Intel presentó Hala Point en abril de 2024 y lo entregó a Sandia National Laboratories para investigación.

El inconveniente es que estas neuronas, generalmente basadas en *spiking neural networks*, no son directamente equivalentes a las utilizadas en un LLM convencional. Se necesitan arquitecturas y métodos de entrenamiento adecuados para aprovecharlas.  [Intel](https://www.intel.com/content/www/us/en/newsroom/news/intel-builds-worlds-largest-neuromorphic-system.html?utm_source=chatgpt.com) [News](https://www.sandia.gov/news/publications/hpc-annual-reports/article/advancing-neuromorphic-computing-at-the-neural-exploration-and-research-lab/?utm_source=chatgpt.com) [Lab News](https://www.sandia.gov/labnews/2024/04/18/1-15-billion-artificial-neurons-arrive-at-sandia/?utm_source=chatgpt.com)

### D. Computación fotónica: hacer cálculos con luz

## Photonic Neural Networks

Redes neuronales ópticas

Utilizan propiedades de la luz, como su amplitud, fase e interferencia, para efectuar operaciones matemáticas.

Esta línea va directamente a tu comentario de que no necesariamente tiene que ser electricidad.

La interferencia de ondas luminosas puede representar operaciones de álgebra lineal. Se pueden construir sistemas ópticos en los que la propagación de la luz efectúe multiplicaciones matriciales.

En 2024 investigadores del MIT demostraron un chip fotónico integrado capaz de ejecutar una red neuronal con componentes para operaciones lineales y no lineales.

Y en mayo de 2026 se publicó en *PNAS* una investigación que demostró entrenamiento híbrido electrónico-fotónico de arquitecturas modernas, incluyendo Transformers de más de mil millones de parámetros. El sistema utilizaba óptica para acelerar parte del proceso de aprendizaje, no la totalidad del modelo.  [Massachusetts Institute of Technology](https://news.mit.edu/2024/photonic-processor-could-enable-ultrafast-ai-computations-1202?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41566-024-01567-z?utm_source=chatgpt.com) [PNAS](https://www.pnas.org/doi/10.1073/pnas.2532022123?utm_source=chatgpt.com)

### E. Cerebras: construir circuitos gigantescos

## Cerebras Wafer-Scale Engine

Computación a escala de oblea

En vez de dividir una oblea de silicio en numerosos chips pequeños, utilizan prácticamente toda su superficie como un procesador.

Su WSE-3T, presentado como parte del sistema CS-4 en agosto de 2026, contiene\:

Transistores

# 4 billones

Núcleos optimizados para IA

# 900.000

Superficie de silicio

# 462,25 cm²

Memoria integrada

# 44 GB

Es literalmente la idea de construir circuitos eléctricos gigantescos para ejecutar modelos muy complejos, aunque mantiene la programación digital y la posibilidad de utilizar modelos diferentes.  [August 18, 2026](https://investors.cerebras.ai/news-releases/news-release-details/cerebras-unveils-cs-4-30-times-faster-gpu-based-solutions?utm_source=chatgpt.com) [Wafer-Scale AI Chip](https://www.cerebras.ai/chip?utm_source=chatgpt.com)

## 5. Entonces, ¿por qué no hemos reemplazado todas las GPU por estos sistemas?

Aquí está la parte más interesante. No es un problema de que no sepamos construir neuronas artificiales físicamente. Es un conjunto de problemas de escalabilidad, flexibilidad y entrenamiento.

### Problema 1: estamos reutilizando los circuitos

Supongamos que tenemos un modelo de 70.000 millones de parámetros.

En una GPU, una misma unidad física puede realizar millones de operaciones sucesivas sobre pesos diferentes.

En tu arquitectura más radical, si quisiéramos representar cada peso con su propio componente físico, necesitaríamos decenas de miles de millones de componentes, además de todas sus conexiones y circuitos auxiliares.

## Reutilización temporal vs. paralelización espacial

**GPU: reutilización de circuitos**

---

**Red física: componentes dedicados**

El primer sistema sacrifica tiempo a cambio de espacio. El segundo sacrifica espacio a cambio de tiempo.

Y el espacio físico en un semiconductor es costoso.

Incluso si lográramos fabricar todos esos componentes, todavía necesitaríamos distribuir las señales, sincronizar las operaciones, disipar el calor y manejar los defectos de fabricación.

### Problema 2: entrenar es mucho más difícil que ejecutar

Este es probablemente el mayor obstáculo para la versión entrenable de tu propuesta.

Una vez que tenemos los pesos de un modelo, ejecutar una inferencia es conceptualmente sencillo: propagar información a través de la red.

Pero entrenarlo requiere calcular cómo debe cambiar cada peso para reducir el error global.

$$
w_{\text{nuevo}}=w_{\text{anterior}}-\eta\frac{\partial L}{\partial w}
$$

En un circuito físico necesitaríamos que los componentes\:

- Pudieran cambiar sus pesos de manera controlada.
- Recibieran información acerca del error.
- Realizaran o aproximaran las operaciones necesarias para calcular gradientes.
- Conservaran sus nuevos valores.
- Resistieran una enorme cantidad de actualizaciones.

Un peso grabado permanentemente en silicio no puede hacer eso. Una memoria analógica ajustable sí podría hacerlo, pero presenta otros problemas.

Precisamente por esto hay líneas de investigación como *Equilibrium Propagation*, *Direct Feedback Alignment* y *Physical Neural Network Training*, que buscan diseñar formas de aprendizaje compatibles con sistemas físicos, sin depender necesariamente del backpropagation convencional.  [Nature](https://www.nature.com/articles/s41586-025-09384-2?utm_source=chatgpt.com) [APS Journals](https://journals.aps.org/prxintelligence/abstract/10.1103/qd75-znrn?utm_source=chatgpt.com) [PNAS](https://www.pnas.org/doi/10.1073/pnas.2532022123?utm_source=chatgpt.com)

### Problema 3: la física real no es exacta

En una GPU, los cálculos digitales tienen errores de redondeo definidos y relativamente predecibles.

En un computador analógico, el peso podría estar representado por una conductancia eléctrica que debería ser 0,7234, pero que en la realidad cambia ligeramente con la temperatura, el ruido, el envejecimiento y las variaciones del material.

Cuando tienes decenas o cientos de capas, esos errores pueden propagarse.

Para corregirlo necesitas calibración, conversores analógico-digitales, circuitos adicionales y entrenamiento tolerante al ruido. Todo ello consume energía y puede reducir las ventajas originales del sistema.

Este sigue siendo uno de los principales obstáculos de la computación analógica en memoria en 2026.  [Nature](https://www.nature.com/articles/s41563-026-02600-y?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41467-026-68470-9?utm_source=chatgpt.com)

### Problema 4: mover información puede ser más costoso que calcularla

Este punto es fundamental.

El cuello de botella moderno no es solamente la cantidad de operaciones que puede hacer un procesador, sino cuánto tarda y cuánta energía consume transportar los datos hasta donde deben ejecutarse.

Se conoce como *memory wall* y está relacionado con el cuello de botella de von Neumann.

**Arquitectura tradicional**

```svg
<svg viewBox="0 0 320 100" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="8" y="10" width="95" height="75" rx="8" fill="#94a3b8" fill-opacity=".16" stroke="#94a3b8" /><rect x="217" y="10" width="95" height="75" rx="8" fill="#94a3b8" fill-opacity=".16" stroke="#94a3b8" /><g fill="currentColor" font-size="12" text-anchor="middle"><text x="55" y="43">Memoria</text><text x="55" y="60">Pesos</text><text x="264" y="43">Procesador</text><text x="264" y="60">Operaciones</text></g><path d="M110 39 H208 l-8 -5 M208 39 l-8 5 M208 57 H110 l8 -5 M110 57 l8 5" fill="none" stroke="#d97706" stroke-width="2" /><text x="160" y="25" font-size="10" fill="#d97706" text-anchor="middle">Transferencias</text><text x="160" y="77" font-size="10" fill="#d97706" text-anchor="middle">Cuello de botella</text></svg>
```

---

**Computación en memoria**

Tu propuesta, al representar los pesos dentro del propio circuito, ataca precisamente ese cuello de botella.

Eliminar Python puede ahorrar cierta sobrecarga. Eliminar el transporte repetitivo de miles de millones de pesos puede significar un ahorro mucho más importante.

### Problema 5: los modelos evolucionan más rápido que los chips

Imagina que entrenamos un modelo espectacular en noviembre de 2026 y gastamos una gran cantidad de dinero convirtiéndolo en un chip dedicado.

En unos meses aparece un modelo considerablemente mejor, con otra arquitectura y otros pesos.

Una GPU puede ejecutar el nuevo modelo simplemente cargándolo en memoria. En cambio, un chip con pesos permanentemente grabados podría necesitar una nueva fabricación.

Es el costo de sacrificar flexibilidad por eficiencia.

Además, un Transformer tiene operaciones dinámicas como el mecanismo de atención, el softmax, las normalizaciones y el almacenamiento del contexto. No todo el modelo consiste en multiplicar un input por una matriz fija.

## 6. ¿En qué estado se encuentra cada tecnología actualmente?

A noviembre de 2026, el panorama que muestran las investigaciones y productos que he revisado es el siguiente\:

| Tecnología | Qué implementa físicamente | Madurez |
|--------|--------|--------|
| GPU / TPU | Operaciones matemáticas neuronales | Comercial masiva |
| Cerebras | Computación y memoria a gran escala | Comercial |
| Taalas | Un modelo específico con pesos incorporados | Comercial temprana |
| FPGA | Circuitos neuronales digitales reconfigurables | Comercial, especializada |
| IBM Analog AI | Pesos y cálculos mediante materiales físicos | Prototipos avanzados |
| Intel Loihi | Neuronas y comunicación mediante pulsos | Investigación avanzada |
| Computación fotónica | Operaciones matemáticas mediante luz | Prototipos y aplicaciones tempranas |
| Redes físicas autoentrenables | Computación y adaptación física de pesos | Investigación experimental |

Son enfoques complementarios, no necesariamente competidores. Las cifras de velocidad y eficiencia de cada uno no se pueden comparar directamente sin controlar el modelo, la precisión, el consumo total y la tarea realizada.

## 7. La prueba de concepto más espectacular ya existe en la naturaleza

El cerebro humano.

Neuronas biológicas aproximadas

# 86.000 millones

Consumo energético aproximado

# 20 W

El cerebro no tiene Python, C++, CUDA, ni un procesador central recorriendo cada neurona.

La estructura física es el sistema computacional. Sus conexiones participan tanto en el almacenamiento de información como en su procesamiento. Y esas conexiones pueden modificarse mediante mecanismos biológicos de plasticidad.

El cerebro tampoco ejecuta Transformers ni utiliza necesariamente un equivalente exacto del backpropagation. Por eso no es correcto comparar directamente sus neuronas, sinapsis y consumo con los parámetros y operaciones de un LLM.

Pero sí demuestra que es físicamente posible construir sistemas computacionales extraordinariamente complejos, adaptativos, distribuidos y energéticamente eficientes.

## 8. ¿Hacia dónde creo que va todo esto?

Creo que podemos pensar en cuatro generaciones conceptuales de computación para inteligencia artificial.

**Generación 1 — Computador convencional**

Hardware general que simula redes neuronales.

**Generación 2 — Acelerador neuronal**

Hardware construido específicamente para ejecutar operaciones neuronales.

**Generación 3 — Modelo físico**

La arquitectura y los pesos forman parte del propio hardware.

**Generación 4 — Materia computacional adaptativa**

El propio sistema físico procesa, aprende y modifica sus propiedades.

Esta clasificación es una manera conceptual que propongo para ordenar las tecnologías, no una clasificación académica oficial.

Actualmente tenemos la segunda generación completamente establecida, la tercera comenzando a comercializarse y la cuarta en investigación.

La arquitectura futura podría ser híbrida: utilizar luz para operaciones matriciales, materiales resistivos para almacenar pesos, circuitos digitales para operaciones de alta precisión y mecanismos físicos de aprendizaje para modificar conexiones.

## 9. Si quisieras profundizar académicamente en esto

Los términos más relevantes para investigar tu idea son los siguientes\:

| Campo de investigación | Qué buscar |
|--------|--------|
| Physical Neural Networks | Redes neuronales implementadas en sistemas físicos |
| Analog Computing | Computación mediante fenómenos físicos continuos |
| In-Memory Computing | Computación dentro de la propia memoria |
| Memristive Neural Networks | Sinapsis eléctricas programables |
| Neuromorphic Computing | Hardware inspirado en el cerebro |
| Photonic Computing | Computación mediante luz |
| Equilibrium Propagation | Aprendizaje basado en estados físicos de equilibrio |
| Hardware-Software Co-Design | Diseño conjunto del modelo y su sustrato físico |
| Non-Von Neumann Architecture | Alternativas a la arquitectura computacional tradicional |

Especialmente te recomendaría tres lecturas\:

- [Training of physical neural networks — Nature, 2025](https://www.nature.com/articles/s41586-025-09384-2)\.
- [The path to ubiquitous AI — Taalas, 2026](https://taalas.com/the-path-to-ubiquitous-ai/)\.
- [Streamlined optical training of large-scale modern deep learning architectures — PNAS, 2026](https://doi.org/10.1073/pnas.2532022123)\.

---

## Mi conclusión

Lo más interesante de lo que estás proponiendo no es eliminar Python, C++ o el lenguaje máquina. Es **eliminar la necesidad de simular matemáticamente un fenómeno cuando podemos construir un sistema físico que lo realiza de forma natural**\.

Es la diferencia entre programar un computador para calcular cómo se comportan las ondas en un recipiente con agua y simplemente tener el recipiente con agua y aprovechar el comportamiento de sus ondas para resolver un problema.

En el primer caso, estamos calculando la física.

En el segundo caso, estamos utilizando la física para calcular.

Tu intuición apunta a ese segundo paradigma. No solo es viable en determinadas condiciones, sino que es una de las fronteras activas de investigación en inteligencia artificial y computación.

La gran pregunta que todavía no está resuelta a escala de los modelos más avanzados es cómo construir un sistema físico que combine simultáneamente **capacidad masiva, precisión, flexibilidad, aprendizaje y eficiencia energética**\.

Quien consiga resolver esas cinco cosas conjuntamente podría cambiar fundamentalmente la manera en que construimos computadores.

![每秒12000 tokens吞吐：Taalas集群跑DeepSeek R1创速度纪录|芯片_新浪财经_新浪网](https://images.openai.com/static-rsc-4/fr5ouoU3uwtIlko3MDjU-t7eVP_2bqQO1WQbh3LQNmLmWLTeqJx2Zc04IW5-kdB1MdWfzAS-mBhOJ3M_yJJmNV_Nyl0jGl-r79U9P8L7QAQlmqJKbEAactJVs_bfNguedbkHATwmozmT_xa0POyfIVuknNc3_FhX3lWo6MRZKH6v-tc_y0KaFMF3RLumXDh_?purpose=fullsize)

![IBM’S AI Chip May Find Use in Generative AI - IEEE Spectrum](https://images.openai.com/static-rsc-4/O0eks-dvGDp4IvUG7rIP72n9MemuUTiQhgVQ-AqzsnxyCdRct53moyB13pPwoYPVcltWdpyDLnM-8SBWvBRZYslnzWRAmupgF8WYJSK3ndzsUXnYxzlqpxbK22qnse0VO5YwR3jCCX3fT9m-3TOFQRRp6egr-9NwIGmcpnzmQcNdeOkFpZvtZUo7wmTUkzcz?purpose=fullsize)

![Intel Aims for Efficient Brain-Scale Neuromorphic AI Research with the Loihi 2-Powered Hala Point - Hackster.io](https://images.openai.com/static-rsc-4/p-wp-dJlA5pzDEMTrSnTeZ5aPEx2cLph8rEZjxWnHQla31j2OyWCqkvT53kXeQRt_5DuzSTm0wntsdBgG_YPF3h1yg-aJHFKrOMfUR_Cjv0yLhbnMqM3awBjZ7nout_euYKBS0l0MExDVwhwIviMWKLUel4eyYggvCDDArUDuGW9qUrVDDDux0teUrZG5VNC?purpose=fullsize)

![Single-chip photonic deep neural network with forward-only training - Nature Photonics | MIT Center for Quantum Engineering](https://images.openai.com/static-rsc-4/5gFlj6kjzasHOss_akoXSNQm4xONAWtdB3kIGSxmG01HOV4mk7QbXuE97SFO157TKG9k16A3sMMDHvm5ermx0c4PtMUKjHQZESFfV-E8-OGD2PE0H9CHpwXDkIMajugSYycH1IE0eZ24CoEbT1W843_L7PLLtPShvjLGM30xDmOfMGzcs_cIrbyocySjTJ55?purpose=fullsize)

![Product - Chip - Cerebras](https://images.openai.com/static-rsc-4/y6PrAMAj0Z2qsuRlxRB81EBZ59QCAXpsDQoY4UAzd7Q_2c6cXR65BZCa0bFYCPiO98q4m96SplvdrRInOarUaJ0OHtB-Qa2gW2yQgaGgEqR2lArtVUuckBWsj4hFbcP2CASPwpM5ZL3txYISpMkPlke3xezQt02Ra0HYxSCr9XDx0mAM_tJoTvZCV94fMQ1I?purpose=fullsize)

![3d render of human brain isolated on transparent background](https://images.openai.com/static-rsc-4/qNCVFDJZYw3bgW8OCd4Adjjx-3XgE_bQdiVUrc78Hr-7Bw2bXm2WNbZ6ZgIrelBsyA34a1_mLJUVnuAbkBMmaPoGhs5AmWJRUmqoR7eaKJJMZOjxouR5uPMpCf4zXfw_eWKVRqvyX8_raePYfTSaH1uOLZnlMQH2be2tC9xbumwpdlJBM-Qb8ykQk5k0kVdN?purpose=fullsize)

---

# you asked

message time: 2026-11-25 23:50:26

Is there no paper or research trying to review or unify all of these ideas into a single paradigm, to understand what are the pros and cons of each technology, maybe model this as a theoretical framework that can encompass all of them, and could potentially lead to a abstracted idealized theoretical model that can take advantage of each option somehow if developed appropriately? Be precisa and accurate

---

# chatgpt response

I’ll look for review papers and formal frameworks separately, then check how much they actually unify—physical computation, learning, hardware trade-offs, and heterogeneous architectures.

Yes. And after looking at the academic literature, I found two papers that are remarkably close to what you are describing: one explicitly attempts to develop a **general mathematical theory of physical computation**, and another attempts to unify the different physical implementations of neural computing into a common comparative framework.

However, there is an important distinction between four research objectives\:

- **Unifying the physics\:** describing different physical computing substrates using common mathematical abstractions.
- **Unifying the engineering\:** systematically comparing energy, latency, precision, scalability, memory and programmability.
- **Unifying the learning\:** developing training mechanisms that work across different physical systems.
- **Unifying the architecture\:** constructing heterogeneous computing systems that automatically exploit the most advantageous physical substrate for each computational task.

There is substantial research in all four directions. What I have not found is a mature, experimentally validated theory that successfully solves all four simultaneously.

## 1. The papers closest to your exact idea

### 1.1. Toward a formal theory for computing machines made out of whatever physics offers (2023)

## Toward a formal theory for computing machines made out of whatever physics offers

Herbert Jaeger, Beatriz Noheda &amp; Wilfred G. van der Wiel

Nature Communications · 2023

DOI: 10.1038/s41467-023-40533-1

[Read the open-access paper](https://www.nature.com/articles/s41467-023-40533-1)

**This is probably the closest philosophical and mathematical match to your proposal.**

The authors argue that classical Turing-machine theory is insufficient as an engineering framework for systematically designing computers that exploit arbitrary physical phenomena.

They propose an alternative framework called **Fluent Computing (FC)**\.

Instead of starting with abstract symbolic operations and finding physical mechanisms that implement them, they start with physical dynamical systems and construct progressively more abstract mathematical descriptions of their computational behavior.

Traditional approach

Abstract algorithm

Logic and instructions

Circuit architecture

Physical substrate

Fluent Computing

Abstract computation

Compositional systems

Dynamical models

Physical phenomena

Conceptual illustration of the top-down versus bottom-up approaches.

The proposed theory combines two intellectual traditions: the compositional structure of algorithmic computation and the continuously evolving dynamical systems of cybernetics.

The objective is to develop an abstraction hierarchy sufficiently general to describe unconventional physical computers, while retaining enough structure to engineer complex systems systematically.

The paper is explicitly motivated by the possibility of combining a wide diversity of physical mechanisms, much as biological evolution has done with the brain.  [Nature](https://www.nature.com/articles/s41467-023-40533-1?utm_source=chatgpt.com) [UT Research Info System](https://ris.utwente.nl/ws/portalfiles/portal/356884323/s41467-023-40533-1.pdf?utm_source=chatgpt.com)

**Limitation\:** it is a foundational research proposal, not a complete universal theory with a working compiler, hardware optimizer or demonstrated large-scale implementation.

### 1.2. Beyond Silicon: Materials, Mechanisms, and Methods for Physical Neural Computing (2026)

## Beyond Silicon: Materials, Mechanisms, and Methods for Physical Neural Computing

Stefan Fischer, Nihat Ay, Olaf Landsiedel et al.

IEEE Access · 2026 · Volume 14, pp. 72578–72612

DOI: 10.1109/ACCESS.2026.3691683

[Read the paper](https://doi.org/10.1109/ACCESS.2026.3691683)

This is the closest match to your request for a **systematic review and comparison of different physical computing technologies**\.

The paper encompasses memristive devices, photonic circuits, mechanical metamaterials, microfluidic networks, chemical reaction systems and living neural tissue.

It attempts to unify the field by identifying common neural computational primitives, mapping those primitives to different physical mechanisms, comparing training and architectural strategies, and proposing a preliminary benchmarking methodology.

Its conclusion is particularly relevant to your hypothesis: **different physical substrates occupy complementary operating regimes rather than one substrate being universally superior.**  [University of Luebeck](https://research.uni-luebeck.de/en/publications/beyond-silicon-materials-mechanisms-and-methods-for-physical-neur/?utm_source=chatgpt.com) [Tore TUHH](https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/032b2427-2fdc-4fc6-96ac-ff209a1fcb48/content?utm_source=chatgpt.com)

That is precisely the justification for investigating heterogeneous systems that combine multiple physical computing mechanisms.

**Limitation\:** it provides a taxonomy and a first-order comparative framework, not a general optimization theory capable of deriving the optimal heterogeneous architecture for an arbitrary machine-learning problem.

Together, these two papers provide an excellent starting point: the first approaches your question from theoretical computer science and dynamical systems, while the second approaches it from physics, materials science and engineering.

### 1.3. Heterotic Computing: Past, Present and Future (2015)

## Heterotic computing: past, present and future

Viv Kendon, Angelika Sebald &amp; Susan Stepney

Philosophical Transactions of the Royal Society A · 2015

DOI: 10.1098/rsta.2014.0225

[Read the paper](https://doi.org/10.1098/rsta.2014.0225)

This paper is arguably the most direct match to the **heterogeneous architecture** part of your question.

The authors define *heterotic computing* as the combination of two or more computational systems such that their combination provides an advantage over using the individual substrates separately.

Rather than looking for the best universal computing substrate, the research investigates how fundamentally different forms of computation can complement each other.  [PubMed](https://pubmed.ncbi.nlm.nih.gov/26078342/?utm_source=chatgpt.com) [Pure York](https://pure.york.ac.uk/portal/en/publications/heterotic-computing-past-present-and-future/?utm_source=chatgpt.com) [University of York](https://www-users.york.ac.uk/~ss44/bib/ss/nonstd/kavli-paper.htm?utm_source=chatgpt.com)

It was part of a Royal Society theme issue specifically dedicated to exploiting hybrid computational devices.

There is also a companion theoretical paper\:

**Abstraction/Representation Theory for Heterotic Physical Computing** — Horsman (2015).

[DOI: 10.1098/rsta.2014.0224](https://doi.org/10.1098/rsta.2014.0224)

This develops a rigorous mathematical framework for the relationship between physical computing devices, abstract computation and hybrid systems.  [PubMed](https://pubmed.ncbi.nlm.nih.gov/26078343/?utm_source=chatgpt.com) [PubMed](https://pubmed.ncbi.nlm.nih.gov/26078343/?utm_source=chatgpt.com)

The combination of **Fluent Computing, Heterotic Computing and Abstraction/Representation Theory** is probably the most relevant existing theoretical foundation for what you are envisioning.

## 2. Other papers that complete the picture

These are not simply papers about individual hardware technologies. Each addresses a different part of the missing general framework.

| Paper | Contribution |
|--------|--------|
| [When does a physical system compute? (2014)](https://doi.org/10.1098/rspa.2014.0182) | Formal definition of the relationship between physical evolution and abstract computation.  [PubMed](https://pubmed.ncbi.nlm.nih.gov/25197245/?utm_source=chatgpt.com) [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4123767/?utm_source=chatgpt.com) |
| [Physics for neuromorphic computing (2020)](https://doi.org/10.1038/s42254-020-0208-2) | Comparative review of photonics, spintronics, resistive materials and other physical mechanisms. *Nature Reviews Physics*\.  [Nature](https://www.nature.com/articles/s42254-020-0208-2?utm_source=chatgpt.com) |
| [Deep physical neural networks trained with backpropagation (2022)](https://doi.org/10.1038/s41586-021-04223-6) | General training methodology for controllable physical systems, experimentally demonstrated with optical, mechanical and electronic platforms. *Nature*\.  [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8791835/?utm_source=chatgpt.com) [DOI](https://doi.org/10.1038/s41586-021-04223-6?utm_source=chatgpt.com) |
| [Learning Without Neurons in Physical Systems (2023)](https://doi.org/10.1146/annurev-conmatphys-040821-113439) | General principles for autonomous learning through local physical rules.  [Annual Reviews](https://www.annualreviews.org/content/journals/10.1146/annurev-conmatphys-040821-113439?utm_source=chatgpt.com) |
| [Physical computing: a category theoretic perspective on physical computation and system compositionality (2024)](https://doi.org/10.1088/2632-072X/ad6051) | Uses category theory to formalize physical computation and the composition of computational systems.  [DOI](https://doi.org/10.1088/2632-072X/ad6051?utm_source=chatgpt.com) |
| [Is stochastic thermodynamics the key to understanding the energy costs of computation? (2024)](https://arxiv.org/abs/2311.17166) | Connects energy, time, space, accuracy and physical constraints in computation.  [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11551414/?utm_source=chatgpt.com) |
| [Training of physical neural networks (2025)](https://doi.org/10.1038/s41586-025-09384-2) | Reviews substrate-independent and substrate-specific physical learning methodologies. *Nature*\.  [Nature](https://www.nature.com/articles/s41586-025-09384-2?utm_source=chatgpt.com) |
| [Deep learning software stacks for analogue in-memory computing-based accelerators (2025)](https://doi.org/10.1038/s44287-025-00187-1) | Examines the software and hardware abstractions required to deploy models on heterogeneous analog-digital architectures.  [Nature](https://www.nature.com/articles/s44287-025-00187-1?utm_source=chatgpt.com) |

A particularly important result comes from the 2022 Nature paper by Wright et al. Their methodology does not require the physical system to mimic conventional neural-network layers mathematically.

That means we could potentially stop asking how to implement an existing neural network using a new physical substrate and instead ask **what kind of neural network naturally emerges from the computational capabilities of that substrate.**

That is a much more fundamental change.

## 3. What would a truly unified theoretical framework look like?

I would distinguish between the existing research above and the following mathematical synthesis, which I am proposing here to illustrate how your idea could be formalized. It is not an established unified theory.

### Level 1 — A universal abstraction for physical computation

Suppose we represent any physical computational unit as a controlled dynamical system\:

$$
\frac{d\mathbf{s}}{dt}
=F_p(\mathbf{s},\mathbf{u},\boldsymbol{\theta},t)
$$

$$
\mathbf{y}=G_p(\mathbf{s},\boldsymbol{\theta})
$$

Where\:

- $\mathbf{s}$\: internal physical state.
- $\mathbf{u}$\: external input.
- $\boldsymbol{\theta}$\: configurable physical parameters.
- $F_p$\: physical evolution law.
- $G_p$\: measurement or readout function.
- $p$\: choice of physical substrate.

For discrete or stochastic systems, we would extend this representation to discrete transition functions or probabilistic transition kernels.

The important point is that this abstraction does not require the underlying physical mechanism to be electronic.

| Substrate | Physical state | Governing mechanism |
|--------|--------|--------|
| Digital electronics | Binary-encoded states | Discrete logical transitions |
| Analog electronics | Voltage and current | Circuit differential equations |
| Photonics | Electromagnetic fields | Maxwell's equations |
| Memristive systems | Conductance and internal material states | Charge transport and material dynamics |
| Spintronics | Magnetization | Magnetization dynamics |
| Mechanical systems | Position and deformation | Classical mechanics |
| Chemical systems | Molecular concentrations | Reaction-diffusion equations |
| Biological systems | Electrochemical states | Biological dynamics and plasticity |

At this abstraction level, all of these can be treated as different families of physical computational operators.

Instead of fundamentally defining a neural layer as

$$
\mathbf{y}=\sigma(W\mathbf{x}+\mathbf{b}),
$$

we could define it more generally as

$$
\mathbf{y}=\Phi_{p,\theta}(\mathbf{x}),
$$

where $\Phi_{p,\theta}$ describes the measured input-output behavior of a particular physical system, including its encoding and decoding.

For systems with memory, the operator must additionally depend on internal state or input history.

A conventional neural network then becomes a special case of a much larger class of physical computational networks.

### Level 2 — A common characterization of computational capabilities

Every physical operator could be characterized by a resource and performance profile.

$$
\mathcal{C}(\Phi)=
(E,T,A,M,\epsilon,P,R,\ldots)
$$

For example, energy, latency, physical area, memory capacity, computational error, programmability and reliability.

A qualitative comparison might look like this\:

| Technology | Potential strengths | Principal limitations |
|--------|--------|--------|
| Digital CMOS | Precision, control, programmability | Data movement and switching costs |
| Hardwired digital networks | Fixed-model throughput | Limited model flexibility |
| Analog in-memory | Matrix operations and weight locality | Noise, precision and write characteristics |
| Photonics | Linear transformations, bandwidth | Conversion, integration, storage and nonlinear operations |
| Neuromorphic | Sparse temporal and event-driven computation | Training and application compatibility |
| Spintronics | Nonvolatile storage, stochastic dynamics | Device variability and integration |
| Mechanical | Embodied computation, direct sensor processing | Bandwidth and integration density |
| Chemical | Molecular sensing, massively parallel reactions | Readout, control and often slow dynamics |

This is a qualitative synthesis, not a quantitative benchmark or a universal ranking. Actual performance depends on implementation, problem size and required accuracy.

The 2026 *Beyond Silicon* review takes meaningful steps toward precisely this kind of characterization.

### Level 3 — Compositionality between physical systems

This is where things become considerably more interesting.

We would no longer require an entire neural network to use the same computational substrate.

## Illustrative heterogeneous physical neural network

Conceptual architecture, not a demonstrated optimal system. Every transition has its own physical, energetic and informational cost.

Mathematically, a simplified serial version would be\:

$$
\mathcal{N}=
\Phi_{p_n,\theta_n}
\circ I_{n-1}
\circ\cdots\circ
I_1
\circ\Phi_{p_1,\theta_1}
$$

Here $I_i$ represents the interface between two physical substrates.

This interface is critical. It might represent a conversion from optical signals to electrical signals, continuous values to digital numbers, or asynchronous events to numerical tensors.

**A heterogeneous architecture is beneficial only when its computational advantages exceed the cost of connecting its heterogeneous parts.**

Category theory, particularly the 2024 paper mentioned above, provides one possible mathematical language for understanding such compositional structures. Dynamical systems theory supplies another.

### Level 4 — Joint optimization of physics, architecture and learning

This is potentially the largest research opportunity.

Normally, in machine learning, we optimize the parameters of a predetermined mathematical architecture\:

$$
\theta^*=\arg\min_\theta
\mathcal{L}(f_\theta(X),Y)
$$

But in your proposed paradigm, we would optimize considerably more\:

$$
\boxed{
\min_{\mathcal{G},\,\mathbf{p},\,\boldsymbol{\theta},\,\mathbf{I}}
\left(
\mathcal{L},E,T,A,C
\right)
}
$$

Where\:

| Variable | What we optimize |
|--------|--------|
| $\mathcal{G}$ | Computational architecture and topology |
| $\mathbf{p}$ | Physical substrate assigned to each component |
| $\boldsymbol{\theta}$ | Trainable physical and mathematical parameters |
| $\mathbf{I}$ | Interfaces between substrates |
| $\mathcal{L}$ | Machine-learning task loss |
| $E$ | Energy consumption |
| $T$ | Execution time |
| $A$ | Physical area or volume |
| $C$ | Manufacturing and operational cost |

Subject to physical feasibility, reliability, bandwidth, thermal and other constraints.

This is a multi-objective optimization problem. Rather than producing one universally optimal computer, it would generally produce a **Pareto frontier** of architectures that are optimal under different requirements.

## Illustrative architecture optimization

Potentially optimal architectures

Suboptimal architectures

Synthetic illustration of an energy–accuracy trade-off, not experimental data.

This could be considered an extension of Neural Architecture Search (NAS), except that the search space would include not only mathematical architectures but also **the physical laws used to implement their computations.**

The objective would be to discover architectures that are simultaneously good learning systems and good physical machines.

## 4. Has anyone actually implemented parts of this vision?

Yes. There are several particularly relevant examples.

### ACCEL — combining photonic and electronic analog computation

Nature, 2023

[All-analog photoelectronic chip for high-speed vision tasks](https://doi.org/10.1038/s41586-023-06558-8)

The researchers combined optical feature extraction with electronic analog computation, directly using photocurrents for subsequent processing instead of introducing an intermediate analog-to-digital conversion.

Reported computing speed

# 4.55 POPS

Reported energy efficiency

# 74.8 POPS/W

These are the authors' experimental, task-specific system metrics, not equivalent to general-purpose GPU performance.

Nevertheless, this is a real demonstration that combining different physical mechanisms while carefully designing their interface can produce substantial advantages.  [Nature](https://www.nature.com/articles/s41586-023-06558-8?utm_source=chatgpt.com) [PubMed](https://pubmed.ncbi.nlm.nih.gov/37880362/?utm_source=chatgpt.com) [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10620079/?utm_source=chatgpt.com)

### Legno — a compiler for physical dynamical systems

ASPLOS, 2020 · MIT research

[Noise-Aware Dynamical System Compilation for Analog Devices with Legno](https://people.csail.mit.edu/sachour/docs/asplos20-legno.pdf)

This research is particularly relevant from a computer science perspective.

The compiler takes a mathematical dynamical system and a specification of programmable analog hardware, then generates a configuration that allows the hardware to realize the intended dynamics.

It accounts for physical limitations, including noise and connectivity.

It is an early example of what a compiler targeting physical behavior rather than conventional machine instructions can look like. Its scope, however, is programmable analog devices rather than arbitrary heterogeneous physical substrates.  [MIT CSAIL People](https://people.csail.mit.edu/sachour/docs/asplos20-legno.pdf?utm_source=chatgpt.com) [MIT Open Scholarship](https://dspace.mit.edu/entities/publication/7a768fa9-4977-4405-b44a-d767a1c3b103?utm_source=chatgpt.com)

### Physics-Aware Training — learning through physical systems

Nature, 2022

[Deep physical neural networks trained with backpropagation](https://doi.org/10.1038/s41586-021-04223-6)

The researchers use the actual physical system for forward computation and a differentiable digital model to estimate gradients for training.

This separates the underlying physics from the training interface and provides a relatively general learning methodology.

It still depends on digital computation for the backward pass, so it does not solve the problem of fully autonomous physical learning.  [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8791835/?utm_source=chatgpt.com)

## 5. What is actually missing from the literature?

Based on the papers I found, I would characterize the research landscape as follows.

| Research objective | State of research |
|--------|--------|
| General definition of physical computation | Established formal proposals |
| Substrate-independent mathematical representation | Multiple theoretical frameworks |
| Comparison across physical technologies | Published surveys and preliminary benchmarks |
| Mathematical compositionality | Formal theoretical research |
| Universal physical learning mechanisms | Partial solutions and experiments |
| Thermodynamic resource modeling | Active theoretical research |
| Automatic compilation into physical devices | Demonstrated for restricted hardware classes |
| Heterogeneous physical neural networks | Experimental demonstrations |
| Joint discovery of optimal physical substrates, architectures and training rules | Partial co-design methods; no comprehensive solution identified |
| General-purpose implementation at frontier AI scale | Not established |

The major missing piece is not necessarily another abstraction for computation alone. Several such abstractions already exist.

It is a framework that is simultaneously\:

- **Expressive\:** capable of modeling fundamentally different physical systems.
- **Compositional\:** capable of combining them while tracking the resulting behavior and errors.
- **Resource-aware\:** capable of predicting actual energy, latency, precision and physical costs.
- **Trainable\:** capable of optimizing the parameters of those systems.
- **Constructive\:** capable of deriving physically realizable architectures from abstract computational requirements.

A mathematical framework that merely proves that all these systems can compute is insufficient. We already know that many fundamentally different systems can implement universal computation.

The interesting problem is establishing **which physical system can perform which computation most efficiently, under which constraints, and in combination with which other systems.**

That is a question about computational complexity, thermodynamics, information theory, learning theory, dynamical systems and architecture simultaneously.

## 6. The intellectual paradigm you are describing

Conceptual synthesis of the disciplines needed for the proposed paradigm.

If I were investigating this as an academic research question, I would formulate it as\:

> Can we develop a substrate-independent, compositional and resource-aware theory of physical computation that enables the joint optimization of computational architectures, physical substrates and learning algorithms?

A possible research title would be\:

**Toward a Unified Theory of Heterogeneous Physical Neural Computation: Compositionality, Learning and Thermodynamic Optimization.**

I would not claim that this is an entirely novel research direction. Much of its theoretical foundation already exists, and establishing the novelty of a specific contribution would require a more exhaustive literature review.

## 7. Recommended reading order

If you are seriously interested in exploring this, I would prioritize these six papers, in this order.

| Order | Paper | Why |
|--------|--------|--------|
| 1 | [Fluent Computing — Jaeger et al., 2023](https://doi.org/10.1038/s41467-023-40533-1) | The general theoretical vision |
| 2 | [Beyond Silicon — Fischer et al., 2026](https://doi.org/10.1109/ACCESS.2026.3691683) | The technological landscape and comparisons |
| 3 | [Heterotic Computing — Kendon et al., 2015](https://doi.org/10.1098/rsta.2014.0225) | Combining fundamentally different substrates |
| 4 | [Category-theoretic physical computing, 2024](https://doi.org/10.1088/2632-072X/ad6051) | Mathematical composition |
| 5 | [Training of Physical Neural Networks, 2025](https://doi.org/10.1038/s41586-025-09384-2) | General learning mechanisms |
| 6 | [Stochastic Thermodynamics of Computation, 2019](https://arxiv.org/abs/1905.05669) | Fundamental physical resource costs |

There is also an [extended version of the Fluent Computing paper](https://arxiv.org/abs/2307.15408), which is worth reading for a more detailed theoretical treatment.

---

**My assessment\:** your idea sits at the intersection of three existing research paradigms\:

- **Fluent Computing** — how to abstract computation from arbitrary physics.
- **Heterotic Computing** — how to combine different physical computational systems.
- **Physical Neural Computing** — how to exploit and train the resulting systems for intelligence.

What you are proposing is effectively their integration under a common optimization framework.

The literature search was targeted rather than an exhaustive systematic review, and some publisher full texts were inaccessible, so I cannot establish that no more comprehensive framework exists as of November 2026. The mathematical synthesis above is illustrative, not a published or validated theory.

Nevertheless, there is a compelling distinction between today's dominant paradigm and the one you are imagining\:

Today, we primarily design algorithms and subsequently optimize hardware to execute them.

Under this alternative paradigm, **the algorithm, the computational architecture and the physical substrate would all become jointly optimizable variables of the same problem.**

---

# you asked

message time: 2026-11-25 23:50:27

Yes, that’s exactly the ideas I was aiming for. A Pareto-optimal frontier, decision-maker facing optimal combination, or paradigm/problem/architecture-focused combination of the physical properties, computational properties, dynamics properties, architecture properties, and learning task properties: everything unified under a single theoretical framework (and I focus on theoretical since I don’t currently have access to too many resources). The idea could be very well start from understanding all the current definitions, paradigms, and frameworks proposed, and simply unify them or review all of them and propose a comprehensive definition that could even go beyond what you describe (e.g., adding biological factors, chemical factors, modern computational factors, etc.). What do you think is worth exploring (either as unifying theory or as a slight new focus on a theory of heterogeneous physical computation or beyond)? Be precise and accurate

---

# chatgpt response

I’ll focus on what could be a defensible theoretical contribution with limited experimental resources, and check the adjacent literature so the proposed novelty is not just a relabeling of existing work.

I think this is worth exploring as a serious theoretical research program. However, after looking more closely at the adjacent literature, I would refine the direction substantially. There are already stronger mathematical foundations for your idea than our previous discussion suggested.

In particular, I found an existing mathematical theory of co-design that explicitly addresses compositionality, functionality, resource consumption and Pareto-optimal configurations. Combined with recent developments in physical computing, it provides a potentially excellent starting point.

I would distinguish between two possible ambitions\:

- **The grand ambition\:** a general theory of computation that encompasses artificial, physical, chemical, biological and hybrid computational systems.
- **The tractable research contribution\:** a substrate-independent theory that characterizes, compares, composes and optimizes computational systems according to their task-specific capabilities and physical resource requirements.

I would pursue the second as the first formal contribution, while using the first as the long-term intellectual motivation.

The central research question I find most compelling is\:

> Given a computational or learning task, a collection of physically realizable computational mechanisms, and a set of resource constraints and preferences, can we characterize the space of feasible computational systems and derive its Pareto-optimal architectures, without restricting ourselves to a particular physical substrate or computational paradigm?

This is more than a theory of neural network hardware. It is potentially a theory of **task-conditioned physical computational design**\.

# 1. First, what already exists?

Before proposing something new, it is essential to understand exactly how much of this problem has already been formalized.

## 1.1. The mathematical theory of co-design — an especially important discovery

## A Mathematical Theory of Co-Design

Andrea Censi · 2015–2016

[Read the paper](https://arxiv.org/abs/1512.08055)

[Associated research program](https://co-design.science/papers/)

This is probably the single most important addition to the literature we discussed earlier.

Censi formalizes engineering design problems using partially ordered spaces of functionalities and resources, together with a space of possible implementations and a feasibility relation.

The objective is to find the minimal resources necessary to provide a specified functionality. In general, the result is an antichain representing a Pareto frontier.

Under specific monotonicity and continuity conditions, these design problems can be composed, including systems with feedback.  [arXiv](https://arxiv.org/abs/1512.08055?utm_source=chatgpt.com) [co-design.science](https://co-design.science/papers/?utm_source=chatgpt.com)

This means that a general theory connecting\:

- Functionality;
- Physical implementations;
- Resource requirements;
- Compositionality;
- Pareto optimization;

**already exists at an abstract engineering level.**

That is important for establishing novelty. Simply proposing multi-objective optimization over physical computing architectures would not, by itself, constitute a fundamentally new mathematical theory.

But Censi's theory does not specifically establish how to characterize arbitrary physical computational substrates in terms of their dynamics, computational expressivity, learnability, thermodynamic properties and representational capabilities.

That connection is where I would investigate a contribution.

## 1.2. The other foundational research programs

| Research program | What it already provides | What you could investigate beyond it |
|--------|--------|--------|
| **Abstraction/Representation Theory** | Formal relationship between physical evolution and abstract computation | Resource-aware and task-conditioned physical representations |
| **Fluent Computing** | Abstractions for computing with arbitrary physical phenomena | Constructive architecture selection and optimization |
| **Heterotic Computing** | Combining different computational substrates | Quantitative conditions under which combinations are advantageous |
| **Mathematical Co-Design** | Compositional functionality–resource optimization | Physical dynamics, information processing and learning-specific functionality |
| **Stochastic Thermodynamics of Computation** | Physical costs and limits of information processing | Integration with architecture, learning and engineering objectives |
| **Physical Neural Computing** | Substrate-specific neural mechanisms and training | Generalization beyond neural architectures |
| **Physical Reservoir Computing** | Substrate-independent measures of dynamical computing capabilities | Extension beyond reservoirs to general computational systems |
| **Hardware–Software Co-Design** | Joint optimization of algorithms and hardware | Expansion beyond predefined accelerator and algorithm families |

These fields are not mutually exclusive. Some of their underlying mathematics overlaps substantially.

For example, the 2024 category-theoretic framework for physical computing explicitly develops compositional representations of physical computational systems and discusses possible extensions to biological systems.  [DOI](https://doi.org/10.1088/2632-072X/ad6051?utm_source=chatgpt.com)

The 2024 paper *Is stochastic thermodynamics the key to understanding the energy costs of computation?* explicitly identifies integrating physical energy costs with traditional computational complexity as an important research direction. It considers both engineered and biological computation.  [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11551414/?utm_source=chatgpt.com)

## 1.3. A particularly relevant development in 2026

## phys-MCP: A Control Plane for Heterogeneous Physical Neural Networks

Stefan Fischer, Maliheh Hariri &amp; Sebastian Otte · May 2026 · arXiv preprint

[Read the preprint](https://arxiv.org/abs/2605.04256)

This research proposes a shared control architecture for heterogeneous physical neural networks, including chemical, biological, photonic, memristive and mechanical substrates.

It develops a capability model that preserves substrate-dependent properties such as timing, plasticity, resetability and input/output modalities. The authors also report a prototype integrating different backend classes and a biological neural computing interface.  [arXiv](https://arxiv.org/abs/2605.04256?utm_source=chatgpt.com)

This is close enough to your proposal that I would consider it mandatory reading.

However, its primary contribution is an operational integration and orchestration architecture, rather than a general mathematical theory of the feasible and Pareto-optimal combinations of physical computational systems.

The distinction is important: **being able to connect heterogeneous physical computers is not the same as knowing which heterogeneous computer should be constructed for a particular problem.**

## 1.4. Someone has already applied mathematical co-design to AI processors

Another particularly important paper appeared in June 2026\:

## Uncertainty-Aware End-to-End Co-Design of Neural Network Processors: From Training and Mapping to Fabrication

Yuyang Du, Yujun Huang &amp; Gioele Zardini · 2026 · arXiv preprint

[Read the preprint](https://arxiv.org/abs/2606.04850)

The authors use monotone co-design theory to jointly model network training, hardware mapping, semiconductor fabrication and computational resource allocation. They explicitly incorporate uncertainty and recover Pareto-optimal designs.

The same research group is also investigating probabilistic co-design, task-driven heterogeneous systems, compositional optimization and design phase diagrams.  [arXiv](https://arxiv.org/abs/2606.04850?utm_source=chatgpt.com) [SCHEMA](https://schema-coe.mit.edu/publications/?utm_source=chatgpt.com)

This narrows the potential research gap considerably.

I would therefore **not** claim novelty in combining AI architecture, training, hardware, uncertainty and Pareto optimization. That is already being investigated.

I would focus instead on the mathematical characterization of *fundamentally different computational mechanisms*, rather than different implementations of a largely predetermined computational paradigm.

# 2. Where I think the real theoretical opportunity lies

Consider the following distinction.

Traditional computational theory asks\:

> What can a computational system compute?

Computational complexity asks\:

> What resources are required to perform that computation?

Physical computation asks\:

> How can physical phenomena realize computation?

Co-design asks\:

> How should we combine implementations to meet functional and resource requirements?

Your proposed research could connect these questions through a single additional concept\:

**What computational capabilities can a physical system provide, under what conditions, at what resource cost, and how do those capabilities change when the system is combined with other physical systems?**

That last part is particularly important. The capabilities of a heterogeneous system are not necessarily the simple sum of the capabilities of its individual components.

A combination can create new capabilities, lose existing ones through incompatible interfaces, or change the resource requirements of the overall computation.

## Proposed research framework

**Physical domain**

Materials, energy, chemistry, thermodynamics, biological processes

**Dynamical domain**

State, memory, feedback, nonlinearities, stochasticity, timescales

**Computational domain**

Expressivity, primitives, complexity, precision, information processing

**Learning domain**

Adaptation, plasticity, training, generalization, sample efficiency

**Unified capability–resource representation**

Common mathematical description of physical computational systems

**Compositional architecture theory**

Topology, coupling, interfaces, communication, hierarchy and scheduling

**Task-conditioned Pareto optimization**

Feasible architectures, physical trade-offs, uncertainty and constraints

**Decision-maker**

Preferences, operating environment and final architecture selection

My proposed conceptual synthesis, not an existing published framework.

Notice that I would not put neural networks at the center of this theory.

Neural networks would be one possible computational structure, alongside symbolic algorithms, dynamical reservoirs, probabilistic systems, chemical reaction networks, cellular automata and adaptive biological systems.

That generalization is, in my view, intellectually more interesting.

# 3. Six research directions worth exploring

These are my assessments of their potential and feasibility for an independent theoretical researcher, not empirical ratings.

I would combine **A, B, C and D** into a research program. E and F could initially be incorporated through abstractions and existing results, rather than trying to solve them from first principles.

## Direction A — Establishing a better definition of physical computation

This could start as a critical review of the existing frameworks.

One problem with many classifications of computing technologies is that they mix fundamentally different categories.

For example\:

| Term | What it primarily describes |
|--------|--------|
| Photonic computing | Physical carrier and mechanism |
| Analog computing | Information representation and computation |
| Neuromorphic computing | Architectural and computational inspiration |
| In-memory computing | Organization of memory and computation |
| Reservoir computing | Computational paradigm |
| Transformer | Model architecture |
| Backpropagation | Learning algorithm |
| Biological computing | Physical substrate or class of natural systems |
| ASIC | Hardware specialization |

These are not alternatives at the same conceptual level.

You can construct a photonic, analog, neuromorphic reservoir computer. Its readout could be trained digitally, and its internal state could be maintained through physical memory.

Consequently, a framework that compares photonics versus neuromorphic computing versus reservoir computing as mutually exclusive categories is conceptually incomplete.

**A multidimensional ontology could be an important first contribution.**

Rather than assigning every system to one category, you describe it by independent or explicitly related dimensions\:

| Dimension | Possible values |
|--------|--------|
| Substrate | Semiconductor, molecular, optical, biological, mechanical |
| Information carrier | Charge, photons, chemical concentration, molecular structure, deformation |
| Encoding | Binary, continuous, stochastic, temporal, population-based |
| Dynamics | Discrete, continuous, hybrid, deterministic, stochastic |
| Computational paradigm | Symbolic, neural, reservoir, probabilistic, optimization |
| Architecture | Sequential, parallel, recurrent, distributed, hierarchical |
| Memory | Explicit, distributed, persistent, fading, state-dependent |
| Learning | External, local, global, evolutionary, physical plasticity |
| Embodiment | Isolated, sensor-integrated, environment-coupled |
| Lifecycle | Fixed, reconfigurable, adaptive, self-maintaining |

The dimensions need not be statistically independent. Some combinations may be physically impossible.

The purpose is to identify those relationships explicitly rather than conflating them.

The 2026 *Beyond Silicon* review already makes progress on mapping computational primitives to physical mechanisms. Your work would need to advance that taxonomy through formal relations, definitions and consequences, rather than simply constructing a more extensive table.  [University of Luebeck](https://research.uni-luebeck.de/en/publications/beyond-silicon-materials-mechanisms-and-methods-for-physical-neur/?utm_source=chatgpt.com)

## Direction B — A theory of computational capabilities

This is where I would concentrate most of the mathematical effort.

Instead of defining a computer by what it is made of, define it by the computations it can realize under specified conditions.

A starting definition could represent a physical computing system as\:

$$
\mathfrak S=
(X,U,Y,\Theta,\mathcal T,K,\mathcal E,\mathcal D,
\mathcal A,\mathcal R)
$$

Where\:

| Symbol | Meaning |
|--------|--------|
| $X$ | Physical state space |
| $U$ | Admissible input space |
| $Y$ | Observable output space |
| $\Theta$ | Configurable parameters |
| $\mathcal T$ | Temporal structure |
| $K$ | Physical evolution law or transition kernel |
| $\mathcal E$ | Admissible encoding mechanisms |
| $\mathcal D$ | Admissible decoding mechanisms |
| $\mathcal A$ | Adaptation and learning mechanisms |
| $\mathcal R$ | Resource consumption model |

This is a candidate definition. Additional structure would be necessary for particular systems, such as spatially distributed processes or quantum systems.

A digital computer, photonic circuit, chemical reaction network and biological neural system could all be represented within this framework, at appropriate levels of abstraction.

But a tuple is not yet a theory. Its usefulness depends on what we can derive from it.

### The capability–resource relation

For a given system $\mathfrak S$, we could define\:

$$
\mathcal C_{\mathfrak S}(b,\epsilon)
=
\left\{
f\in\mathcal F:
\begin{array}{l}
\exists\,\pi\in\Pi_{\mathfrak S}\\
d(f,\widehat f_{\mathfrak S,\pi})\leq\epsilon\\
\mathbf R(\mathfrak S,\pi)\preceq b
\end{array}
\right\}
$$

In plain English\:

The computational capability of a system is the collection of functions or behaviors it can realize within a given resource budget and error tolerance, using admissible implementation protocols.

Here, the protocol $\pi$ includes relevant configuration, encoding, decoding and execution procedures.

The resource budget could include energy, latency, memory, physical volume, training data and adaptation time.

This creates a more meaningful notion of computational power than simply asking whether a system is Turing complete.

Two systems might be computationally universal in an idealized mathematical sense, but their capability sets under realistic physical constraints could be radically different.

### There is an important precedent

## Information Processing Capacity of Dynamical Systems

Dambre, Verstraeten, Schrauwen &amp; Massar · Scientific Reports · 2012

[Read the paper](https://www.nature.com/articles/srep00514)

This paper develops quantitative measures of information-processing capabilities independently of the physical realization of a dynamical system. It considers both artificial and biological systems, including interacting chemicals.  [Nature](https://www.nature.com/articles/srep00514?utm_source=chatgpt.com)

There is also a 2019 paper explicitly titled [A substrate-independent framework to characterize reservoir computers](https://pmc.ncbi.nlm.nih.gov/articles/PMC6598063/)\.

However, subsequent research has shown that aggregate information-processing capacity does not necessarily correlate well with performance on particular tasks.  [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11501742/?utm_source=chatgpt.com)

That finding provides a strong motivation for your approach.

**Computational capabilities should be characterized as task-dependent sets or profiles, not merely as a single scalar measure of computing power.**

## Direction C — A theory of computational complementarity

This is potentially my favorite direction from a mathematical research perspective.

Suppose we have two physical computational systems\:

$$
\mathfrak S_1,\qquad \mathfrak S_2.
$$

Individually, they have certain capability–resource profiles.

We connect them using an interface $I$\:

$$
\mathfrak S_{12}
=
\mathfrak S_2\circ_I\mathfrak S_1.
$$

The research question becomes\:

**Under which conditions is the combined system computationally preferable to a system constructed entirely from either substrate?**

This goes beyond simply demonstrating that heterogeneous systems work.

We want necessary conditions, sufficient conditions, performance bounds and possibly impossibility results.

For example, consider an architecture requiring a linear operation followed by a nonlinear operation.

Suppose physical substrate A is exceptionally efficient at linear computation, while substrate B is more efficient at nonlinear computation.

The energy of a hybrid system is\:

$$
E_{AB}
=
E_A^{\mathrm{lin}}
+
E_I
+
E_B^{\mathrm{nonlin}}
$$

The best homogeneous energy in this simplified model is\:

$$
E_{\mathrm{hom}}
=
\min
\begin{cases}
E_A^{\mathrm{lin}}+E_A^{\mathrm{nonlin}}\\
E_B^{\mathrm{lin}}+E_B^{\mathrm{nonlin}}
\end{cases}
$$

A strict energy advantage exists precisely when\:

$$
E_{AB}<E_{\mathrm{hom}}.
$$

Assuming equivalent output accuracy, compatible implementations and additive energy costs, this yields\:

$$
E_I<
\min
\begin{cases}
E_A^{\mathrm{nonlin}}-E_B^{\mathrm{nonlin}}\\
E_B^{\mathrm{lin}}-E_A^{\mathrm{lin}}
\end{cases}
$$

This is elementary mathematics, not a novel theorem. But it illustrates the type of generalizable result that could motivate a richer theory.

## Interactive model of computational complementarity

Hypothetical energy costs in arbitrary units. Explore when heterogeneous computation becomes advantageous.

---

---

Interface break-even threshold

Best architecture

[Reset example]

Now generalize this problem to arbitrary networks, stochastic dynamics, multiple resources, learning mechanisms and nonlinear interactions.

Several mathematically interesting questions emerge\:

- Under what conditions can global computational capabilities be derived from local capabilities?
- When is it safe to discard locally dominated implementations?
- Can heterogeneous coupling produce capabilities unavailable to either subsystem independently?
- How do noise, information loss and timing constraints propagate through physical interfaces?
- Under what conditions is heterogeneous computation fundamentally unable to outperform homogeneous computation?

The second question is especially interesting. A component might appear inferior in isolation but become optimal in combination with another component because of its physical compatibility.

A central theoretical challenge would therefore be finding **the minimum information about a physical computational system that must be retained in its abstraction to permit sound system-level optimization.**

This connects directly to compositional systems theory, abstraction theory and mathematical co-design.

## Direction D — Computational phase diagrams

I think this could become one of the most compelling outputs of the framework.

Rather than concluding that photonic computing is better than electronic computing, or that analog computing is better than digital computing, we could construct maps showing **where and under what conditions each computational architecture is preferable**\.

## Hypothetical computational phase diagram

```svg
<svg viewBox="0 0 350 310" width="100%" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="phasearea"><rect x="52" y="15" width="278" height="245" /></clipPath></defs><g clip-path="url(#phasearea)"><rect x="52" y="15" width="278" height="245" fill="#64748b" fill-opacity=".09" /><path d="M52 15 H330 V88 Q255 105 180 76 Q120 63 52 95 Z" fill="#64748b" fill-opacity=".38" /><path d="M52 95 Q120 63 180 76 Q255 105 330 88 V138 Q225 158 166 135 Q100 128 52 185 Z" fill="#9333ea" fill-opacity=".19" /><path d="M52 185 Q100 128 166 135 Q225 158 330 138 V205 Q240 191 190 223 L155 260 H52 Z" fill="#0d9488" fill-opacity=".25" /><path d="M155 260 L190 223 Q240 191 330 205 V260 Z" fill="#d97706" fill-opacity=".24" /><g fill="none" stroke="currentColor" stroke-opacity=".4" stroke-dasharray="4 4"><path d="M52 95 Q120 63 180 76 Q255 105 330 88" /><path d="M52 185 Q100 128 166 135 Q225 158 330 138" /><path d="M155 260 L190 223 Q240 191 330 205" /></g><g font-size="11" fill="currentColor" text-anchor="middle"><text x="190" y="47" font-weight="bold">Digital computing</text><text x="190" y="61">High-precision regime</text><text x="206" y="114" font-weight="bold">Hybrid architectures</text><text x="206" y="128">Mixed requirements</text><text x="131" y="185" font-weight="bold">Analog computing</text><text x="131" y="199">Tolerance to noise</text><text x="259" y="235" font-weight="bold">Event-driven</text><text x="259" y="249">Sparse dynamics</text></g></g><path d="M52 15 V260 H330" stroke="currentColor" stroke-width="1.2" fill="none" /><text x="18" y="137" transform="rotate(-90 18 137)" font-size="11" fill="currentColor" text-anchor="middle">Required numerical precision</text><text x="190" y="293" font-size="11" fill="currentColor" text-anchor="middle">Temporal sparsity of the task</text><g font-size="9" fill="currentColor"><text x="46" y="24" text-anchor="end">High</text><text x="46" y="258" text-anchor="end">Low</text><text x="52" y="274">Low</text><text x="330" y="274" text-anchor="end">High</text></g></svg>
```

This diagram is illustrative. Its regions and boundaries are hypothetical and are not derived from measured hardware performance or established physical laws.

The real diagrams could incorporate dimensions such as required accuracy, temporal dependence, input dimensionality, latency, information density, noise tolerance, task complexity, adaptability and power budgets.

You could investigate the existence of **transition boundaries**\: conditions under which a change in task requirements makes a different physical computational paradigm optimal.

These would be design-regime boundaries, not necessarily thermodynamic phase transitions.

Task-driven co-design phase diagrams are already being investigated in robotics, so the mathematical concept is not unprecedented. Extending it to computational paradigms through physically grounded capability models is the potential contribution.  [SCHEMA](https://schema-coe.mit.edu/publications/?utm_source=chatgpt.com)

# 4. Going beyond artificial computation: biology and chemistry

I agree with your suggestion to include these. In fact, including them would force the framework to become considerably more general.

Most engineering-oriented computational frameworks implicitly assume that\:

- Hardware is constructed before computation begins.
- Memory and parameters are distinguishable.
- Computation and training are separate processes.
- Physical architecture is relatively static.
- The environment is an external source of inputs.

Biological systems challenge all five assumptions.

A biological system can modify its structure while operating. It consumes metabolic resources to maintain itself. Its interactions with the environment influence its learning, and its physical evolution can simultaneously constitute computation, memory and adaptation.

Chemical systems provide a particularly valuable intermediate case because many of their computational properties have rigorous mathematical formulations.

For instance\:

| Research | Relevance |
|--------|--------|
| [DNA as a universal substrate for chemical kinetics (2010)](https://doi.org/10.1073/pnas.0909380107) | Formal programmable molecular dynamics |
| [A Compositional Framework for Reaction Networks (2017)](https://arxiv.org/abs/1704.02051) | Mathematical composition of open chemical reaction systems |
| [Programming and training rate-independent chemical reaction networks (2022)](https://doi.org/10.1073/pnas.2111552119) | Training and computation through chemical reactions |
| [The Energetics of Computing in Life and Machines (2019)](https://www.sfipress.org/books/energetics-of-computing-in-life-and-machines) | Common thermodynamic foundations for biological and artificial computation |
| [Training of physical neural networks (2025)](https://www.nature.com/articles/s41586-025-09384-2) | Learning mechanisms across analog physical systems |

One way to extend the proposed theory would be to distinguish three coupled forms of evolution\:

$$
\begin{aligned}
\dot{x}&=F(x,u,\theta,m)\\
\dot{\theta}&=H(x,u,\theta,m,r)\\
\dot{m}&=J(x,\theta,m,e)
\end{aligned}
$$

Where $x$ is the computational state, $\theta$ represents adaptable internal parameters, and $m$ represents physical structure. The variables $r$ and $e$ represent relevant feedback and environmental conditions.

## Three levels of physical computational evolution

**State evolution — computation**

Changes in signals, concentrations, voltages or internal activity.

**Parameter evolution — learning**

Changes in weights, conductances, reaction regulation or synaptic properties.

**Structural evolution — architecture adaptation**

Changes in connectivity, morphology, material structure or computational organization.

These equations are schematic. Systems with changing topology or variable-dimensional states may require hybrid dynamics, graph transformations or other formalisms.

In conventional neural networks, we usually optimize $\theta$ while fixing much of $m$\. In neural architecture search, we optimize aspects of $m$ externally. In biological systems, all three forms of evolution may be coupled.

This could lead to a more general definition of **adaptive physical computational systems**, of which conventional machine learning is a special case.

However, I would leave fully self-modifying architectures as an extension to the first paper. They introduce substantially more mathematical complexity.

# 5. A unified mathematical formulation

Putting these ideas together, I would define a computational task as something richer than a desired mathematical function\:

$$
\tau=(\mathcal X,\mathcal Y,\mu,\ell,H,\Gamma)
$$

Where $\mu$ describes the relevant data or environmental distribution, $\ell$ describes the evaluation criterion, $H$ is the temporal horizon, and $\Gamma$ describes task and operating constraints.

A candidate computational architecture is\:

$$
z=(G,\mathbf S,\mathbf I,\boldsymbol\pi)
$$

Where $G$ is a topology, $\mathbf S$ is a collection of physical computational systems, $\mathbf I$ is a collection of interfaces, and $\boldsymbol\pi$ describes configuration, learning and execution protocols.

We can then define a task-conditioned feasibility set\:

$$
\mathcal Z(\tau)
=
\{z:\ z\text{ satisfies }\Gamma
\text{ and is physically realizable}\}.
$$

And an objective vector\:

$$
\mathbf J(z;\tau)=
\begin{pmatrix}
\text{Task loss}\\
\text{Energy}\\
\text{Latency}\\
\text{Space}\\
\text{Training resources}\\
\text{Adaptation cost}\\
\text{Failure risk}\\
\text{Lifecycle cost}
\end{pmatrix}.
$$

The Pareto frontier in objective space would be\:

$$
\boxed{
\mathcal P(\tau)=
\operatorname{Min}_{\preceq}
\{\mathbf J(z;\tau):z\in\mathcal Z(\tau)\}
}
$$

Assuming appropriate existence conditions, this gives the nondominated achievable objective vectors.

The designer could subsequently select a particular architecture based on their preferences\:

$$
z^*
\in
\arg\min_{z\in\mathcal Z(\tau)}
U_d(\mathbf J(z;\tau)).
$$

Here $U_d$ represents a decision-maker's cost or preference function.

This separates two questions\:

1. What trade-offs are physically and computationally achievable?
2. Which achievable trade-off is most desirable for the decision-maker?

I would keep these separate. A single weighted objective chosen in advance can obscure useful trade-offs and may fail to recover nonsupported Pareto-optimal solutions in nonconvex objective spaces.

Furthermore, the feasible frontier would be relative to the available physical systems, admissible protocols, modeling assumptions and operating environment. It would not automatically constitute a fundamental limit imposed by nature.

## An interactive example of the decision-maker perspective

## Architecture selection under different preferences

Synthetic candidates and normalized costs for a hypothetical common task. These values are not hardware benchmarks.

Maximum acceptable task error %

*（可调节滑块：范围 0 – 10，步长 1）*

---

Preferred feasible architecture

| Architecture | Error | Preference cost |
|--------|--------|--------|

The plot projects only two objectives. Selection uses all four objectives, normalized before applying the preference weights. This is a decision-making demonstration, not a general Pareto-frontier solver.

[Reset preferences]

# 6. How to turn this into an actual theoretical research program

Given your limited experimental resources, I would not begin by attempting to construct hardware or train a massive physical neural network.

I would organize the research into four potentially independent papers.

## Paper I — Foundations and definitions

**A Unified Conceptual Framework for Physical Computation: From Digital Machines to Adaptive Biological Systems**

Research contributions\:

- A structured literature review of existing theories of physical computation.
- A multidimensional ontology distinguishing substrate, representation, dynamics, computation, architecture and learning.
- A common formal definition and explicit mappings from several existing frameworks into it.
- Identification of incompatibilities, limitations and missing mathematical relationships.

The review should examine the axioms, assumptions, domains and mathematical structure of each framework, not simply summarize different technologies.

A strong result would be demonstrating that several apparently different definitions are equivalent under certain restrictions, or proving that one definition cannot capture a particular class of systems.

**Resources required\:** principally literature access and mathematical work.

## Paper II — Capability–resource theory

**Task-Conditioned Computational Capabilities of Physical Systems**

Research contributions would include a formal notion of resource-constrained computational realizability, characterization of physical capability sets, substrate comparison through partial orders, and relationships to existing information-processing capacity measures.

Possible theoretical results include monotonicity properties, resource-constrained equivalence relations, capability inclusion, approximation bounds and sufficient conditions for substituting one substrate for another.

**Resources required\:** mathematical analysis and small numerical examples.

## Paper III — Heterogeneous computational composition

**A Compositional Theory of Computational Complementarity in Heterogeneous Physical Systems**

This would investigate the conditions under which physical computational systems can be interconnected advantageously.

The focus would be interface costs, propagation of approximation errors, compatibility, nonadditive capabilities, feedback and system-level optimality.

This is where I would target at least one substantial theorem.

For instance, under appropriate assumptions, could you establish that replacing a physical subsystem with a locally superior implementation preserves global feasibility and improves the global Pareto frontier?

And, equally importantly, could you characterize counterexamples when this property fails?

**Resources required\:** mathematics, abstract counterexamples and simulations.

## Paper IV — Computational design regimes

**Pareto-Optimal Co-Design and Phase Diagrams of Heterogeneous Physical Computation**

This paper would put the theoretical results together in a constructive optimization framework.

It would explore how changes in task requirements, physical constraints and decision-maker preferences alter optimal computational architectures.

The numerical studies could use stylized models of digital, analog, photonic and chemical systems. Their assumptions and parameter ranges could be sourced from existing literature.

**Resources required\:** Python, optimization libraries and published data.

These do not necessarily need to become four separate publications. They are four coherent research modules, each capable of producing a more narrowly scoped contribution.

# 7. What I would simulate without access to a laboratory

The initial case studies should be mathematically simple but rich enough to distinguish computational paradigms.

| Task | Why it is useful |
|--------|--------|
| Matrix–vector multiplication | Compare linear computation, precision and energy |
| Nonlinear temporal prediction | Compare memory, nonlinear dynamics and reservoir capabilities |
| Sparse event classification | Compare continuous and event-driven processing |
| Adaptive environmental tracking | Compare learning, plasticity and adaptation costs |
| Chemical concentration classification | Examine native sensing versus signal conversion |
| Coupled linear–nonlinear computation | Investigate physical complementarity and interface costs |

You could build mathematical surrogate models of the physical mechanisms using NumPy, SciPy, PyTorch and optimization libraries.

For chemical systems, reaction-rate equations or stochastic chemical kinetics can be simulated. For optical systems, idealized linear transformations, physical loss and noise can be modeled. For electronic analog systems, conductance variability, noise and quantization can be included.

Importantly, **you would not claim to have measured physical energy or demonstrated real hardware efficiency through simulation**\.

Instead, you would investigate the logical consequences of different physical assumptions, derive analytical bounds and conduct sensitivity analyses across plausible parameter ranges.

That is legitimate theoretical research, provided the distinction between assumed, derived, simulated and experimentally measured quantities remains explicit.

# 8. The main risks to the research

I see five major intellectual pitfalls.

| Risk | How to address it |
|--------|--------|
| Excessively broad scope | Begin with restricted classes of classical, open computational systems |
| Reinventing existing mathematical frameworks | Build explicitly on co-design, abstraction theory and compositional systems theory |
| Producing only a taxonomy | Derive theorems, counterexamples or predictive results |
| Comparing incompatible metrics | Define task equivalence, system boundaries and resource-accounting rules |
| Constructing an unfalsifiable universal theory | Demonstrate cases where the theory succeeds, fails or predicts nonobvious trade-offs |

There are two additional conceptual issues I would pay particular attention to.

**Encoding and decoding costs.** If a supposedly simple physical computer relies on a sophisticated external digital system to encode its inputs and decode its outputs, the computational burden may simply have been relocated. The framework must constrain and account for those processes.

**Lifecycle costs.** Biological, chemical and artificial computing systems have radically different initialization, maintenance, training, replenishment and operational requirements. A comparison limited to the energy consumed during one forward pass could be seriously misleading.

Both issues are natural candidates for formal treatment.

# 9. A prioritized reading program

I would start with these sources rather than trying to read everything about unconventional computing.

| Priority | Source | Purpose |
|--------|--------|--------|
| 1 | [Censi — A Mathematical Theory of Co-Design (2015)](https://arxiv.org/abs/1512.08055) | Optimization and composition foundation |
| 2 | [Jaeger et al. — Toward a formal theory for computing machines made out of whatever physics offers (2023)](https://doi.org/10.1038/s41467-023-40533-1) | General physical computing theory |
| 3 | [Horsman — Abstraction/Representation Theory for heterotic physical computing (2015)](https://doi.org/10.1098/rsta.2014.0224) | Physical–abstract correspondence |
| 4 | [Physical computing: a category theoretic perspective (2024)](https://doi.org/10.1088/2632-072X/ad6051) | Mathematical compositionality |
| 5 | [Dambre et al. — Information Processing Capacity of Dynamical Systems (2012)](https://doi.org/10.1038/srep00514) | Substrate-independent capabilities |
| 6 | [Fischer et al. — Beyond Silicon (2026)](https://doi.org/10.1109/ACCESS.2026.3691683) | Technology ontology and benchmarking |
| 7 | [Wolpert et al. — Stochastic thermodynamics and energy costs of computation (2024)](https://arxiv.org/abs/2311.17166) | Fundamental physical resource trade-offs |
| 8 | [Training of physical neural networks (2025)](https://doi.org/10.1038/s41586-025-09384-2) | Physical learning |
| 9 | [Baez &amp; Pollard — A Compositional Framework for Reaction Networks (2017)](https://arxiv.org/abs/1704.02051) | Chemical system composition |
| 10 | [Fischer et al. — phys-MCP (2026)](https://arxiv.org/abs/2605.04256) | Heterogeneous integration |
| 11 | [Du et al. — End-to-End Co-Design of Neural Network Processors (2026)](https://arxiv.org/abs/2606.04850) | Closest recent optimization precedent |
| 12 | [NeuroBench framework (2025)](https://doi.org/10.1038/s41467-025-56739-4) | Task-based computational benchmarking |

Mathematically, I would prioritize partial orders and lattice theory, multi-objective optimization, dynamical systems, information theory and compositional systems theory. Category theory could subsequently be introduced where it provides genuine mathematical benefits rather than as a requirement from the outset.

# 10. My final recommendation

I would provisionally name the research program\:

## A Compositional Capability–Resource Theory of Physical Computation

*Toward task-conditioned, Pareto-optimal design of heterogeneous and adaptive computational systems.*

I prefer this over *Unified Theory of Heterogeneous Physical Neural Computation* because it does not unnecessarily restrict the theory to neural networks, and because it identifies the intended mathematical contribution more precisely.

The overarching research hypothesis would be\:

> Physical computational systems can be characterized through substrate-independent, resource-aware representations of their computational capabilities, and these representations can be composed under explicit physical and informational constraints to derive task-conditioned optimal computational architectures.

This hypothesis contains several independently investigable questions. It does not assume in advance that the proposed representation is sufficient, that composition preserves optimality or that heterogeneous computation is always advantageous.

And I would frame the first research question even more narrowly\:

**What information must a mathematical abstraction retain about a physical computational system so that we can correctly predict the computational capabilities and resource requirements of arbitrary admissible compositions of such systems?**

That question could lead to substantial theoretical results even without a laboratory, specialized hardware or expensive computational resources.

---

One qualification: I conducted a targeted literature search through November 2026, not an exhaustive systematic review or citation-network analysis. In particular, the recent co-design and physical neural computing papers substantially overlap with parts of the proposal. I cannot certify that the particular synthesis is novel. The definitions, research modules, equations and illustrative models I have proposed are starting points, not established mathematical results.

Nevertheless, what makes this direction worth exploring is that it changes the fundamental object of optimization.

In conventional machine learning, we optimize parameters.

In neural architecture search, we optimize computational structures.

In hardware–software co-design, we optimize algorithms and implementations jointly.

**In the research paradigm you are describing, we would optimize the very choice of physical mechanisms through which computation, memory, learning and adaptation occur.**

That is a considerably broader and, in my view, more interesting theoretical problem.

---

# you asked

message time: 2026-11-25 23:50:27

Yes, that’s exactly the ideas I was aiming for. A Pareto-optimal frontier, decision-maker facing optimal combination, or paradigm/problem/architecture-focused combination of the physical properties, computational properties, dynamics properties, architecture properties, and learning task properties: everything unified under a single theoretical framework (and I focus on theoretical since I don’t currently have access to too many resources). The idea could be very well start from understanding all the current definitions, paradigms, and frameworks proposed, and simply unify them or review all of them and propose a comprehensive definition that could even go beyond what you describe (e.g., adding biological factors, chemical factors, modern computational factors, etc.). What do you think is worth exploring (either as unifying theory or as a slight new focus on a theory of heterogeneous physical computation or beyond)? Be precise and accurate

---

# chatgpt response

I’d narrow this into a research question that can produce a theorem, not just a broader taxonomy. I’ll check the closest formal precedents, especially where compositionality and Pareto optimization are already established.

I would pursue this, but I would make one important refinement to the research program: **the ultimate object of study should not be heterogeneous hardware, but the relationship between physical realizability, computational capability, task requirements and optimal design.**

Heterogeneous computing would then emerge as a special case of a more general theory, rather than being an assumption imposed at the beginning.

This distinction matters because the theoretically optimal solution to a problem could be entirely digital, entirely biological, entirely optical, or a heterogeneous combination of several mechanisms. A genuinely general framework should be capable of discovering any of these outcomes.

Given your interest in theory and your limited access to experimental resources, I see three levels of possible contribution\:

| Research ambition | Fundamental question |
|--------|--------|
| **Foundational unification** | What is a physical computational system, independently of its substrate and computational paradigm? |
| **Comparative theory** | How can fundamentally different computational systems be compared rigorously? |
| **Constructive theory** | How can we derive optimal computational architectures from task requirements, physical constraints and decision-maker preferences? |

I would aim for all three as a long-term research program, but concentrate the first mathematical contribution on the relationship between the second and third.

There is a potentially substantial research opportunity there, although establishing its precise novelty requires understanding some existing theories that are remarkably close to what you are proposing.

# 1. The existing theories you should build upon

I would organize the literature around fundamental theoretical questions, rather than around hardware technologies.

This is particularly important because researching photonic, chemical, neuromorphic and biological computing independently could consume enormous amounts of time without necessarily bringing you closer to a general theory.

## 1.1. What constitutes computation?

**[Toward a generalized theory comprising digital, neuromorphic, and unconventional computing](https://research.rug.nl/en/publications/toward-a-generalized-theory-comprising-digital-neuromorphic-and-u/)**

Herbert Jaeger · Artificial Intelligence · 2021

Probably the most relevant starting point for your proposed foundational literature review. It examines existing symbolic, probabilistic and dynamical definitions of computation in pursuit of a more general concept.

**[Toward a formal theory for computing machines made out of whatever physics offers](https://www.nature.com/articles/s41467-023-40533-1)**

Jaeger, Noheda &amp; van der Wiel · Nature Communications · 2023

Introduces Fluent Computing, a bottom-up approach to establishing mathematical abstractions for computational processes from arbitrary physical phenomena.

**[Abstraction/Representation Theory for heterotic physical computing](https://pubmed.ncbi.nlm.nih.gov/26078343/)**

Clare Horsman · Philosophical Transactions of the Royal Society A · 2015

Formalizes the relationship between physical devices, abstract computations, representations and their composition.

These are foundational rather than engineering-oriented papers. Their concern is what computation means and how abstract computational behavior can be related to physical evolution.  [Groningen Research Portal](https://research.rug.nl/en/publications/toward-a-generalized-theory-comprising-digital-neuromorphic-and-u/?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41467-023-40533-1?utm_source=chatgpt.com) [PubMed](https://pubmed.ncbi.nlm.nih.gov/26078343/?utm_source=chatgpt.com)

## 1.2. How can computational systems be composed?

**[Physical computing: a category theoretic perspective on physical computation and system compositionality](https://doi.org/10.1088/2632-072X/ad6051)**

Nima Dehghani &amp; Gianluca Caterina · Journal of Physics: Complexity · 2024

Develops a category-theoretic framework for physical computation and the relational structures arising when computational systems are combined.

**[A Compositional Framework for Reaction Networks](https://arxiv.org/abs/1704.02051)**

John C. Baez &amp; Blake S. Pollard · 2017

Provides a rigorous compositional treatment of chemical reaction networks and their corresponding open dynamical systems.

These works demonstrate that the compositional problem is already being studied mathematically, including outside conventional computer science.  [DOI](https://doi.org/10.1088/2632-072X/ad6051?utm_source=chatgpt.com) [arXiv](https://arxiv.org/abs/1704.02051?utm_source=chatgpt.com)

I would investigate whether their mathematical structures can be connected to resource-constrained computational functionality.

## 1.3. How do we optimize systems with multiple functionalities and resources?

**[A Mathematical Theory of Co-Design](https://arxiv.org/abs/1512.08055)**

Andrea Censi · 2015–2016

Formalizes engineering design through partially ordered functionality spaces, resource spaces, implementation spaces and feasibility relations. Compositional design problems yield Pareto-optimal resource requirements.

**[Uncertainty-Aware End-to-End Co-Design of Neural Network Processors: From Training and Mapping to Fabrication](https://arxiv.org/abs/2606.04850)**

Du, Huang &amp; Zardini · June 2026 preprint

Applies co-design to neural network training, hardware mapping, fabrication, uncertainty and resource requirements.

These papers are especially important because they establish that a substantial part of your proposed optimization framework **already exists**\.  [arXiv](https://arxiv.org/abs/1512.08055?utm_source=chatgpt.com) [arXiv](https://arxiv.org/abs/2606.04850?utm_source=chatgpt.com)

I would therefore use mathematical co-design as an existing foundation instead of reinventing Pareto-optimal engineering design from scratch.

## 1.4. How can we characterize the fundamental physical costs?

**[Is stochastic thermodynamics the key to understanding the energy costs of computation?](https://arxiv.org/abs/2311.17166)**

Wolpert et al. · PNAS · 2024

Investigates the connection between dynamical physical systems, thermodynamic costs and computational resource requirements, including biological and artificial computation.

**[Thermodynamics of Modularity: Structural Costs Beyond the Landauer Bound](https://doi.org/10.1103/PhysRevX.8.031036)**

Boyd, Mandal &amp; Crutchfield · Physical Review X · 2018

Demonstrates that the organization and modularity of a computational implementation can introduce additional thermodynamic costs.

The second paper is especially interesting for your idea because it establishes that the architecture itself can affect fundamental energy costs, even when the abstract computation remains the same.  [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11551414/?utm_source=chatgpt.com) [APS Journals](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.8.031036?utm_source=chatgpt.com)

## 1.5. How do we compare different physical substrates?

**[Beyond Silicon: Materials, Mechanisms, and Methods for Physical Neural Computing](https://arxiv.org/abs/2604.09833)**

Fischer et al. · IEEE Access · 2026

A recent systematic treatment of physical neural computing across multiple substrates, mechanisms and computational primitives.

This provides a starting point for the technological and physical taxonomy you are proposing. However, its focus is physical *neural* computation, whereas your framework could encompass much broader computational behavior.  [University of Luebeck](https://research.uni-luebeck.de/en/publications/beyond-silicon-materials-mechanisms-and-methods-for-physical-neur/?utm_source=chatgpt.com) [arXiv](https://arxiv.org/abs/2604.09833?utm_source=chatgpt.com)

The important conclusion from these sources is that you do not need to invent all the constituent mathematics. **The opportunity is to identify the missing formal relationships between established theories.**

# 2. The paradigm I would propose

I would provisionally call it\:

## Resource-Constrained Theory of Physical Computation

*Toward a unified, compositional and task-dependent theory of computational systems.*

I deliberately would not include *neural*, *heterogeneous*, *digital*, *analog* or *artificial* in the foundational name.

Those should all be properties or special cases of the theory.

The central research hypothesis would be\:

> Physical computational systems can be characterized by their achievable computational behaviors under physical, informational, dynamical and resource constraints, enabling their rigorous comparison, composition and task-dependent optimization.

This would shift the emphasis from **what a computational system is** to **what it can achieve, under which conditions, and at what cost**\.

## Proposed theoretical structure

**Physical theory**

Materials, thermodynamics, chemistry, biology

**Dynamical theory**

State, time, uncertainty, causality, feedback

**Computational theory**

Expressivity, information, complexity, representation

**Learning theory**

Adaptation, generalization, plasticity, evolution

**Unified mathematical representation**

Physically realizable computational capabilities

**Compositional theory**

Interfaces, interactions, architectures, emergent capabilities

**Task-conditioned feasibility and Pareto frontiers**

What is achievable under different constraints?

Problem-oriented

Best system for a task

Paradigm-oriented

Best use of a mechanism

Decision-oriented

Best preferred trade-off

Proposed synthesis of existing mathematical and scientific research traditions.

# 3. The first contribution: a unified ontology of computation

I believe your suggestion of starting with definitions and existing paradigms is appropriate. There is a fundamental conceptual problem that becomes apparent when comparing unconventional computing research.

Consider the following terms\:

| Term | What it describes |
|--------|--------|
| Photonic computing | Physical information carrier |
| Molecular computing | Physical substrate and mechanisms |
| Analog computing | Information representation and operational characteristics |
| Digital computing | Discrete information representation |
| Neuromorphic computing | Architectural or functional inspiration |
| In-memory computing | Relationship between storage and processing |
| Reservoir computing | Computational paradigm |
| Transformer | Mathematical architecture |
| Backpropagation | Learning mechanism |
| FPGA | Hardware configurability |
| Edge computing | Deployment organization |
| Biological computing | Class of physical and adaptive systems |

These are not mutually exclusive alternatives. They describe fundamentally different dimensions of a computational system.

A unified ontology should disentangle them.

I would initially investigate the following dimensions\:

| Domain | Properties to characterize |
|--------|--------|
| **Physical** | Material, information carrier, energy, entropy, temperature, geometry, physical conservation laws |
| **Representational** | Encoding, precision, continuous versus discrete representation, observability |
| **Dynamical** | State, stochasticity, nonlinearities, stability, causality, memory, timescales |
| **Computational** | Expressivity, computability, complexity, primitives, approximation |
| **Architectural** | Topology, locality, parallelism, recurrence, hierarchy, communication |
| **Learning** | Plasticity, adaptability, optimization mechanism, data requirements, generalization |
| **Biological** | Metabolism, homeostasis, self-maintenance, structural adaptation, development |
| **Chemical** | Reaction kinetics, concentrations, diffusion, reaction topology, chemical free energy |
| **Operational** | Reliability, calibration, initialization, resetability, maintenance |
| **Environmental** | Embodiment, environmental coupling, sensing, operating conditions |
| **Economic** | Fabrication, deployment, maintenance, reconfiguration and replacement costs |
| **Task-dependent** | Required accuracy, latency, scale, task distribution, robustness and adaptability |

The biological and chemical dimensions overlap with the physical and dynamical ones. A rigorous ontology should explicitly represent those dependencies rather than assume that every dimension is independent.

The objective would not be to create the largest possible taxonomy. It would be to determine a **minimal set of concepts sufficient to characterize computational systems for different theoretical purposes.**

That is a more difficult and potentially more valuable problem.

# 4. A unified mathematical definition

I would avoid defining computation exclusively through functions, because that risks excluding interactive, adaptive, stochastic and biological systems.

Instead, start with the concept of an **open physical process**\.

A candidate mathematical representation is\:

$$
\mathsf S =
(\mathsf X,\mathsf U,\mathsf Y,
\mathsf T,\mathsf K,\Theta,
\mathsf P,\mathsf A,\mathsf R)
$$

Where\:

| Symbol | Interpretation |
|--------|--------|
| $\mathsf X$ | Physical state space |
| $\mathsf U$ | Admissible inputs |
| $\mathsf Y$ | Observable outputs |
| $\mathsf T$ | Time structure |
| $\mathsf K$ | Physical evolution or transition law |
| $\Theta$ | Configurable system parameters |
| $\mathsf P$ | Physical and informational interfaces |
| $\mathsf A$ | Admissible control, configuration and adaptation protocols |
| $\mathsf R$ | Resource accounting model |

For instance, a controlled stochastic physical system might have dynamics of the form

$$
X_{t+1}\sim K_\theta(\cdot\mid X_t,U_t)
$$

and an observation process

$$
Y_t\sim G_\theta(\cdot\mid X_t,U_t).
$$

A deterministic digital computer would be a particular case. Continuous physical systems would require continuous-time dynamics; other systems may require hybrid or spatially distributed formulations.

The advantage is that the definition does not initially require neurons, transistors, binary states or conventional algorithms.

But there is an important conceptual limitation: merely describing a physical process does not establish that it performs a meaningful computation.

For that, we need a separate definition of computational behavior, admissible representations and the task being realized.

This distinction is precisely where Abstraction/Representation Theory becomes valuable.

## 4.1. Define the computational task independently

A task could be represented by\:

$$
\tau=(\mathcal X,\mathcal Y,
\mathcal D,\ell,H,\Gamma)
$$

Here\:

- $\mathcal X,\mathcal Y$ define the abstract input and output spaces.
- $\mathcal D$ defines the relevant data or environment.
- $\ell$ specifies how performance is evaluated.
- $H$ defines the temporal horizon.
- $\Gamma$ specifies the constraints.

This allows us to compare systems performing equivalent tasks, even when their underlying physical mechanisms are entirely different.

A chemical reaction network and an electronic neural network, for example, could both perform a classification task without having comparable internal representations or architectures.

## 4.2. Define computational capability as an achievable set

This is where I think the framework could become mathematically interesting.

For a physical system $\mathsf S$ and a task $\tau$, define\:

$$
\mathcal V(\mathsf S,\tau)=
\left\{
\begin{pmatrix}
L_\tau(\pi)\\
\mathbf R_\tau(\pi)
\end{pmatrix}
:\pi\in\Pi(\mathsf S,\tau)
\right\}
$$

Where $\Pi(\mathsf S,\tau)$ is the set of admissible implementation protocols, $L_\tau$ is the task loss, and $\mathbf R_\tau$ represents the resources consumed.

The result is not a scalar measure of computational power. It is a **set of achievable performance–resource combinations**\.

This has several advantages. It accommodates different precision levels, different configurations, different learning mechanisms, and different operating regimes within the same physical system.

There is relevant precedent in [Information Processing Capacity of Dynamical Systems](https://www.nature.com/articles/srep00514), by Dambre et al. (2012), which develops substrate-independent capacity measures applicable to artificial, chemical and biological dynamical systems. Your framework could investigate richer resource-constrained capability relations extending beyond the particular capacities studied there.  [Nature](https://www.nature.com/articles/srep00514?utm_source=chatgpt.com)

# 5. Three distinct optimization problems emerge naturally

One of the strongest aspects of your suggestion is that it allows the framework to be approached from multiple directions.

I would formalize these as different queries over a common feasible design relation.

Suppose a design is represented by

$$
z=(p,a,\theta,i,\pi)
$$

where $p$ represents physical mechanisms, $a$ architecture, $\theta$ configuration, $i$ interfaces and $\pi$ learning and execution protocols.

Let

$$
\mathbf J(z,\tau)=
(L,E,T,M,V,C,\ldots)
$$

represent the performance and resource objectives.

## 5.1. Problem-oriented optimization

Given a problem, find the most advantageous physical computational systems\:

$$
\mathcal P(\tau)=
\operatorname{Min}_{\preceq}
\{\mathbf J(z,\tau):z\in\mathcal Z_\tau\}.
$$

For example, given a particular language-model inference task, determine which combinations of computational mechanisms belong to the achievable Pareto frontier.

## 5.2. Paradigm-oriented optimization

Given a physical computational paradigm, determine which tasks it performs most advantageously.

For example, instead of asking whether chemical computing is generally efficient, identify the class of problems for which it is nondominated relative to alternative technologies.

This would generate something resembling a **computational capability map** for a given substrate.

## 5.3. Decision-maker-oriented optimization

Given an achievable frontier, introduce the preferences of a decision-maker\:

$$
z_d^*\in
\arg\min_{z\in\mathcal Z_\tau}
U_d\big(\mathbf J(z,\tau)\big).
$$

The decision-maker might be an engineer, an organization or an autonomous design system.

For biological systems, one could instead study viability constraints or evolutionary selection criteria. I would not assume that evolution behaves like a rational centralized decision-maker.

The value of this distinction is that we separate\:

- What is physically achievable.
- What is computationally efficient.
- What is preferable under specific objectives.

These are three different concepts.

# 6. The research direction I find most promising: contextual computational dominance

I want to go beyond the broad framework and identify a particular mathematical problem that could plausibly become the core of your first original theoretical paper.

Suppose you characterize two physical computational systems, $A$ and $B$\.

For a particular task, $A$ consumes less energy, has lower latency and provides the same accuracy as $B$\.

Ordinary Pareto dominance suggests that we should discard $B$\.

But what happens if $B$ has a physical interface that makes it substantially easier to integrate with another system?

## Why component-level Pareto optimization can fail

Hypothetical components with equivalent computational accuracy. Energy costs are illustrative.

**Component A**

# 3 J

Lower standalone energy

Electrical output

**Component B**

# 7 J

Higher standalone energy

Optical output

Both must connect to a downstream optical component C, consuming 5 J.

Electrical-to-optical interface cost  J

*（可调节滑块：范围 0 – 20，步长 1）*

---

Above an interface cost of 4 J, the initially inferior component becomes the better choice.

This example is elementary, but its implications are substantial.

Two systems can be computationally equivalent in isolation, and one may dominate the other under a conventional resource comparison. Nevertheless, that dominance can disappear when the systems are embedded in larger architectures.

The same phenomenon can occur through timing compatibility, correlated noise, shared memory, thermal interactions, chemical compatibility, physical locality or learning mechanisms.

Consequently\:

**A valid comparison of computational systems may require information about how those systems interact with other systems, not merely what they achieve in isolation.**

## 6.1. Define contextual dominance

Let $\mathcal K$ be a class of admissible computational contexts. A context represents a larger architecture into which a physical system can be inserted.

We could define

$$
A\succeq_{\mathcal K}B
$$

if, for every admissible context and relevant task, every achievable behavior–resource combination obtained using $B$ can be matched or improved using $A$\.

Formally, using upward-closed feasible cost sets\:

$$
A\succeq_{\mathcal K}B
\iff
\forall K\in\mathcal K,\ \forall\tau:
$$

$$
\uparrow\mathcal V(K[B],\tau)
\subseteq
\uparrow\mathcal V(K[A],\tau).
$$

This definition assumes comparable external interfaces and a common cost ordering, with infeasible implementations represented by empty feasible sets.

The difficult question is not writing the definition.

The difficult question is determining whether contextual dominance can be established using only local properties of the systems, without enumerating every possible context.

## 6.2. There are significant mathematical precedents

This is closely related to existing ideas that would need to be reviewed carefully.

| Existing theory | Relevant concept |
|--------|--------|
| Programming-language semantics | Contextual equivalence and full abstraction |
| Contract-based system design | Compositional refinement and compatibility |
| Mathematical resource theories | Resource conversion and composition |
| Statistical decision theory | Blackwell ordering of experiments |
| Mathematical co-design | Compositional optimization and partial orders |
| Control theory | Simulation relations and system abstraction |

For example, Blackwell's theorem establishes, in its classical finite setting, an equivalence between the ability to obtain one statistical experiment by garbling another and dominance across decision problems.  [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11764511/?utm_source=chatgpt.com)

General mathematical resource theories also establish abstract preorders based on which resources can be transformed into others using admissible processes.  [arXiv](https://arxiv.org/abs/1409.5531?utm_source=chatgpt.com) [Cambridge University Press](https://www.cambridge.org/core/journals/mathematical-structures-in-computer-science/article/resource-convertibility-and-ordered-commutative-monoids/C0D57AE7683BAA911F3F270ABD82A4E9?utm_source=chatgpt.com)

And contract-based design already provides formal methods for deciding when components can be substituted while preserving system properties.  [Emerald Publishing](https://www.emerald.com/fteda/article-abstract/12/2-3/124/1320867/Contracts-for-System-Design?redirectedFrom=PDF&utm_source=chatgpt.com)

Your research could investigate an extension or synthesis incorporating **physical resource expenditure, computational behavior, interfaces and task-dependent performance simultaneously**\.

I cannot claim that this particular extension is novel without a dedicated review of these fields. But this is the specific intersection I would investigate first.

# 7. A concrete theoretical result to aim for

I would formulate the first major research objective as follows\:

> Establish necessary or sufficient conditions under which an abstraction of physical computational systems preserves Pareto dominance under composition.

For a restricted class of systems, suppose the abstraction is

$$
\alpha:\mathsf S\longrightarrow\mathsf C
$$

where $\mathsf C$ represents a computational contract containing information about externally observable behavior, interfaces, resources and physical constraints.

A desirable property would be\:

$$
\alpha(A)\succeq\alpha(B)
\implies
A\succeq_{\mathcal K}B.
$$

This is a soundness requirement.

A stronger property would be the converse\:

$$
A\succeq_{\mathcal K}B
\implies
\alpha(A)\succeq\alpha(B).
$$

That would establish completeness relative to the selected contexts and objectives.

Together, they would give\:

$$
\boxed{
\alpha(A)\succeq\alpha(B)
\iff
A\succeq_{\mathcal K}B
}
$$

This is a candidate theoretical objective, not a proven result.

It would have a significant consequence: one could compare physical computational systems using abstract representations while preserving the information necessary for architecture-level optimization.

Naturally, such a result may only hold for restricted classes of systems. An equally valuable contribution could be demonstrating that certain commonly used abstractions are fundamentally insufficient.

For example, an abstraction retaining only marginal accuracy, expected energy and average latency may fail to preserve the consequences of correlated errors or synchronized interactions.

That could lead to a hierarchy of abstractions with different guarantees.

# 8. Why biology and chemistry are more than additional substrates

I would not incorporate biology simply by adding another row to a hardware comparison table.

Biological and chemical systems expose assumptions that conventional computer architectures often take for granted.

**Conventional computational abstraction**

```svg
<svg viewBox="0 0 150 145" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="20" y="10" width="110" height="28" rx="6" fill="none" stroke="currentColor" stroke-opacity=".5" /><text x="75" y="28" font-size="11" text-anchor="middle" fill="currentColor">Input</text><path d="M75 38 V53 M71 49 L75 54 L79 49" stroke="currentColor" fill="none" /><rect x="20" y="54" width="110" height="38" rx="6" fill="#94a3b8" fill-opacity=".17" stroke="#94a3b8" /><text x="75" y="77" font-size="11" text-anchor="middle" fill="currentColor">Fixed system</text><path d="M75 92 V107 M71 103 L75 108 L79 103" stroke="currentColor" fill="none" /><rect x="20" y="108" width="110" height="28" rx="6" fill="none" stroke="currentColor" stroke-opacity=".5" /><text x="75" y="126" font-size="11" text-anchor="middle" fill="currentColor">Output</text></svg>
```

Architecture and operating assumptions largely specified externally.

**Adaptive physical abstraction**

Computation, physical maintenance and structural adaptation can be coupled.

A broad theory should eventually accommodate systems that modify their own architecture, consume resources to maintain their physical organization, develop new computational mechanisms over time and interact continuously with their environment.

This suggests that the appropriate object of optimization may not be a fixed architecture.

It could instead be an **evolving computational system or a policy governing its evolution**\.

A schematic formulation would be\:

$$
\begin{aligned}
\dot{x}&=F(x,\theta,m,e)\\
\dot{\theta}&=G(x,\theta,m,e)\\
\dot{m}&=H(x,\theta,m,e)
\end{aligned}
$$

where $x$ is computational state, $\theta$ adaptable parameters, $m$ physical organization and $e$ environment.

The first equation describes computation, the second adaptation, and the third structural change. In real biological systems these distinctions may be imperfect; they are modeling abstractions.

This could eventually connect your research to artificial life, evolutionary computation, morphological computing, embodied cognition, systems biology and nonequilibrium thermodynamics.

The philosophical implications are interesting: computation and learning might not always be separable activities, and hardware and software might not always be separable entities.

However, I would defer the fully evolving-system theory until after establishing results for fixed open physical systems.

# 9. An even broader research direction: computational phase space

I would consider developing the concept of a **computational design space** in which digital computers, neural networks, biological systems and unconventional physical architectures are represented as points or families of points.

Different regions would correspond to different physical, dynamical and computational properties.

Instead of asking which paradigm is best, we investigate how the optimal set changes with the problem.

## Illustrative computational design-regime diagram

Each region represents the lowest-cost architecture under a simplified hypothetical model of precision requirements and interface costs.

Required precision

*（可调节滑块：范围 0 – 100，步长 1）*

Interface conversion cost

*（可调节滑块：范围 0 – 50，步长 1）*

---

Preferred architecture under these assumptions

All equations and boundaries are synthetic. This illustrates design-regime selection, not measured technology performance or a thermodynamic phase transition.

A mature theory could produce much higher-dimensional versions of these maps.

The research contribution would be deriving the boundaries from explicit models of the physical systems, computational tasks and resource constraints.

Such diagrams could eventually answer questions like: under what conditions does photonic computing become advantageous? When does physical adaptation outperform externally controlled training? When does the cost of conversion make heterogeneous architectures inferior? When is computation directly within a biological or chemical environment more efficient than sensing, digitizing and processing externally?

This would be a useful output of the theory, rather than the theory itself.

# 10. Which direction is most worth pursuing?

My assessment, considering theoretical depth, overlap with existing research and your resource constraints, is the following.

| Direction | Potential contribution | Difficulty |
|--------|--------|--------|
| Unified ontology of computational paradigms | Valuable foundation and review | Moderate |
| Formal definition of resource-constrained computation | Foundational mathematical contribution | High |
| Contextual computational dominance | Precise theorems and counterexamples | High |
| Compositional preservation of Pareto optimality | Strong connection to existing mathematics | High |
| Computational design-regime diagrams | Constructive applications and numerical results | Moderate–high |
| Unified biological and artificial adaptation | Major interdisciplinary extension | Very high |
| Universal physical computational complexity | Fundamental theoretical physics and CS | Very high |

These are qualitative judgments, not measured probabilities of research success.

I would focus on the middle three: **resource-constrained computation, contextual dominance and compositional optimality.**

They are sufficiently general to support your broader ambition, yet sufficiently specific to make mathematical progress without access to expensive hardware.

# 11. How I would structure the actual research program

Rather than beginning by writing a paper claiming to unify all of computation, I would proceed through five connected stages.

## 1

**Systematic foundational review**

Extract and compare definitions, axioms, mathematical objects, assumptions and limitations of existing theories.

Output: a theoretical correspondence matrix and a defensible identification of research gaps.

---

## 2

**Minimal mathematical framework**

Define physical systems, computational behaviors, tasks, interfaces, admissible protocols and resource models.

Output: explicit definitions and mappings from established frameworks into the proposed framework.

---

## 3

**Theorems and counterexamples**

Study contextual dominance, abstraction soundness, interface effects and compositional resource optimization.

Output: rigorous mathematical results, including limitations and impossibility results where appropriate.

---

## 4

**Constructive design theory**

Connect the framework to monotone co-design, multi-objective optimization and computational design-regime analysis.

Output: algorithms, Pareto frontiers and reproducible numerical case studies.

---

## 5

**Extensions beyond conventional computation**

Incorporate chemical dynamics, biological adaptation, self-modifying architectures and environment-coupled systems.

Output: broader theory and analysis of its generalization limits.

## The first paper

I would consider a paper with the following title\:

**Toward a Resource-Aware Theory of Physical Computation: Foundations, Compositionality, and Task-Dependent Optimality**

Its foundational review would not simply summarize computational technologies. It would compare mathematical frameworks according to a consistent set of questions.

| Framework | Defines computation? | Includes physical dynamics? | Compositional? | Resource-aware? | Supports design optimization? |
|--------|--------|--------|--------|--------|--------|
| Turing computation | Yes | Abstracted | In restricted senses | Extensions | Not its primary goal |
| Abstraction/Representation Theory | Yes | Yes | Addresses composition | Not central | Not central |
| Fluent Computing | Foundational proposal | Yes | Proposed hierarchy | Not central | Not established |
| Dynamical capacity theory | Restricted capabilities | Yes | Limited by formalism | Not general | Not central |
| Mathematical resource theories | General process framework | Through instantiation | Yes | Yes | Through instantiation |
| Mathematical co-design | Functionality-based | Through instantiation | Yes | Yes | Yes |
| Stochastic thermodynamics | Physical information processing | Yes | Model-dependent | Thermodynamic costs | Model-dependent |
| Proposed synthesis | Intended | Intended | Intended | Intended | Intended |

This is a preliminary qualitative matrix, not an exhaustive assessment of every extension of each theory. Refining and rigorously justifying such a matrix would itself be part of the literature review.

# 12. What mathematics I would prioritize

You do not need to master every relevant discipline before beginning.

| Priority | Mathematical area | Role |
|--------|--------|--------|
| 1 | Order theory and lattice theory | Dominance, feasibility, capability inclusion |
| 2 | Multi-objective optimization | Pareto frontiers and preference-based design |
| 3 | Dynamical systems and control theory | Physical evolution and open systems |
| 4 | Probability and stochastic processes | Noise, uncertainty and physical interactions |
| 5 | Information and decision theory | Computational capability and task-dependent comparison |
| 6 | Formal semantics and contract theory | Equivalence, substitution and compositionality |
| 7 | Category theory | General mathematical composition |
| 8 | Stochastic thermodynamics | Physical resource bounds |
| 9 | Learning theory | Adaptation, generalization and sample complexity |
| 10 | Chemical and biological systems theory | Extensions to natural computing |

I would begin with ordinary set theory, relations, partial orders and stochastic dynamical systems.

Category theory may eventually provide an elegant unifying language, but I would not introduce it merely to make the framework appear more sophisticated. Use it when it solves a specific compositional problem.

# 13. Research groups whose work I would follow

| Researcher or institution | Relevant research |
|--------|--------|
| Herbert Jaeger — University of Groningen | Generalized physical and unconventional computation |
| Andrea Censi — ETH Zürich | Mathematical co-design |
| Gioele Zardini — MIT | Compositional optimization and task-driven co-design |
| David Wolpert — Santa Fe Institute | Thermodynamics of computation |
| John Baez — UC Riverside | Compositional mathematics and chemical reaction networks |
| Tobias Fritz | Mathematical resource theories |
| Nima Dehghani and Gianluca Caterina | Category-theoretic physical computation |
| Stefan Fischer and collaborators | Heterogeneous physical neural computing |

Their publications represent different pieces of the proposed intellectual framework. I would follow the citations between their research communities particularly closely, because those connections may reveal either unexplored intersections or prior work that already addresses the proposed synthesis.

# 14. Where I would draw the line between review and originality

This is particularly important if your objective is to eventually publish theoretical research.

A comprehensive definition, even if elegant, is not necessarily a substantial theoretical contribution.

A stronger paper would establish at least one of the following\:

- An equivalence between two previously separate mathematical frameworks.
- A generalization that strictly includes existing frameworks as special cases.
- A counterexample demonstrating why an established abstraction is insufficient.
- A theorem establishing when physical systems can be substituted without losing system-level optimality.
- A constructive method for computing achievable frontiers under explicitly stated physical assumptions.
- An impossibility result showing that no abstraction retaining only certain information can preserve the required properties.

Personally, I would aim for the fourth and sixth.

Both could be investigated using finite-state systems, simple stochastic channels, toy architectures and formal mathematics. Neither requires fabricating photonic processors, accessing biological laboratories or training expensive LLMs.

# 15. My overall assessment

The most ambitious interpretation of your idea is a unification of\:

$$
\underbrace{\text{Physics}}_{\text{what can exist}}
+
\underbrace{\text{Computation}}_{\text{what can be achieved}}
$$

$$
+
\underbrace{\text{Complexity}}_{\text{at what cost}}
+
\underbrace{\text{Learning}}_{\text{how it adapts}}
$$

$$
+
\underbrace{\text{Architecture}}_{\text{how it is organized}}
+
\underbrace{\text{Decision theory}}_{\text{what is preferable}}.
$$

But I think the most defensible first research question is substantially narrower\:

> **Can we characterize physical computational systems through abstractions that preserve task-dependent computational capabilities and resource trade-offs under composition?**

If that can be answered rigorously, it supplies a foundation upon which the Pareto-optimal design theory you envision could be constructed.

It also leaves open the possibility of expanding beyond conventional hardware into chemical, biological, embodied and adaptive computation.

My literature search was targeted, not an exhaustive systematic review through November 2026. In particular, existing resource theories, formal semantics, contract-based design and mathematical co-design overlap considerably with the proposed mathematical direction. The proposed definitions and theorem objectives are illustrative and their originality remains to be established.

Nevertheless, I would pursue this direction because it is not fundamentally dependent on experimental infrastructure. Its first advances could be conceptual and mathematical.

The ultimate intellectual objective would be to move beyond a theory that tells us whether a system can compute, toward one that tells us **which physically realizable computational systems should exist for a given problem, under given constraints, and why.**

---

# you asked

message time: 2026-11-25 23:50:27

I like you assessment. Let’s now go to the most fundamental and abstracted, but simplest, ideas that we seek to pursue. Let’s focus on the main and most fundamental motivation and necessities for defining such a unified theory (or just review it). Let’s focus on describing in the simplest but most precise and valuable (and concise) way the major goal and the sub-goals in order to achieve it. Keep it simple, concise, precise, accurate, and valuable

---

# chatgpt response

## 1. Fundamental motivation

Computation is a physical process. Yet computational systems are generally studied through separate frameworks that emphasize different aspects of their nature: physics, information, dynamics, architecture, learning and resource efficiency.

This fragmentation makes it difficult to systematically understand, compare, combine and optimize fundamentally different computational systems.

The motivation is therefore to establish a common theoretical foundation that connects **what physical systems can do, what they can compute, and at what cost.**

## 2. Fundamental research question

**What makes a physical system computationally suitable for a given problem, and how can we characterize, compare and combine such systems to achieve optimal computation?**

## 3. Major goal

Develop a unified, substrate-independent theoretical framework for the characterization, comparison, composition and optimization of physical computational systems, accounting for their intrinsic properties, computational capabilities, task requirements and resource constraints.

The framework should accommodate digital, analog, photonic, chemical, biological and other computational systems, without privileging any particular paradigm.

## 4. Fundamental sub-goals

| Sub-goal | Fundamental question |
|--------|--------|
| **I. Unification** | How can existing definitions, theories and paradigms of computation be reconciled? |
| **II. Characterization** | What fundamental properties define a physical computational system and its capabilities? |
| **III. Comparison** | How can computational systems be meaningfully compared under equivalent tasks and constraints? |
| **IV. Composition** | How do computational capabilities and resource requirements change when systems interact? |
| **V. Optimization** | Which physically realizable systems or combinations are optimal for given objectives and constraints? |

These sub-goals form a logical progression\:

## 5. Essential theoretical requirements

The framework should be\:

- **Substrate-independent\:** applicable across fundamentally different physical mechanisms.
- **Physically grounded\:** respecting physical laws and realizability constraints.
- **Compositional\:** accounting for interactions between computational systems.
- **Resource-aware\:** incorporating the costs and limitations of computation.
- **Task-dependent\:** recognizing that computational suitability depends on the problem.
- **Generalizable\:** accommodating learning, adaptation, uncertainty and structural evolution.
- **Decision-oriented\:** enabling the identification of achievable trade-offs and Pareto-optimal solutions.

## 6. Fundamental perspective

I would distinguish three central objects of study\:

| Object | Meaning |
|--------|--------|
| **System** | What is physically realizable. |
| **Task** | What computational behavior is required. |
| **Resources** | What is required to achieve that behavior. |

The fundamental object of the theory would be the **relationship between these three**, including how that relationship changes through composition, adaptation and environmental interaction.

## 7. Initial research scope

The first step should be a critical and integrative review of existing theoretical frameworks to determine\:

- What has already been unified.
- What remains disconnected.
- What assumptions restrict existing theories.
- Whether a more general framework is necessary.

This avoids assuming in advance that an entirely new theory is required. The contribution could be a synthesis, an extension, or a genuinely new formalism, depending on what the review establishes.

---

## The essence, in one sentence

**To understand the relationship between physical mechanisms, computational capabilities and resource requirements sufficiently well to determine what computational systems are best suited to which problems, under which conditions, and why.**

That is the formulation I would retain as the guiding motivation for the entire research program. Everything else—including heterogeneous architectures, biological computation, physical learning and Pareto optimization—should emerge naturally from it rather than being imposed as a starting assumption.

---

# you asked

message time: 2026-11-26 00:19:32

Tackle the question in depth then. Search for as much sources and literature as you can to understand everything there is so far to tackle “To understand the relationship between physical mechanisms, computational capabilities and resource requirements sufficiently well to determine what computational systems are best suited to which problems, under which conditions, and why”.

Search as deep and for as long as you can. Keep it precise, accurate, and highly valuable and relevant

---

# chatgpt response

I’ll organize this as a foundational literature review, moving from the meaning of physical computation to resource bounds, task-dependent capabilities, composition, learning and optimal design. I’ll prioritize primary sources, distinguish established results from open questions, and identify the strongest connections between research traditions.

# Toward a unified theory of physical computation

*A foundational literature review and theoretical research agenda*

## 1. The central research problem

> To understand the relationship between physical mechanisms, computational capabilities and resource requirements sufficiently well to determine what computational systems are best suited to which problems, under which conditions, and why.

This question is considerably broader than heterogeneous computing, unconventional computing, neuromorphic engineering or hardware–software co-design.

It encompasses three fundamental scientific questions\:

1. **Possibility\:** What computations can a physical system realize?
2. **Efficiency\:** What physical, computational and informational resources does it require?
3. **Optimality\:** Which realizable systems are preferable for particular problems, environments and objectives?

The existing literature provides substantial theoretical foundations for all three. However, these foundations are distributed across disciplines that use different mathematical objects, assumptions and definitions of computation.

The principal opportunity, therefore, may not be to invent an entirely new theory of computation, but to establish the missing mathematical relationships between existing theories.

My approach in this review is to investigate those foundations, identify their intersections and limitations, and determine where a unified framework could provide genuine additional explanatory or predictive value.

---

# Part I — Mapping the intellectual foundations

## 2. The research landscape

The following is an initial conceptual map of the disciplines directly relevant to the central question.

Conceptual research map. The disciplines overlap; they are not independent components.

| Research field | What it contributes to our question |
|--------|--------|
| Theory of physical computation | What distinguishes computation from ordinary physical evolution? |
| Computability theory | What can be computed in principle? |
| Computational complexity | What resources are required as problems grow? |
| Dynamical systems | How do physical state, time, memory and interactions produce computational behavior? |
| Information theory | What information can be represented, transmitted and recovered? |
| Thermodynamics of computation | What physical costs and limits govern information processing? |
| Learning theory | What can be learned, with what data, resources and guarantees? |
| Compositional systems theory | How do interacting systems acquire system-level capabilities? |
| Biological and chemical computing | How do computation, adaptation and physical organization coexist? |
| Mathematical co-design | How can feasible implementations be optimized jointly? |
| Decision theory | How should competing feasible solutions be selected? |

An adequate unified framework would not necessarily replace these disciplines. Ideally, it would supply a common language in which their results become mutually applicable.

A crucial point is that **computability, computational capability, practical efficiency and optimality are different concepts**\. A theory must preserve these distinctions.

# Part II — What the literature already establishes

## 3. What is physical computation?

This is the first foundational problem. Before comparing different computational systems, we need to establish what qualifies as one.

### 3.1. Classical computation and its limitations

The classical theory of computation, established through the work of Turing, Church and others, provides rigorous mathematical definitions of algorithms, computability and universality.

It deliberately abstracts away physical implementation. This abstraction is one of its greatest strengths: the same algorithm can be realized by physically different machines.

However, it does not, by itself, provide the concepts necessary to determine which physical implementation is preferable.

Two systems may be equivalent in terms of computability while differing substantially in\:

- Energy consumption and execution time.
- Representation, precision and reliability.
- Memory organization and communication.
- Adaptability and learning.
- Physical scalability and operating conditions.

The distinction between abstract and concrete computation is an established foundational problem, extensively examined in the philosophy of computer science.  [plato.stanford.edu](https://plato.stanford.edu/archives/sum2022/entries/computation-physicalsystems/?utm_source=chatgpt.com)

### 3.2. The most important general theories

| Work | Fundamental contribution |
|--------|--------|
| Horsman et al. (2014), [When does a physical system compute?](https://doi.org/10.1098/rspa.2014.0182) | Formal relationship between physical evolution and abstract computational evolution. |
| Piccinini (2015), [Physical Computation: A Mechanistic Account](https://academic.oup.com/book/27745) | Mechanistic account distinguishing genuine computational mechanisms from arbitrary physical processes. |
| Horsman et al. (2020), [The representational entity in physical computing](https://doi.org/10.1007/s11047-020-09805-3) | Extends representation theory to include nonhuman and biological computing entities. |
| Jaeger (2021), [Toward a generalized theory comprising digital, neuromorphic, and unconventional computing](https://arxiv.org/abs/2011.12013) | Examines the conceptual foundations for a theory encompassing fundamentally different computing paradigms. |
| Jaeger et al. (2023), [Toward a formal theory for computing machines made out of whatever physics offers](https://doi.org/10.1038/s41467-023-40533-1) | Proposes Fluent Computing, a bottom-up mathematical approach beginning with physical processes. |
| Dehghani &amp; Caterina (2024), [Physical computing: a category theoretic perspective](https://doi.org/10.1088/2632-072X/ad6051) | Develops formal descriptions of physical computation and system composition using category theory. |

These are among the most directly relevant foundational works identified.  [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4123767/?utm_source=chatgpt.com) [academic.oup.com](https://academic.oup.com/book/27745?utm_source=chatgpt.com) [link.springer.com](https://link.springer.com/article/10.1007/s11047-020-09805-3?utm_source=chatgpt.com) [research.rug.nl](https://research.rug.nl/en/publications/toward-a-generalized-theory-comprising-digital-neuromorphic-and-u/?utm_source=chatgpt.com) [nature.com](https://www.nature.com/articles/s41467-023-40533-1?utm_source=chatgpt.com) [doi.org](https://doi.org/10.1088/2632-072X/ad6051?utm_source=chatgpt.com)

### 3.3. Abstraction/Representation Theory

Horsman and colleagues provide a particularly useful mathematical starting point.

Their framework distinguishes the physical evolution of a system from the corresponding abstract computational evolution.

```svg
<svg viewBox="0 0 340 230" width="100%" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="currentColor" stroke-opacity=".5"><rect x="22" y="20" width="108" height="48" rx="7" /><rect x="210" y="20" width="108" height="48" rx="7" /><rect x="22" y="153" width="108" height="48" rx="7" /><rect x="210" y="153" width="108" height="48" rx="7" /><path d="M130 44 H210 l-6 -4 M210 44 l-6 4" /><path d="M76 153 V68 l-4 6 M76 68 l4 6" /><path d="M264 153 V68 l-4 6 M264 68 l4 6" /></g><path d="M130 177 H210 l-6 -4 M210 177 l-6 4" stroke="#0d9488" stroke-width="2" fill="none" /><g fill="currentColor" text-anchor="middle"><text x="76" y="39" font-size="11">Abstract input</text><text x="76" y="55" font-size="14" font-weight="600">x</text><text x="264" y="39" font-size="11">Abstract output</text><text x="264" y="55" font-size="14" font-weight="600">f(x)</text><text x="76" y="172" font-size="11">Physical state</text><text x="76" y="188" font-size="14" font-weight="600">s</text><text x="264" y="172" font-size="11">Evolved state</text><text x="264" y="188" font-size="14" font-weight="600">Φ(s)</text><text x="170" y="33" font-size="10">Computation</text><text x="170" y="166" font-size="10" fill="#0d9488">Physical evolution</text><text x="121" y="111" font-size="10">Representation</text><text x="219" y="111" font-size="10">Representation</text></g></svg>
```

Simplified representation of the physical–abstract commuting diagram underlying Abstraction/Representation Theory.

Using a simplified engineering formulation, let\:

- $E$ encode the abstract input into a physical state.
- $\Phi$ describe the physical evolution.
- $D$ decode the resulting physical state.
- $f$ describe the desired abstract computation.

A correct implementation would approximately satisfy\:

$$
D\circ\Phi\circ E\approx f.
$$

This seemingly simple relation is foundational.

It allows us to describe electronic, photonic, mechanical, biological and chemical computation without requiring them to implement the same internal processes.

It also prevents a common mistake: assuming that every physical system automatically constitutes a useful computer merely because its dynamics can be described mathematically.

The physical process must realize an appropriate computational relationship under admissible representations and operating conditions.  [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4123767/?utm_source=chatgpt.com) [link.springer.com](https://link.springer.com/article/10.1007/s11047-020-09805-3?utm_source=chatgpt.com)

### 3.4. Fluent Computing

Jaeger, Noheda and van der Wiel approach the problem from a different direction.

They argue that unconventional computing needs a foundational engineering theory that starts from measurable physical phenomena instead of imposing the structure of conventional symbolic algorithms.

Their proposed Fluent Computing framework aims to describe how observable physical processes can be organized into increasingly abstract computational structures.  [nature.com](https://www.nature.com/articles/s41467-023-40533-1?utm_source=chatgpt.com)

This is important because a general theory should accommodate both\:

- **Implementation-oriented computation\:** begin with an abstract computation and find a physical system that realizes it.
- **Physics-oriented computation\:** begin with a physical system and discover what computational behaviors its dynamics naturally support.

Your proposed framework should encompass both directions.

### What remains unresolved

A satisfactory account of physical computation does not automatically establish its practical usefulness, efficiency or optimality.

Abstraction/Representation Theory and Fluent Computing provide foundational concepts. They are not, by themselves, general-purpose methods for predicting the Pareto-optimal physical architecture for a given learning or computational task.

**Implication for our research\:** use these theories as foundations, but extend the investigation from computational realization to resource-constrained computational realization.

---

## 4. Computability and complexity across physical paradigms

An important discovery in the literature is that substantial efforts have already been made to establish formal relationships between discrete computation and continuous physical dynamics.

### Foundational literature

| Work | Relevance |
|--------|--------|
| Turing (1936), *On Computable Numbers, with an Application to the Entscheidungsproblem* | Foundations of discrete computability. |
| Shannon (1941), *Mathematical Theory of the Differential Analyzer* | Mathematical foundations of general-purpose analog computing. |
| Blum, Shub &amp; Smale (1989), [On a theory of computation and complexity over the real numbers](https://research.ibm.com/publications/on-a-theory-of-computation-and-complexity-over-the-real-numbers-np-completeness-recursive-functions-and-universal-machines) | Computational complexity over real-valued representations. |
| Siegelmann &amp; Fishman (1998), [Analog computation with dynamical systems](https://www.sciencedirect.com/science/article/pii/S0167278998000578) | Relates continuous dynamics to computational complexity classes. |
| Maass &amp; Orponen (1996), [On the effect of analog noise in discrete-time analog computations](https://papers.neurips.cc/paper_files/paper/1996/hash/33ceb07bf4eeb3da587e268d663aba1a-Abstract.html) | Demonstrates how noise can fundamentally restrict particular analog computational models. |
| Bournez, Graça &amp; Pouly (2017), [Polynomial Time Corresponds to Solutions of Polynomial Ordinary Differential Equations of Polynomial Length](https://arxiv.org/abs/1609.08059) | Establishes a rigorous correspondence between classical complexity and a continuous-time computational model. |
| Bournez &amp; Pouly (2018), [A Survey on Analog Models of Computation](https://arxiv.org/abs/1805.05729) | Comprehensive mathematical survey of continuous and analog computational models. |

 [sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0890540117301876?utm_source=chatgpt.com) [research.ibm.com](https://research.ibm.com/publications/on-a-theory-of-computation-and-complexity-over-the-real-numbers-np-completeness-recursive-functions-and-universal-machines?utm_source=chatgpt.com) [sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0167278998000578?utm_source=chatgpt.com) [papers.neurips.cc](https://papers.neurips.cc/paper_files/paper/1996/hash/33ceb07bf4eeb3da587e268d663aba1a-Abstract.html?utm_source=chatgpt.com) [arxiv.org](https://arxiv.org/abs/1609.08059?utm_source=chatgpt.com) [arxiv.org](https://arxiv.org/abs/1805.05729?utm_source=chatgpt.com)

### 4.1. A particularly significant result: computation through differential equations

Bournez, Graça and Pouly characterize polynomial-time computation through solutions of polynomial ordinary differential equations whose trajectories have polynomial length.

Their results establish computability and complexity equivalences between Turing computation and a suitably formalized general-purpose analog computational model.  [arxiv.org](https://arxiv.org/abs/1609.08059?utm_source=chatgpt.com)

This is directly relevant to our objective because it demonstrates that apparently different computational paradigms can share rigorous mathematical foundations.

However, mathematical equivalence is not the same as physical equivalence.

The existence of a differential equation that realizes an algorithm efficiently under a particular mathematical complexity measure does not establish that a physical device implementing that equation will be equally efficient in energy, area, robustness or fabrication cost.

That distinction must be maintained throughout the research.

### 4.2. The importance of precision and noise

Some idealized continuous computational models appear exceptionally powerful because real-valued states can theoretically encode enormous amounts of information.

But physical representation is constrained by noise, measurement, finite precision and the resources necessary to maintain distinguishable states.

Maass and Orponen demonstrate severe computational restrictions resulting from noise in their particular class of analog models. Their result should not be generalized to every noisy analog computer, but it illustrates why physical assumptions are indispensable.  [papers.neurips.cc](https://papers.neurips.cc/paper_files/paper/1996/hash/33ceb07bf4eeb3da587e268d663aba1a-Abstract.html?utm_source=chatgpt.com)

The correct hierarchy is\:

**Mathematical computability**

Can an abstract mathematical system realize the computation?

**Physical realizability**

Can the required mathematical behavior be implemented physically?

**Resource-constrained feasibility**

Can it be implemented with sufficient accuracy under available resources?

**Comparative optimality**

Is this implementation preferable to its alternatives?

**Implication for our research\:** universality and traditional complexity classes are necessary foundational concepts, but they are insufficient comparative measures of physical computational suitability.

---

## 5. Computational resources and the physics of computation

This is arguably the strongest established research area connecting physics directly to computational resource requirements.

Its central idea is that computation cannot be separated from the physical processes that realize it.

### 5.1. Essential literature

| Work | Main contribution |
|--------|--------|
| Landauer (1961), [Irreversibility and Heat Generation in the Computing Process](https://doi.org/10.1147/rd.53.0183) | Thermodynamic implications of logically irreversible information processing. |
| Bennett (1973), [Logical Reversibility of Computation](https://doi.org/10.1147/rd.176.0525) | Demonstrates how computations can be organized reversibly. |
| Lloyd (2000), [Ultimate physical limits to computation](https://doi.org/10.1038/35023282) | Physical limits connecting energy, speed, information storage and physical degrees of freedom. |
| Markov (2014), [Limits on fundamental limits to computation](https://doi.org/10.1038/nature13570) | Integrates physical space, manufacturing, energy, algorithms and engineering constraints. |
| Boyd, Mandal &amp; Crutchfield (2018), [Thermodynamics of Modularity](https://doi.org/10.1103/PhysRevX.8.031036) | Establishes additional thermodynamic costs associated with modular computation. |
| Wolpert (2019), [The stochastic thermodynamics of computation](https://arxiv.org/abs/1905.05669) | Connects stochastic thermodynamics, information theory and computational models. |
| Wolpert et al. (2024), [Is stochastic thermodynamics the key to understanding the energy costs of computation?](https://doi.org/10.1073/pnas.2321112121) | Research agenda connecting thermodynamic resources to computational complexity across artificial and biological systems. |
| Kardeş et al. (2024), [Thermodynamics of computations with absolute irreversibility, unidirectional transitions, and stochastic computation times](https://doi.org/10.1103/PhysRevX.14.021026) | Extends thermodynamic analysis to important characteristics of realistic computational processes. |

 [nature.com](https://www.nature.com/articles/35023282?utm_source=chatgpt.com) [nature.com](https://www.nature.com/articles/nature13570?utm_source=chatgpt.com) [journals.aps.org](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.8.031036?utm_source=chatgpt.com) [Scilit](https://www.scilit.com/publications/2af4ef2be35a41970c2ea5cdef647b0f?utm_source=chatgpt.com) [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/39471216/?utm_source=chatgpt.com) [journals.aps.org](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.14.021026?utm_source=chatgpt.com)

### 5.2. Landauer's principle is foundational, but insufficient

Under standard assumptions, resetting an initially unbiased bit to a definite state at temperature $T$ requires at least\:

$$
Q_{\min}=k_BT\ln 2
$$

of heat dissipation in the ideal limiting process.

This is not a universal energy cost per logic gate, floating-point operation or neural-network operation.

Logical reversibility, physical implementation, input distributions, finite-time constraints and the surrounding thermodynamic environment all affect actual resource requirements.  [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC11551414/?utm_source=chatgpt.com)

Consequently, we cannot compare arbitrary computational technologies merely by counting operations and multiplying by the Landauer limit.

A more general physical resource theory must account for state transitions, information loss, control protocols, timescales and environmental coupling.

### 5.3. Physical resources are interdependent

One of the strongest motivations for your proposed Pareto approach is that physical resources cannot generally be optimized independently.

| Resource trade-off | Physical or computational origin |
|--------|--------|
| Energy–time | Faster physical transitions can require greater dissipation under finite-time constraints. |
| Energy–accuracy | Reliable information processing can require additional physical resources. |
| Space–time | Additional processing units or memory can reduce execution time. |
| Memory–communication | Local storage can reduce repeated information transfer. |
| Modularity–energy | Local operations may fail to exploit global physical or informational correlations. |
| Adaptability–maintenance | Reconfiguration and adaptation can impose additional costs. |

Research on finite-time thermodynamics and nonequilibrium information processing already provides rigorous examples of such trade-offs.  [link.springer.com](https://link.springer.com/article/10.1007/s10955-022-02871-0?utm_source=chatgpt.com) [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC9684527/?utm_source=chatgpt.com) [journals.aps.org](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.8.031036?utm_source=chatgpt.com)

### 5.4. Architecture can affect fundamental physical cost

The 2018 paper *Thermodynamics of Modularity* is particularly important.

The authors show that localized modular information processing can introduce additional thermodynamic dissipation because localized operations cannot exploit all global correlations available to a more integrated process.

This additional cost depends on the organization of the computational system, not merely on the abstract function being computed.  [journals.aps.org](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.8.031036?utm_source=chatgpt.com)

That is a direct theoretical precedent for your idea that physical and architectural properties should be optimized jointly.

### 5.5. Computation includes information movement

Classical computer science also contains resource models extending beyond the number of arithmetic operations.

Hong and Kung's 1981 paper, [I/O Complexity: The Red-Blue Pebble Game](https://doi.org/10.1145/800076.802486), provides mathematical lower bounds on data movement between memory levels for computational algorithms.  [doi.org](https://doi.org/10.1145/800076.802486?utm_source=chatgpt.com)

This gives theoretical support to the motivation for in-memory computing, distributed computation and physically integrated processing.

A more complete cost representation should therefore consider at least\:

$$
\mathbf R=
(E,T,M,V,B,\ldots)
$$

where the components may represent energy, time, memory, physical volume and communication.

Additional dimensions will depend on the physical system and task.

**Implication for our research\:** the relevant object is not computational cost as a single number, but the joint set of achievable physical and computational resource requirements.

## 6. What determines computational capability?

This is the part of the literature I find most directly relevant to the scientific core of your question.

We want to understand not merely whether a physical system can compute, but **how its intrinsic physical and dynamical properties determine the types of problems it can solve efficiently.**

### 6.1. Dynamical systems and information-processing capacity

**[Information Processing Capacity of Dynamical Systems](https://www.nature.com/articles/srep00514)**

Dambre, Verstraeten, Schrauwen &amp; Massar · Scientific Reports · 2012

Develops a substrate-independent mathematical characterization of the information-processing capabilities of dynamical systems, including nonlinear computation and temporal memory.

The authors investigate what functions of an input history can be reconstructed from the observable state of an input-driven dynamical system.

For a target function $f$, a simplified population-level expression of the capacity measure is\:

$$
C_f=
1-
\frac{\min_w\mathbb E[(f-w^\top x)^2]}
{\mathbb E[f^2]}.
$$

Here $x$ denotes the observable system state, and $w$ represents a linear readout.

Under suitable assumptions, the sum of capacities over an orthonormal family of target functions is bounded by the number of linearly independent observable variables. With appropriate completeness and fading-memory conditions, that bound can be attained.

Their framework reveals trade-offs between nonlinear processing and memory, including in recurrent neural networks and reaction-diffusion systems.  [nature.com](https://www.nature.com/articles/srep00514?utm_source=chatgpt.com) [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/22816038/?utm_source=chatgpt.com)

This is especially valuable because it supplies a mathematical bridge between\:

$$
\text{Physical dynamics}
\longrightarrow
\text{Computational capabilities}.
$$

However, it does not directly provide\:

$$
\text{Computational capabilities}
\longrightarrow
\text{Optimal physical architecture}.
$$

For that, physical costs and task structure must also be incorporated.

### 6.2. Connecting computational capacity to actual tasks

**[Deriving task specific performance from the information processing capacity of a reservoir computer](https://doi.org/10.1515/nanoph-2022-0415)**

Hülser, Köster, Lüdge &amp; Jaurigue · Nanophotonics · 2023

Provides an analytical relationship between individual information-processing capacities and task-specific performance.

This paper is exceptionally relevant to your research question.

The authors find that the total information-processing capacity of a reservoir is a poor predictor of its performance on particular benchmark tasks.

They instead derive an expression relating task error to a weighted combination of individual capacities. The formal result requires the appropriate relationship between the distributions used to characterize the reservoir and evaluate the task.  [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/39634362/?utm_source=chatgpt.com)

This suggests a very important general principle\:

**The distribution of computational capabilities matters more than an aggregate measure of computational power when the objective is to solve a particular problem.**

Imagine two systems with the same total information-processing capacity\:

## Illustrative computational capability profiles

Hypothetical values, not experimental measurements.

System A

System B

Their suitability would differ depending on the required task.

This is a much more useful starting point for a general theory than trying to assign every computational system a universal scalar score.

### 6.3. Further important literature

| Research | Relevance |
|--------|--------|
| [A substrate-independent framework to characterize reservoir computers (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6598063/) | Measures the range of different computational dynamics obtainable through physical reconfiguration. |
| [A refined information processing capacity metric (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10310772/) | Investigates memory–nonlinearity trade-offs and relationships with task performance. |
| [Computational Mechanics: Pattern and Prediction, Structure and Simplicity (2001)](https://csc.ucdavis.edu/~cmg/compmech/pubs/cmppss.html) | Formalizes minimal predictive representations of stochastic processes through causal states. |
| [Physical reservoir computing: a tutorial (2024)](https://doi.org/10.1007/s11047-024-09997-y) | Connects material selection, dynamics, representation, benchmarking and configuration optimization. |

 [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC6598063/?utm_source=chatgpt.com) [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC10310772/?utm_source=chatgpt.com) [csc.ucdavis.edu](https://csc.ucdavis.edu/~cmg/compmech/pubs/cmppss.html?utm_source=chatgpt.com) [link.springer.com](https://link.springer.com/article/10.1007/s11047-024-09997-y?utm_source=chatgpt.com)

The important limitation is that reservoir-computing capacity theories generally rely on particular assumptions about input-driven dynamics, readouts and task families. They are not general capability theories covering every computational paradigm.

**Implication for our research\:** a generalization of task-conditioned information-processing capacity, combined with explicit resource accounting, deserves serious investigation.

---

## 7. Which computational system is preferable for which problem?

Interestingly, this question has a longstanding precedent outside physical computing: the algorithm selection problem.

### 7.1. The algorithm selection problem

**[The Algorithm Selection Problem](https://doi.org/10.1016/S0065-2458(08)60520-3)**

John R. Rice · 1976

Rice formalizes the problem of selecting appropriate algorithms using relationships between problems, their features, available algorithms and performance criteria.  [sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0065245808605203?utm_source=chatgpt.com)

The basic structure is remarkably close to your motivation.

Problem space

Problem features

Selection mechanism

Algorithm space

Performance evaluation

Simplified algorithm-selection structure.

A natural generalization would replace the algorithm space with the space of **physically realizable computational systems**, including their algorithms, architectures, representations, learning mechanisms and substrates.

The 2019 survey [Automated Algorithm Selection: Survey and Perspectives](https://pubmed.ncbi.nlm.nih.gov/30475672/) examines decades of research into algorithm complementarity, problem features, selection, configuration and algorithm portfolios.  [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/30475672/?utm_source=chatgpt.com)

This is highly relevant literature that should be included in the review, even though it is not traditionally classified as physical computing.

### 7.2. No Free Lunch theorems

Wolpert and Macready's [No Free Lunch Theorems for Optimization (1997)](https://doi.org/10.1109/4235.585893) provide a formal connection between optimization algorithms and problem classes.

Under the particular averaging conditions of their theorems, advantages on some objective functions are compensated by disadvantages on others.  [Evolutionary Computation, IEEE Transactions on](https://cse-robotics.engr.tamu.edu/dshell/cs625/nflthrm.pdf?utm_source=chatgpt.com)

These theorems do not establish that every physical computing technology must be inferior to another on some practical task. Their assumptions are much more specific.

Their relevance is methodological: they demonstrate why statements about computational superiority must specify the problem class and evaluation conditions.

Rather than searching for one universally superior substrate, we should study the relationships between\:

$$
\text{Problem structure}
\quad\leftrightarrow\quad
\text{Computational structure}.
$$

### 7.3. Statistical decision theory and computational comparison

Another particularly powerful precedent is **Blackwell's ordering of statistical experiments**\.

In the classical finite setting, one information channel is at least as informative as another for all decision problems if and only if the second channel can be obtained from the first through an appropriate stochastic post-processing transformation.

See Blackwell's [Equivalent Comparisons of Experiments (1953)](https://doi.org/10.1214/aoms/1177729032)\.  [explore.openaire.eu](https://explore.openaire.eu/search/result?pid=10.1214%2Faoms%2F1177729032&utm_source=chatgpt.com)

Le Cam's theory of statistical experiments extends these ideas through approximate comparisons and deficiency measures.  [cambridge.org](https://www.cambridge.org/core/books/abs/comparison-of-statistical-experiments/preface/96468C12284FF301F64B262B15DF62CE?utm_source=chatgpt.com)

This literature supplies a rigorous precedent for the general idea of comparing systems by what decision-making capabilities they enable, rather than their internal implementation.

However, ordinary Blackwell comparisons do not automatically account for the physical cost of acquiring, transmitting or post-processing information.

A resource-aware comparison would need to constrain and account for those operations.

**Implication for our research\:** algorithm selection and statistical decision theory should be treated as foundational disciplines, not peripheral application areas. They supply mathematical concepts for connecting problem structure, achievable behavior and comparative suitability.

## 8. How do computational capabilities change under composition?

This is where the research moves from understanding individual physical systems to understanding complete computational architectures.

The distinction is fundamental. A collection of individually efficient components does not necessarily constitute an efficient system.

Their interactions may introduce signal conversion costs, communication delays, synchronization requirements, information loss, correlated noise, thermal interactions or additional control requirements.

Conversely, interactions may enable computational behaviors that the individual components cannot provide independently.

### 8.1. Heterotic computing

**[Heterotic computing: past, present and future](https://doi.org/10.1098/rsta.2014.0225)**

Kendon, Sebald &amp; Stepney · Philosophical Transactions of the Royal Society A · 2015

Introduces a research paradigm in which computational systems based on different physical substrates are combined to obtain advantages unavailable through their separate use.

The authors explicitly investigate the need for a theory of combined physical computational systems and build upon Abstraction/Representation Theory.  [pure.york.ac.uk](https://pure.york.ac.uk/portal/en/publications/heterotic-computing-past-present-and-future/?utm_source=chatgpt.com)

This is the historical research program closest to the heterogeneous part of your proposal.

Nevertheless, I would treat heterogeneity as a possibility rather than a requirement. A general theory should determine when heterogeneity is advantageous, unnecessary or detrimental.

### 8.2. Mathematical theories of compositionality

There is a rich body of mathematical literature that could provide the necessary tools.

| Work | Relevant contribution |
|--------|--------|
| Lee &amp; Sangiovanni-Vincentelli (1998), [A Framework for Comparing Models of Computation](https://ptolemy.berkeley.edu/publications/papers/98/framework/) | A behavioral metamodel for comparing and composing computational processes with different execution semantics. |
| Girard &amp; Pappas (2007), [Approximation Metrics for Discrete and Continuous Systems](https://georgejpappas.org/papers/J29.pdf) | Approximate simulation, bisimulation and compositional relationships between discrete and continuous systems. |
| Coecke, Fritz &amp; Spekkens (2016), [A Mathematical Theory of Resources](https://arxiv.org/abs/1409.5531) | General mathematical treatment of resource conversion and compositional resource ordering. |
| Baez &amp; Pollard (2017), [A Compositional Framework for Reaction Networks](https://arxiv.org/abs/1704.02051) | Formal composition and abstraction of open chemical reaction networks. |
| Benveniste et al. (2018), [Contracts for System Design](https://vbn.aau.dk/en/publications/contracts-for-system-design/) | Formal component assumptions, guarantees, refinement and substitution. |
| Gavranović et al. (2018), [Quantitative Foundations for Resource Theories](https://doi.org/10.4230/LIPIcs.CSL.2018.32) | Compositional resource theories accounting for quantitative costs, rates and probabilities. |
| Dehghani &amp; Caterina (2024), [Physical computing: a category theoretic perspective](https://doi.org/10.1088/2632-072X/ad6051) | Category-theoretic formalization of physical computation and interactions between computational systems. |

 [ptolemy.berkeley.edu](https://ptolemy.berkeley.edu/publications/papers/98/framework/?utm_source=chatgpt.com) [georgejpappas.org](https://georgejpappas.org/papers/J29.pdf?utm_source=chatgpt.com) [arxiv.org](https://arxiv.org/abs/1409.5531?utm_source=chatgpt.com) [arxiv.org](https://arxiv.org/abs/1704.02051?utm_source=chatgpt.com) [vbn.aau.dk](https://vbn.aau.dk/en/publications/contracts-for-system-design/?utm_source=chatgpt.com) [drops.dagstuhl.de](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2018.32?utm_source=chatgpt.com) [doi.org](https://doi.org/10.1088/2632-072X/ad6051?utm_source=chatgpt.com)

These frameworks are important because they address a fundamental difficulty: how to reason about an entire system without having to model every microscopic interaction.

### 8.3. Mathematical resource theories

I would pay particular attention to *A Mathematical Theory of Resources* by Coecke, Fritz and Spekkens.

The theory provides a general language for determining whether a resource can be transformed into another resource using specified admissible operations.

This is applicable to information, chemistry, thermodynamics and quantum systems.  [arxiv.org](https://arxiv.org/abs/1409.5531?utm_source=chatgpt.com)

From our perspective, the relevant question is whether a physical computational system, together with available resources and admissible transformations, can realize a desired computational behavior.

For example\:

$$
(\text{Physical system},\text{Resources})
\longrightarrow
\text{Computational behavior}.
$$

One benefit of resource-theoretic reasoning is that it forces us to specify which transformations are assumed to be freely available and which require resources.

A mathematical decoder might be free in one theoretical model. A physical implementation of that decoder could require more energy than the computation it is intended to support.

Such assumptions are central to whether comparative conclusions remain meaningful.

### 8.4. Why standalone capability profiles can be insufficient

Consider two binary computational components that receive the same input bit $X$\.

Each produces an output\:

$$
Y_i=X\oplus N_i,
$$

where $N_i$ represents a random error and $\oplus$ denotes XOR.

Suppose each component has exactly the same marginal error probability $p$\.

We can construct two physically different architectures\:

**Independent errors**

**Shared errors**

---

Individual component error probability %

*（可调节滑块：范围 0 – 50，步长 1）*

Independent errors: XOR output is 1

# %

Shared errors: XOR output is 1

# 0%

Both architectures have identical marginal component error rates, yet their combined behavior differs.

If the errors are independent\:

$$
\Pr(Y_1\oplus Y_2=1)=2p(1-p).
$$

If the errors are identical\:

$$
\Pr(Y_1\oplus Y_2=1)=0.
$$

The individual systems have the same input-output accuracy profiles, but their composition exhibits different computational behavior.

This is a deliberately elementary mathematical counterexample. It illustrates why even relatively detailed component descriptions may be insufficient unless they preserve relevant information about interactions and dependencies.

**Implication for our research\:** investigate what information about a physical computational system must survive abstraction in order to predict the behavior and resource requirements of larger architectures.

---

## 9. Can we already derive Pareto-optimal computational architectures?

To a substantial extent, the abstract mathematics needed to do this already exists.

### 9.1. Mathematical co-design

**[A Mathematical Theory of Co-Design](https://arxiv.org/abs/1512.08055)**

Andrea Censi · 2015–2016

A formal theory connecting functionalities, resources, feasible implementations, system composition and Pareto-optimal design.

The basic mathematical objects are\:

$$
\mathcal F:\text{ functionality space}
$$

$$
\mathcal R:\text{ resource space}
$$

$$
\mathcal I:\text{ implementation space}.
$$

A feasibility relation determines which implementations provide particular functionalities using particular resources.

For a given functionality, the theory aims to identify minimal resource requirements.

Under appropriate monotonicity and continuity assumptions, multiple design problems can be interconnected and solved compositionally, including systems containing feedback dependencies.  [arxiv.org](https://arxiv.org/abs/1512.08055?utm_source=chatgpt.com)

This is almost exactly the optimization architecture you have been envisioning.

Consequently, I would not develop another general Pareto optimization theory unless existing co-design mathematics proves insufficient.

I would instead investigate how to instantiate and extend it for fundamentally different physical computational mechanisms.

### 9.2. Existing architecture-design frameworks

Several established engineering frameworks already relate workload properties to architectural characteristics.

| Framework | Contribution |
|--------|--------|
| [Roofline model (2009)](https://zenodo.org/records/1236156) | Relates workload arithmetic intensity, processor capability and memory bandwidth. |
| [Timeloop (2019)](https://ieeexplore.ieee.org/document/8695666) | Systematic architecture evaluation and mapping for neural-network accelerators. |
| [Legno (2020)](https://doi.org/10.1145/3373376.3378449) | Compiles dynamical systems onto programmable analog hardware while considering physical imperfections. |
| [NeuroBench (2025)](https://doi.org/10.1038/s41467-025-56739-4) | Common task-based benchmarking for neuromorphic algorithms and hardware. |
| [Embedded AI through algorithm–architecture co-design (2026)](https://www.sciencedirect.com/science/article/pii/S2542660526002659) | Structured survey connecting algorithm, hardware, compiler and runtime design decisions. |

 [zenodo.org](https://zenodo.org/records/1236156?utm_source=chatgpt.com) [IEEE Xplore](https://ieeexplore.ieee.org/document/8695666?utm_source=chatgpt.com) [people.csail.mit.edu](https://people.csail.mit.edu/sachour/docs/asplos20-legno.pdf?utm_source=chatgpt.com) [nature.com](https://www.nature.com/articles/s41467-025-56739-4?utm_source=chatgpt.com) [sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S2542660526002659?utm_source=chatgpt.com)

The Roofline model deserves particular attention because it provides a simple example of how a theory can explain why an architecture is suitable for one workload and unsuitable for another.

Its basic performance bound is\:

$$
P\leq\min(P_{\mathrm{peak}},BI),
$$

where $B$ is memory bandwidth and $I$ is operational intensity.

## Roofline model: matching workload to architecture

Workload operational intensity  FLOP/byte

*（可调节滑块：范围 0.5 – 25，步长 0.5）*

Performance upper bound

# GFLOP/s

Dominant constraint

Illustrative hardware parameters: 120 GFLOP/s peak performance and 10 GB/s bandwidth. The underlying Roofline model is established; these parameters are hypothetical.

The intellectual value of this model is that it does not merely compare processors. It explains performance through an interaction between properties of the problem and properties of the architecture.

Our research could investigate analogous models across a much wider class of physical computational systems.

### 9.3. The closest recent co-design research

**[Uncertainty-Aware End-to-End Co-Design of Neural Network Processors: From Training and Mapping to Fabrication](https://arxiv.org/abs/2606.04850)**

Du, Huang &amp; Zardini · June 2026 · Preprint

This work uses monotone co-design theory to integrate neural network training, hardware mapping, semiconductor fabrication, computational resources and uncertainty.

The authors report case studies recovering Pareto-optimal designs and demonstrate how improvements to individual design components propagate to the global solution.  [arXiv](https://arxiv.org/abs/2606.04850?utm_source=chatgpt.com)

The work substantially overlaps with the optimization portion of our proposed research.

The potential distinction would be to extend the domain of design beyond a relatively specified neural computational and semiconductor manufacturing setting, allowing different physical processes, representations, computational paradigms and adaptation mechanisms to become design variables.

**Implication for our research\:** the major missing challenge may be the derivation of accurate, composable functionality–resource models from physical systems, rather than the optimization machinery itself.

---

# Part III — Extending the theory beyond conventional computing

## 10. Learning and adaptation as physical processes

A unified theory should not assume that the computational system is static.

There is a difference between the ability to perform a computation and the ability to acquire that computational capability through experience.

A physical system could be exceptionally efficient at inference but exceptionally expensive to train, configure or maintain.

### 10.1. Essential physical-learning literature

| Work | Contribution |
|--------|--------|
| Goldt &amp; Seifert (2017), [Stochastic Thermodynamics of Learning](https://doi.org/10.1103/PhysRevLett.118.010601) | Relates information acquired during learning to thermodynamic costs in a neural learning model. |
| Wright et al. (2022), [Deep physical neural networks trained with backpropagation](https://doi.org/10.1038/s41586-021-04223-6) | Demonstrates learning using heterogeneous physical systems and digital gradient estimation. |
| Stern &amp; Murugan (2023), [Learning Without Neurons in Physical Systems](https://doi.org/10.1146/annurev-conmatphys-040821-113439) | Reviews autonomous physical learning through local adaptation rules. |
| [Training an Ising machine with equilibrium propagation (2024)](https://doi.org/10.1038/s41467-024-46879-4) | Investigates physically compatible gradient-based learning using equilibrium dynamics. |
| [Training of physical neural networks (2025)](https://doi.org/10.1038/s41586-025-09384-2) | Reviews backpropagation-based and backpropagation-free approaches to training physical neural networks. |
| Chandrasekaran &amp; Jordan (2013), [Computational and statistical tradeoffs via convex relaxation](https://authors.library.caltech.edu/records/q9azt-at733) | Formalizes trade-offs between computational resources and statistical learning performance. |

 [APS Journals](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.118.010601?utm_source=chatgpt.com) [DOI](https://doi.org/10.1038/s41586-021-04223-6?utm_source=chatgpt.com) [Annual Reviews](https://www.annualreviews.org/content/journals/10.1146/annurev-conmatphys-040821-113439?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41467-024-46879-4?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41586-025-09384-2?utm_source=chatgpt.com) [CaltechAUTHORS](https://authors.library.caltech.edu/records/q9azt-at733?utm_source=chatgpt.com)

The fundamental extension is to account for both the cost of possessing a computational capability and the cost of acquiring it.

A simplified lifetime energy model could be written as\:

$$
E_{\mathrm{life}}=
E_{\mathrm{fabrication}}
+E_{\mathrm{training}}
+E_{\mathrm{operation}}
+E_{\mathrm{maintenance}}.
$$

These categories must use consistent system boundaries and avoid double counting. Similar accounting could be developed for time, material resources and economic costs.

A system that is optimal for a single inference may be inferior over its entire lifecycle.

### 10.2. The importance of learning-task characteristics

A learning task introduces resource dimensions that do not appear explicitly in ordinary function evaluation\:

| Property | Why it matters |
|--------|--------|
| Sample complexity | How much experience is required to acquire a capability? |
| Training complexity | How much computational work is required? |
| Adaptation latency | How quickly can the system respond to changes? |
| Retention | How long do learned capabilities persist? |
| Generalization | How does performance transfer to unseen conditions? |
| Plasticity | Which physical properties can be modified? |
| Stability | Does adaptation interfere with existing capabilities? |

A comprehensive theory should permit learning to occur externally, internally or through interactions between physical components.

It should also permit computational systems that do not learn at all.

---

## 11. Biological computation

Biology may provide some of the most important theoretical precedents for the research, because living systems naturally combine computation, resource allocation, learning, adaptation and physical organization.

### 11.1. Optimal resource allocation in cellular sensing

**[Optimal resource allocation in cellular sensing systems](https://pubmed.ncbi.nlm.nih.gov/25422473/)**

Govern &amp; ten Wolde · PNAS · 2014

Develops a theory linking sensing accuracy to the available molecular, temporal and energetic resources of cellular signaling systems.

This is another paper I would classify as exceptionally relevant.

The authors identify three resource classes limiting the precision of a particular family of cellular sensing architectures: receptor availability and integration time, downstream readout molecules, and energy consumption.

Within their model, increasing one resource class cannot necessarily compensate for a shortage of another. They derive a principle for optimal resource allocation and apply it to bacterial chemotaxis.  [PubMed](https://pubmed.ncbi.nlm.nih.gov/25422473/?utm_source=chatgpt.com)

This is an existing example of essentially the type of theory we want\:

$$
\text{Biophysical mechanisms}
+
\text{Task requirements}
+
\text{Resources}
\longrightarrow
\text{Optimal system design}.
$$

It is restricted to a particular class of biological sensing systems, but that restriction enables rigorous and explanatory results.

The broader research question is whether similar principles can be generalized or connected to other computational paradigms.

### 11.2. Thermodynamics of prediction

**[Thermodynamics of prediction](https://pubmed.ncbi.nlm.nih.gov/23005932/)**

Still, Sivak, Bell &amp; Crooks · Physical Review Letters · 2012

The authors establish a relationship between predictive information, nonpredictive memory and thermodynamic dissipation for a class of systems driven by stochastic environments.  [PubMed](https://pubmed.ncbi.nlm.nih.gov/23005932/?utm_source=chatgpt.com)

The relevance is profound: maintaining information is not necessarily useful simply because the information exists.

Its value depends on whether that information helps the system respond to its environment, and its retention may impose physical costs.

Additional relevant sources include\:

| Source | Contribution |
|--------|--------|
| Sterling &amp; Laughlin (2015), *Principles of Neural Design* | Physical, informational and energetic principles underlying neural organization. |
| National Academies (2022), [How Do Living Systems Represent and Process Information?](https://www.ncbi.nlm.nih.gov/books/NBK588356/) | Reviews information-processing problems across biological physics. |
| Zahedi &amp; Ay (2013), [Quantifying Morphological Computation](https://doi.org/10.3390/e15051887) | Formalizes contributions of bodily morphology and environmental interactions to computational behavior. |

 [DOI](https://doi.org/10.7551/mitpress/9780262028707.003.0003?utm_source=chatgpt.com) [NCBI](https://www.ncbi.nlm.nih.gov/books/NBK588356/?utm_source=chatgpt.com) [MDPI](https://www.mdpi.com/1099-4300/15/5/1887s1?utm_source=chatgpt.com)

Biological computing therefore should not simply appear as another hardware technology in our framework.

It challenges assumptions concerning system boundaries, maintenance, learning, physical representation and environmental interaction.

---

## 12. Chemical and molecular computation

Chemical computation provides a mathematically tractable bridge between engineered computing and biological computation.

Its behavior can often be described through reaction networks, deterministic differential equations or stochastic molecular transition processes.

### Essential sources

| Work | Contribution |
|--------|--------|
| Soloveichik, Seelig &amp; Winfree (2010), [DNA as a universal substrate for chemical kinetics](https://doi.org/10.1073/pnas.0909380107) | Programmable realization of chemical reaction networks using molecular mechanisms. |
| Baez &amp; Pollard (2017), [A Compositional Framework for Reaction Networks](https://arxiv.org/abs/1704.02051) | Formal interconnection and abstraction of open reaction networks. |
| [Programming and training rate-independent chemical reaction networks (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9214506/) | Systematic construction of chemical computations, including implementations of feedforward ReLU networks. |
| Chen et al., [Rate-Independent Computation in Continuous Chemical Reaction Networks](https://arxiv.org/abs/2107.13681) | Characterizes classes of functions computable robustly under specified assumptions on chemical reaction dynamics. |

 [arxiv.org](https://arxiv.org/abs/1704.02051?utm_source=chatgpt.com) [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9214506/?utm_source=chatgpt.com) [arXiv](https://arxiv.org/abs/2107.13681?utm_source=chatgpt.com)

A particularly useful result is that suitable chemical systems can realize continuous piecewise-linear computations with rational coefficients through stoichiometric mechanisms, independently of specific reaction rates under the stated dynamical assumptions.

Such results provide a rigorous connection between a physical mechanism and an abstract computational function class.

However, rate-independent correctness does not imply rate-independent execution time or energy consumption.

Our unified framework must distinguish these.

---

## 13. Quantum computation and other fundamentally different paradigms

If the long-term goal is genuinely substrate-independent computation, quantum computing cannot be excluded indefinitely.

Quantum computation introduces important distinctions involving\:

- Quantum states and measurements.
- Quantum channels and entanglement.
- Restrictions on copying unknown quantum states.
- Physical versus logical information carriers.
- Error correction and fault-tolerant resource overhead.

The relevance is not that quantum computation is universally superior. Rather, it offers another research domain in which computability, complexity, physical realization and resource estimation must be distinguished.

Research such as [Early Fault-Tolerant Quantum Computing (2024)](https://doi.org/10.1103/prxquantum.5.020101) illustrates how abstract algorithmic requirements are translated into physical-resource estimates under specific architectural and error assumptions.  [DOI](https://doi.org/10.1103/prxquantum.5.020101?utm_source=chatgpt.com)

I would initially restrict the mathematical framework to classical physical systems and subsequently investigate its quantum generalization.

Otherwise, the attempt to accommodate quantum channels, classical stochastic processes, biological adaptation and changing physical architectures simultaneously could prevent meaningful progress on the foundational problem.

---

# Part IV — Comparative computational technologies

## 14. What are the most comprehensive existing reviews?

The following works should form the technological component of the literature review.

| Review or framework | Coverage |
|--------|--------|
| Rozenberg, Bäck &amp; Kok (2012), [Handbook of Natural Computing](https://doi.org/10.1007/978-3-540-92910-9) | Natural, evolutionary, biological, molecular and unconventional computation. |
| Nikonov &amp; Young (2013), [Overview of Beyond-CMOS Devices and a Uniform Methodology for Their Benchmarking](https://ieeexplore.ieee.org/abstract/document/6527325/) | Comparative physical device and circuit performance modeling. |
| Nikonov &amp; Young (2019), [Benchmarking Delay and Energy of Neural Inference Circuits](https://ieeexplore.ieee.org/abstract/document/8915808) | Comparison across neural architectures and emerging device technologies. |
| Marković et al. (2020), [Physics for neuromorphic computing](https://doi.org/10.1038/s42254-020-0208-2) | Resistive, photonic, spintronic and other physical mechanisms for neural computation. |
| Sebastian et al. (2020), [Memory devices and applications for in-memory computing](https://doi.org/10.1038/s41565-020-0655-z) | Physical computational primitives and memory-centric architectures. |
| [Neuro-inspired computing chips (2020)](https://doi.org/10.1038/s41928-020-0435-7) | Computing density, energy, accuracy, learning and device-to-algorithm co-design. |
| [The physics of optical computing (2023)](https://doi.org/10.1038/s42254-023-00645-5) | Physical origins of optical computational advantages and limitations. |
| [Brain-inspired computing systems: a systematic literature review (2024)](https://doi.org/10.1140/epjb/s10051-024-00703-6) | Neuromorphic, reservoir, in-memory and hyperdimensional computing. |
| Mehonic et al. (2024 preprint), [Roadmap to Neuromorphic Computing with Emerging Technologies](https://arxiv.org/abs/2407.02353) | Broad roadmap spanning architectures, materials, devices and emerging computational concepts. |
| [Physical reservoir computing with emerging electronics (2024)](https://doi.org/10.1038/s41928-024-01133-z) | Material dynamics, architectures, benchmarking and practical limitations. |
| [Neuromorphic computing at scale (2025)](https://doi.org/10.1038/s41586-024-08253-8) | System-level scalability and neuromorphic architectural requirements. |
| Fischer et al. (2026), [Beyond Silicon: Materials, Mechanisms, and Methods for Physical Neural Computing](https://doi.org/10.1109/ACCESS.2026.3691683) | Comparative treatment of electronic, photonic, mechanical, microfluidic, chemical and biological neural computation. |

 [Springer](https://link.springer.com/referencework/10.1007/978-3-540-92910-9?utm_source=chatgpt.com) [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/6527325/?utm_source=chatgpt.com) [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/8915808?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s42254-020-0208-2?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41565-020-0655-z?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41928-020-0435-7?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s42254-023-00645-5?utm_source=chatgpt.com) [Springer](https://link.springer.com/article/10.1140/epjb/s10051-024-00703-6?utm_source=chatgpt.com) [arXiv](https://arxiv.org/abs/2407.02353?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41928-024-01133-z?utm_source=chatgpt.com) [Nature](https://www.nature.com/articles/s41586-024-08253-8?utm_source=chatgpt.com) [University of Luebeck](https://research.uni-luebeck.de/en/publications/beyond-silicon-materials-mechanisms-and-methods-for-physical-neur/?utm_source=chatgpt.com)

### The closest comprehensive technological review

Of these, Fischer et al.'s 2026 *Beyond Silicon* paper is particularly important.

It explicitly maps neural computational primitives to physical mechanisms, examines different architectures and training strategies, and proposes cross-domain benchmarking.

Its comparative analysis emphasizes that different substrates exhibit complementary strengths across the dimensions considered.  [University of Luebeck](https://research.uni-luebeck.de/en/publications/beyond-silicon-materials-mechanisms-and-methods-for-physical-neur/?utm_source=chatgpt.com)

The authors subsequently proposed [phys-MCP: A Control Plane for Heterogeneous Physical Neural Networks](https://arxiv.org/abs/2605.04256), a 2026 preprint developing an orchestration framework with substrate-aware capabilities, physical interfaces and lifecycle properties.  [arXiv](https://arxiv.org/abs/2605.04256?utm_source=chatgpt.com)

Together, these works provide a comparative taxonomy and a practical approach to heterogeneous integration.

Their existence strengthens the motivation for a unified mathematical design theory, but also means that merely proposing a broader taxonomy or shared physical-computing interface would face substantial prior-art overlap.

---

## 15. What makes different physical mechanisms computationally useful?

The most useful way of organizing the literature is by identifying the physical origin of a computational capability.

The following table is a qualitative synthesis, not a universal ranking or measured performance benchmark.

| Physical mechanism | Potential computational capability | Important limiting factors |
|--------|--------|--------|
| Transistor switching | Reliable discrete logic and programmable control | Switching, interconnect and memory access |
| Electrical conductance | Weighted transformations and local memory | Noise, precision, variability and endurance |
| Electromagnetic interference | Parallel linear transformations and signal processing | Optical loss, readout, conversion and control |
| Magnetization dynamics | Persistent states, stochasticity and nonlinear dynamics | Device variability and integration |
| Coupled oscillations | Synchronization, temporal processing and optimization | Stability, coupling and readout |
| Mechanical deformation | Spatial processing, control and embodied computation | Bandwidth, mechanical response and scaling |
| Chemical reactions | Molecular information processing and distributed transformation | Reaction kinetics, concentration noise and replenishment |
| Biological plasticity | Adaptive information processing and learning | Variability, maintenance, controllability and observability |
| Quantum evolution | Quantum transformations and specialized algorithmic advantages | Decoherence, measurement and error correction |

The explanatory direction is more important than the specific technology labels\:

$$
\boxed{
\text{Physical law}
\rightarrow
\text{Dynamical behavior}
\rightarrow
\text{Computational capability}
}
$$

followed by\:

$$
\boxed{
\text{Computational capability}
+
\text{Task structure}
+
\text{Resource model}
\rightarrow
\text{Computational suitability}
}
$$

I believe these two relationships should become the conceptual center of the research.

---

# Part V — What is already unified, and what is missing?

## 16. Comparative assessment of existing theories

After reviewing these research traditions, I would organize the theoretical landscape as follows.

In this table, "central" means that the framework explicitly addresses the corresponding subject. "Partial" means that it addresses a restricted form of the subject or can incorporate it through additional modeling.

| Existing framework | Physical realization | Computational capabilities | Resource costs | Composition | Optimal design |
|--------|--------|--------|--------|--------|--------|
| Classical computability theory | — | Central | Partial | Partial | — |
| Computational complexity theory | Partial | Central | Central | Partial | Partial |
| Abstraction/Representation Theory | Central | Central | Partial | Central | Partial |
| Fluent Computing | Central | Central | Partial | Central | Proposed |
| Analog computational complexity | Partial | Central | Central | Partial | Partial |
| Dynamical capacity theory | Central | Central | Partial | Partial | Partial |
| Algorithm selection theory | — | Central | Central | Partial | Central |
| Statistical decision theory | — | Central | Partial | Partial | Central |
| Mathematical resource theories | Partial | Partial | Central | Central | Partial |
| Stochastic thermodynamics | Central | Partial | Central | Central | Partial |
| Contract-based design | Partial | Central | Partial | Central | Partial |
| Mathematical co-design | Partial | Partial | Central | Central | Central |
| Physical learning theory | Central | Central | Partial | Partial | Partial |
| Physical computing benchmarks | Central | Central | Central | Partial | Partial |
| **Proposed unified framework** | Central | Central | Central | Central | Central |

This is my qualitative synthesis of the literature, not a rigorous classification of every extension of these theories. In particular, a framework marked as partial may be sufficiently general to incorporate the missing property when appropriately instantiated.

The important finding is that **almost every constituent element of our proposed framework has already been investigated extensively.**

The question is whether these elements can be integrated without losing the mathematical guarantees that make each theory useful.

---

## 17. The deepest research gaps

I identify six particularly important connections worth investigating.

### Gap 1 — From physical properties to computational capabilities

We know many examples of physical mechanisms implementing useful computations.

What is less developed is a general predictive relationship of the form\:

$$
\text{Physical properties}
\longrightarrow
\text{Computational capabilities}.
$$

Can we determine which computations a system is naturally suited to before constructing and benchmarking a complete computing device?

The closest foundations are Fluent Computing, dynamical information-processing capacity, analog complexity and chemical computation.

The 2023 Fluent Computing paper explicitly identifies the absence of a general theoretical framework for associating different physical phenomena with suitable computations.  [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10432384/?utm_source=chatgpt.com)

### Gap 2 — From computational capabilities to task suitability

The existence of a computational capability does not imply that it is useful for a particular problem.

We need mathematical descriptions of both the structure of a problem and the capabilities of candidate systems.

$$
\text{Capabilities}
+
\text{Problem structure}
\longrightarrow
\text{Task performance}.
$$

The work by Hülser et al. on reservoir computing provides an excellent restricted example of such a relationship.

Algorithm selection theory and statistical decision theory provide additional mathematical foundations.

### Gap 3 — From physical resource models to comparative optimality

Existing computational complexity measures are often specific to particular computational models.

Counting floating-point operations, spikes, photons, molecular reactions or transistor switches does not establish a meaningful universal comparison.

A unified framework must connect these substrate-specific measures to comparable physical and functional consequences.

$$
\text{Substrate-specific resources}
\longrightarrow
\text{Comparable resource requirements}.
$$

This does not mean that every resource must be converted into joules or money. Different resources can remain separate dimensions in a partially ordered resource space.

### Gap 4 — From component properties to system properties

A component may be efficient in isolation but inefficient in a larger system.

Understanding the consequences of composition requires accounting for interfaces, compatibility, coupling, shared resources, feedback and correlated disturbances.

$$
\text{Component capabilities}
+
\text{Interactions}
\longrightarrow
\text{System capabilities}.
$$

This is where compositional systems theory, contract-based design and mathematical resource theories become particularly relevant.

### Gap 5 — From computation to learning and structural adaptation

Conventional computing abstractions often distinguish the architecture, parameters, execution and learning processes.

For biological and adaptive physical systems, these distinctions may be incomplete or artificial.

A broader theory should characterize the resources required to acquire, preserve and modify computational capabilities, not merely the cost of exercising them.

### Gap 6 — From characterization to constructive design

Ultimately, a unified theory must do more than explain known computational systems.

It should help identify physically realizable designs that have not yet been constructed.

$$
\text{Task}+\text{Constraints}
\longrightarrow
\text{Candidate optimal systems}.
$$

Mathematical co-design provides much of the abstract optimization machinery. The potential opportunity lies in deriving the necessary functionality–resource relations from physical computation theory.

---

# Part VI — Proposed theoretical synthesis

The following is my proposed synthesis of the literature. It is not an established published theory, and the novelty of its mathematical components remains to be determined.

## 18. The fundamental objects of a unified theory

I would begin with only four objects.

**Physical system**

What physical processes are available?

**Computational behavior**

What can those processes realize?

**Task**

What behavior is required?

**Resources**

What is required to realize that behavior?

Architecture determines how physical systems are composed. Learning determines how their achievable behaviors can change. Decision-making determines which feasible trade-offs are preferred.

These can be introduced as relationships and operations involving the four fundamental objects, rather than treating them as independent foundations.

This makes the theory conceptually simpler.

## 19. The central mathematical object

Instead of beginning with a universal definition of a computer, I would begin with a **computational realizability relation**\:

$$
\boxed{
\mathcal R(S,\tau,\mathbf b,\epsilon)
}
$$

where\:

- $S$ is a physical computational system.
- $\tau$ is a computational task.
- $\mathbf b$ is an available resource budget.
- $\epsilon$ is an acceptable level of task error.

The relation holds if and only if there exists an admissible physical implementation protocol through which $S$ realizes task $\tau$ within budget $\mathbf b$ and error tolerance $\epsilon$\.

Formally\:

$$
\mathcal R(S,\tau,\mathbf b,\epsilon)
\iff
\exists\pi\in\Pi(S,\tau):
$$

$$
L_\tau(S,\pi)\leq\epsilon
\quad\land\quad
\mathbf C(S,\pi,\tau)\preceq\mathbf b.
$$

Here $\pi$ includes the necessary encoding, configuration, execution, adaptation and decoding procedures.

The environment and operating conditions are assumed to be specified within the system, task or protocol definitions.

The importance of this formulation is not its mathematical complexity. It is that the same relation can be investigated from several perspectives.

| Given | Determine |
|--------|--------|
| System and resource budget | What computations are achievable? |
| System and computational task | What resources are required? |
| Computational task and resources | Which systems are feasible? |
| Physical mechanisms and interfaces | Which architectures can be constructed? |
| All feasible architectures | Which are Pareto-optimal? |
| Pareto-optimal alternatives and preferences | Which architecture should be selected? |

The theory becomes a general study of this relationship rather than a collection of unrelated hardware comparisons.

## 20. A conceptual precedent: Shannon's rate–distortion theory

There is an analogy that may be particularly useful.

In rate–distortion theory, Shannon investigates the minimum information rate required to represent a source at an acceptable distortion level.

$$
R(D)=
\inf_{p(\hat x\mid x):\,\mathbb E[d(X,\hat X)]\leq D}
I(X;\hat X).
$$

This establishes a fundamental relationship between information resources and acceptable reconstruction quality.  [Gwern](https://gwern.net/doc/cs/algorithm/information/1959-shannon.pdf?utm_source=chatgpt.com) [Springer](https://link.springer.com/book/10.1007/978-1-4613-1643-5?utm_source=chatgpt.com)

Our proposed framework could be viewed as pursuing a considerably broader type of characterization\:

$$
\text{Computational task}
\leftrightarrow
\text{Physical realization}
\leftrightarrow
\text{Resources}
\leftrightarrow
\text{Performance}.
$$

I would not claim that Shannon's theory directly generalizes to arbitrary physical computation. Rather, it provides an excellent example of the kind of theoretical structure we should aim for: one that characterizes the limits of achievable performance without depending entirely on individual implementations.

---

## 21. Three fundamental outputs of the theory

### 21.1. Computational capability regions

For a physical system $S$, define\:

$$
\mathcal C_S(\mathbf b,\epsilon)=
\{\tau:\mathcal R(S,\tau,\mathbf b,\epsilon)\}.
$$

This describes the tasks that a system can realize within specified resource and performance constraints.

It offers a way of comparing computational systems that is more informative than universal computability alone.

### 21.2. Resource requirement regions

For a system and task, define\:

$$
\mathcal B_S(\tau,\epsilon)=
\{\mathbf b:\mathcal R(S,\tau,\mathbf b,\epsilon)\}.
$$

This describes the feasible resource budgets for achieving a given task at a specified performance level.

Different physical systems may generate substantially different feasible regions.

### 21.3. Task-dependent Pareto frontiers

Let $\mathcal S_{\mathrm{adm}}$ denote the admissible class of physical systems and architectures.

We can then define\:

$$
\boxed{
\mathcal P(\tau,\epsilon)=
\operatorname{Min}_{\preceq}
\bigcup_{S\in\mathcal S_{\mathrm{adm}}}
\mathcal B_S(\tau,\epsilon)
}
$$

where $\operatorname{Min}_{\preceq}$ denotes the set of nondominated elements.

Existence and attainability of minimal elements would require appropriate mathematical assumptions; they are not guaranteed for arbitrary design spaces.

## Physical computational feasibility and optimality

Illustrative achievable Pareto frontier

```svg
<svg viewBox="0 0 24 6" width="24px" height="6px" xmlns="http://www.w3.org/2000/svg"><path d="M0 3 H24" stroke="#64748b" stroke-dasharray="4 3" stroke-width="1.6" /></svg>
```

Illustrative theoretical lower bound

Dominated achievable designs

Conceptual illustration for a fixed task and accuracy requirement. No experimental data are represented.

The distinction between the theoretical lower bound and the achievable frontier is especially important.

A mature theory should investigate both\:

- Fundamental limits imposed by physics and information processing.
- Achievable performance using particular systems and design strategies.

The gap between them describes the potential for further computational innovation.

---

## 22. What would make the proposed theory genuinely valuable?

Simply defining a general feasibility relation would not be enough. It would largely reproduce an abstraction already present in mathematical co-design and resource theories.

The contribution must come from the results we can derive.

I would prioritize the following theoretical objectives.

| Objective | Desired theoretical result |
|--------|--------|
| **Realizability** | Conditions under which a physical system can realize a specified computational behavior. |
| **Capability characterization** | Bounds connecting physical and dynamical properties to computational capabilities. |
| **Comparative dominance** | Conditions under which one physical system can substitute for another without worsening specified objectives. |
| **Compositionality** | Rules for determining the capability and resource requirements of connected systems. |
| **Complementarity** | Conditions under which heterogeneous architectures outperform homogeneous alternatives. |
| **Optimality** | Methods for deriving feasible frontiers and selecting designs. |
| **Adaptation** | Bounds connecting the acquisition and modification of capabilities to learning resources. |
| **Limits of abstraction** | Counterexamples identifying when simplified system descriptions cannot preserve computational properties. |

The particularly challenging question is whether a sufficiently general characterization can also be computationally tractable.

An abstraction that retains every microscopic physical detail may be accurate but useless for architecture design.

An abstraction that retains too little detail may yield incorrect comparisons.

**The quality of the abstraction is therefore itself a fundamental research problem.**

---

# Part VII — How I would pursue the research

## 23. The strongest theoretical starting point

Considering the literature and your limited experimental resources, I would begin with a restricted but meaningful mathematical problem\:

**Resource-constrained, task-dependent comparison and composition of open physical computational systems.**

Initially, the systems could be modeled as finite-state stochastic processes with physical inputs, outputs, admissible control protocols and resource costs.

This would permit rigorous treatment of noise, uncertainty, state-dependent computation and physical interactions without requiring full microscopic simulations.

A subsequent extension could accommodate continuous-time and spatially distributed dynamics.

### A concrete theorem to investigate

Suppose $S_A$ and $S_B$ are two physical computational systems.

For a class of admissible architectural contexts $\mathcal K$, we might define contextual dominance by\:

$$
S_A\succeq_{\mathcal K}S_B
$$

if, for every permitted context, task, resource budget and error tolerance,

$$
\mathcal R(K[S_B],\tau,\mathbf b,\epsilon)
$$

$$
\implies
\mathcal R(K[S_A],\tau,\mathbf b,\epsilon).
$$

The research objective would be to determine what local properties of $S_A$ and $S_B$ are sufficient to guarantee this global relationship.

Possible mathematical foundations include Blackwell comparisons, approximate simulation relations, contract refinement, resource conversion and monotone co-design.

The result could establish when physical components may safely be eliminated from an architecture search and when doing so would incorrectly discard optimal systems.

This is sufficiently precise to support mathematical theorems and counterexamples.

It is also sufficiently general to contribute to the broader research program.

## 24. An initial worked example: physical specialization and lifecycle costs

Consider two systems capable of performing an equivalent task at the required accuracy.

One is programmable. The other is physically specialized for that task.

Let $F_A,F_B$ represent their initial preparation costs, and $e_A,e_B$ their per-execution energy costs.

For $N$ executions\:

$$
E_A(N)=F_A+Ne_A,
$$

$$
E_B(N)=F_B+Ne_B.
$$

If specialization requires more initial energy but less energy per execution, then the specialized system becomes preferable when\:

$$
N>
\frac{F_B-F_A}{e_A-e_B}.
$$

## When does physical specialization become worthwhile?

Illustrative model with hypothetical energy values. Both systems are assumed to achieve equivalent task performance.

Programmable system

Specialized system

---

Programmable system

# J

Specialized system

# J

Specialization provides a strict advantage after  executions under these assumptions.

This is elementary, but it demonstrates the explanatory structure we want.

The optimal computing paradigm depends not only on the computation, but also on workload frequency, preparation costs, resource prices and operating conditions.

A more developed model could simultaneously incorporate physical precision, scaling, communication, learning, uncertainty and environmental variability.

## 25. A feasible theoretical research program

| Stage | Research objective | Deliverable |
|--------|--------|--------|
| I. Foundations | Reconcile existing definitions and frameworks | Critical integrative literature review |
| II. Representation | Define systems, tasks, realizability and resources | Minimal mathematical formalism |
| III. Comparison | Establish equivalence and dominance relations | Theorems and counterexamples |
| IV. Composition | Investigate interface effects and systemic capabilities | Compositional bounds and guarantees |
| V. Optimization | Integrate physical capability models with co-design | Pareto frontiers and design methods |
| VI. Generalization | Incorporate chemical, biological and adaptive systems | Extensions and generalization results |

The first three stages require primarily mathematical analysis and literature access.

The fourth and fifth can be investigated using simulations and published device models.

The sixth is a longer-term extension rather than a requirement for the first theoretical contribution.

---

# Part VIII — Prioritized reading program

## 26. The 20 most important works to study first

Although the literature above covers many dozens of relevant publications, these are the works I would prioritize for the particular research question we have formulated.

The ranking reflects my assessment of their relevance to this research program, not their general scientific importance.

| Priority | Publication | Why it matters |
|--------|--------|--------|
| 1 | [Jaeger et al. (2023) — Toward a formal theory for computing machines made out of whatever physics offers](https://doi.org/10.1038/s41467-023-40533-1) | Closest foundational motivation |
| 2 | [Horsman et al. (2014) — When does a physical system compute?](https://doi.org/10.1098/rspa.2014.0182) | Physical–abstract relationship |
| 3 | [Censi (2015–2016) — A Mathematical Theory of Co-Design](https://arxiv.org/abs/1512.08055) | Compositional Pareto optimization |
| 4 | [Dambre et al. (2012) — Information Processing Capacity of Dynamical Systems](https://doi.org/10.1038/srep00514) | Substrate-independent capability theory |
| 5 | [Wolpert et al. (2024) — Is stochastic thermodynamics the key to understanding the energy costs of computation?](https://doi.org/10.1073/pnas.2321112121) | Integration of physical and computational resources |
| 6 | [Hülser et al. (2023) — Deriving task specific performance from the information processing capacity of a reservoir computer](https://doi.org/10.1515/nanoph-2022-0415) | Connection between capability and task performance |
| 7 | [Kendon et al. (2015) — Heterotic computing](https://doi.org/10.1098/rsta.2014.0225) | Heterogeneous computational complementarity |
| 8 | [Fischer et al. (2026) — Beyond Silicon](https://doi.org/10.1109/ACCESS.2026.3691683) | Broad physical-computing comparison |
| 9 | [Coecke et al. (2016) — A Mathematical Theory of Resources](https://arxiv.org/abs/1409.5531) | General resource conversion and ordering |
| 10 | [Rice (1976) — The Algorithm Selection Problem](https://doi.org/10.1016/S0065-2458(08)60520-3) | Problem-dependent computational selection |
| 11 | [Dehghani &amp; Caterina (2024) — Physical computing: a category theoretic perspective](https://doi.org/10.1088/2632-072X/ad6051) | Physical compositionality |
| 12 | [Jaeger (2021) — Toward a generalized theory of computing](https://arxiv.org/abs/2011.12013) | Conceptual comparison of paradigms |
| 13 | [Bournez &amp; Pouly (2018) — A Survey on Analog Models of Computation](https://arxiv.org/abs/1805.05729) | Continuous computational foundations |
| 14 | [Blackwell (1953) — Equivalent Comparisons of Experiments](https://doi.org/10.1214/aoms/1177729032) | Task-independent dominance in decision problems |
| 15 | [Benveniste et al. (2018) — Contracts for System Design](https://vbn.aau.dk/en/publications/contracts-for-system-design/) | Component substitution and guarantees |
| 16 | [Boyd et al. (2018) — Thermodynamics of Modularity](https://doi.org/10.1103/PhysRevX.8.031036) | Physical costs of architecture |
| 17 | [Govern &amp; ten Wolde (2014) — Optimal resource allocation in cellular sensing systems](https://pubmed.ncbi.nlm.nih.gov/25422473/) | Rigorous biological optimization theory |
| 18 | [Training of physical neural networks (2025)](https://doi.org/10.1038/s41586-025-09384-2) | Learning across physical mechanisms |
| 19 | [Baez &amp; Pollard (2017) — A Compositional Framework for Reaction Networks](https://arxiv.org/abs/1704.02051) | Extension to chemical systems |
| 20 | [Du et al. (2026) — Uncertainty-Aware End-to-End Co-Design of Neural Network Processors](https://arxiv.org/abs/2606.04850) | Closest recent optimization precedent |

One additional development worth tracking is Kwisthout, Diehl and Donselaar's 2026 work, [Neuromorphic complexity theory: computational models and complexity classes for spiking neural networks](https://doi.org/10.1088/2634-4386/ae2cc1)\. It develops computational machine models and complexity classifications specifically for spiking neural systems, illustrating the ongoing effort to incorporate nontraditional computational mechanisms into complexity theory.  [tlooto](https://tlooto.com/paper/10.1088%2F2634-4386%2Fae2cc1?utm_source=chatgpt.com)

For books and broader foundational reading, I would prioritize Piccinini's *Physical Computation: A Mechanistic Account*, the *Handbook of Natural Computing*, and the literature on information theory, stochastic thermodynamics and compositional systems.

## 27. Researchers and research communities to investigate

| Researcher or community | Primary relevance |
|--------|--------|
| Herbert Jaeger | Generalized theories of computation |
| Susan Stepney, Clare Horsman, Viv Kendon | Physical and heterotic computing |
| Olivier Bournez, Amaury Pouly | Continuous computation and complexity |
| Johan Kwisthout | Neuromorphic complexity theory |
| David H. Wolpert and collaborators | Thermodynamic complexity of computation |
| James P. Crutchfield | Computational mechanics and information thermodynamics |
| Joni Dambre, Serge Massar | Dynamical computational capabilities |
| Andrea Censi, Gioele Zardini | Mathematical co-design and Pareto optimization |
| Tobias Fritz, Bob Coecke, Robert Spekkens | Mathematical resource theories |
| John Baez and collaborators | Compositional physical and chemical systems |
| Arvind Murugan, Menachem Stern | Physical learning |
| Logan Wright and collaborators | Physical neural networks |
| Pieter Rein ten Wolde | Biophysical information processing |
| Stefan Fischer and collaborators | Heterogeneous physical neural computation |

The most useful research discovery strategy would be to examine the citation networks connecting these communities, rather than studying each discipline in isolation.

---

# Part IX — How to make the literature review academically rigorous

## 28. The review itself could constitute a meaningful contribution

I would not conduct an ordinary survey organized around photonics, electronics, biology and chemistry.

Instead, I would conduct an **integrative theoretical review**, comparing the mathematical foundations of different computational theories.

For every relevant publication, I would extract the same information\:

| Dimension | Question to investigate |
|--------|--------|
| Definition | What qualifies as computation? |
| Physical assumptions | What physical systems and laws are assumed? |
| Mathematical objects | What states, processes, functions or relations are defined? |
| Representations | How are physical and abstract behaviors connected? |
| Dynamics | How are time, uncertainty, feedback and memory represented? |
| Computational capability | What behaviors can be realized? |
| Resources | Which costs are considered and how are they measured? |
| Task dependence | How is computational performance evaluated? |
| Composition | How are systems interconnected? |
| Learning | Can computational capabilities change? |
| Optimality | Can feasible or preferred systems be identified? |
| Guarantees | What theorems, bounds or empirical results are established? |
| Limitations | What systems or behaviors are excluded? |

The final review would investigate whether these different mathematical definitions are equivalent, complementary, incompatible or applicable at different levels of abstraction.

That is more valuable than producing another catalog of unconventional computing technologies.

### 28.1. Search domains for a formal review

| Literature cluster | Recommended search terminology |
|--------|--------|
| Foundations | Physical computation, generalized computation, concrete computation, natural computing, Fluent Computing |
| Computational models | Analog complexity, continuous computation, neuromorphic complexity, dynamical computation |
| Capabilities | Information-processing capacity, computational expressivity, task-dependent capacity |
| Physics | Thermodynamics of computation, physical complexity, energy–time–accuracy trade-offs |
| Composition | Heterotic computing, open dynamical systems, compositional abstraction, contextual refinement |
| Resources | Mathematical resource theories, physical resource convertibility, resource-aware computation |
| Selection | Algorithm selection, statistical experiments, computational suitability, task-conditioned performance |
| Optimization | Monotone co-design, functionality–resource relations, heterogeneous architecture optimization |
| Learning | Physical learning, equilibrium propagation, thermodynamics of learning |
| Biology | Cellular information processing, biological computation, morphological computation |
| Chemistry | Chemical reaction network computation, molecular programming, rate-independent computation |
| Validation | Beyond-CMOS benchmarking, physical neural computing benchmarks, architecture design-space exploration |

An academically defensible systematic review would require documenting databases, search strings, inclusion criteria, deduplication, citation-chaining procedures and the evidence supporting every identified research gap.

That should precede any claim of fundamental novelty.

### 28.2. Limitations of this review

I conducted a broad, iterative web literature search, including foundational publications, specialized mathematical theories, journal reviews, recent 2026 preprints and research-group publication records.

However, this is a preliminary integrative literature review, not an exhaustive systematic review. I have not independently reproduced the results of the cited papers, examined every full-text publication or completed a comprehensive bibliometric analysis. Some sources were assessed primarily through their abstracts or publisher summaries.

Two bibliographic corrections to the earlier tables: *Quantitative Foundations for Resource Theories* \(2018) is by **Dan Marsden and Maaike Zwart**, and the 2024 Physical Review X paper on absolute irreversibility and stochastic computation times is by **Gonzalo Manzano, Gülce Kardeş, Édgar Roldán and David H. Wolpert**, in that author order.  [DROPS](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2018.32?utm_source=chatgpt.com) [Phys. Rev. X](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.14.021026?utm_source=chatgpt.com)

The proposed mathematical synthesis, examples and research-gap assessments are my own conceptual contributions to our discussion. They should not be treated as established scientific results or verified novelty claims.

---

# Part X — Final synthesis

## 29. The fundamental scientific principles that emerge

After examining the literature, I would retain eight working principles as the conceptual foundations of the research.

**Principle I — Physicality.** Every physically implemented computation is constrained by the physical processes that realize it.

**Principle II — Representation.** Computational behavior depends on how physical states and processes represent abstract information.

**Principle III — Capability.** Physical mechanisms and dynamics determine the computational behaviors that can be realized under specified protocols and constraints.

**Principle IV — Resource dependence.** Computational capability must be considered relative to available physical, computational and informational resources.

**Principle V — Task dependence.** Computational suitability depends on the structure, requirements and environment of the problem.

**Principle VI — Compositionality.** The capabilities and costs of combined systems depend on their interactions, not solely on their individual properties.

**Principle VII — Adaptation.** Computational capabilities may change through learning, physical reconfiguration and structural evolution.

**Principle VIII — Conditional optimality.** Optimal computation is defined relative to a feasible design space, task requirements, physical constraints and objectives.

These are guiding principles, not yet a formal set of independent axioms. An important part of the research would be determining whether some can be derived from others or require further qualification.

## 30. The unified conceptual framework

Proposed conceptual synthesis connecting physical foundations to computational design. Learning and adaptation can affect every level.

## 31. The research direction I would ultimately recommend

**Toward a Unified Theory of Resource-Constrained Physical Computation**

*Foundations, computational capabilities, compositionality and task-dependent optimality.*

The major goal would be\:

> To establish a general theoretical relationship between physical mechanisms, achievable computational behaviors and resource requirements, enabling the rigorous characterization, comparison, composition and optimization of computational systems.

Its primary research question would be\:

> How can the intrinsic properties of physical systems be related to their computational capabilities and resource requirements in a way that preserves task-dependent performance and system-level behavior under composition?

And its principal practical output would be\:

> A mathematical framework capable of characterizing the feasible and Pareto-optimal computational systems for a given problem, together with an explanation of the physical, informational and architectural reasons underlying their suitability.

---

## 32. My overall conclusion

The literature strongly supports the importance of the research problem. It also shows that the mathematics needed to approach it is substantially more developed than one might initially expect.

We already have\:

- Theories defining physical computation.
- Theories relating physical dynamics to computational capabilities.
- Theories characterizing physical resource limits.
- Theories comparing decision-making capabilities.
- Theories composing physical and computational systems.
- Theories deriving Pareto-optimal engineering designs.

What I have not identified is a single mature framework that integrates all of these at the required level of generality while providing constructive, physically grounded predictions across fundamentally different computational paradigms.

That remains a research opportunity to verify, not an established proof of an unoccupied research gap.

The most promising contribution may therefore be neither a completely new theory of computation nor a comprehensive review of physical hardware.

It may be a **theory connecting physical computation to optimal computational design**, built upon the formal integration of existing research.

And the most fundamental question I would keep at the center of the entire program is\:

**Why is a particular physical mechanism computationally advantageous for a particular problem, and can that advantage be predicted from first principles?**

If we could answer that question rigorously, even for restricted classes of physical systems, we would already have made meaningful progress toward the broader unified theory.

---
Powered by [AI Exporter](https://saveai.net)
---

# Editorial assessment and research workflow — 28 November 2026

> **Provenance and limitation.** This section is a new assessment of the exported text above, not a transcription of the shared conversation. The public share link supplied for comparison could not be retrieved, and the export identifies a different conversation URL. Consequently, missing chat messages, interactive diagrams, numerical values and their original wording have **not** been recovered or verified. The incomplete interactive elements above should not be interpreted as experimental results. Compare against an accessible copy of the shared chat before claiming the export is complete.

## 1. Assessment

The strongest idea is to compare physical computing systems by what they can accomplish for a specified task, at a specified accuracy and under explicit resource constraints, including the costs of connecting them. This is a meaningful research direction. Its value would come from a precise result or useful prediction, not from the breadth of the label “unified theory.”

The preceding conversation combines established work, proposed definitions, speculative research gaps and illustrative examples. These have different evidential status. In particular:

- Physical implementation does not automatically make a system faster or more efficient: encoding, conversion, control, communication, error correction and readout must be counted at the same system boundary.
- A simulation of a physical system does not by itself establish a physical advantage. A fair comparison requires matched tasks, accuracy, workload, technology assumptions and complete costs.
- A representation of a physical process as computation is a modeling choice that needs an encoding, a decoding and a justified relationship to the task. It does not imply that every physical process is usefully a computer.
- A general definition of contextual dominance can be correct by construction yet offer no practical way to decide it. The research challenge is to find checkable sufficient conditions, useful bounds or informative counterexamples.
- A Pareto frontier is relative to the specified design space, objectives and constraints. It is not a proof of global physical optimality.
- The claimed gap and originality remain **unverified**. Existing work already covers substantial parts of this program; the full bibliography and claims in the export have not been independently audited. Dates, product specifications, reported performance and broken interactive displays require source-by-source checking.

Relevant starting points include [Horsman et al. on physical representation](https://royalsocietypublishing.org/doi/10.1098/rspa.2014.0182), [Jaeger et al. on unconventional physical computing](https://www.nature.com/articles/s41467-023-40533-1), [Dambre et al. on dynamical information-processing capacity](https://www.nature.com/articles/srep00514), and [Censi on compositional co-design](https://arxiv.org/abs/1512.08055). These are precedents to compare carefully, not evidence that the proposed synthesis is novel.

## 2. Working wording

**Working title:** Contextual comparison of resource-constrained physical computing systems.

**Motivation:** Different physical implementations of the same task may have different accuracy, energy, latency and interface costs. Component-level measurements alone may not predict their performance when connected to a larger system.

**Research question:** Under what explicit conditions does replacing one physical computing component with another preserve a system's task performance while respecting its resource budgets?

**Initial objective:** Define a restricted comparison for finite stochastic input–output systems, identify conditions under which replacement is safe in a specified class of contexts, and test those conditions with examples and counterexamples.

**Long-term ambition:** Extend any validated results to richer dynamics, heterogeneous interfaces and other physical substrates. This is a program of research, not a theory already established.

## 3. Minimal formal starting point

For an initial finite, discrete-time model, specify a component by its finite input, output and internal state spaces, an initial-state distribution, and a stochastic transition/output kernel. Specify admissible controls and resource accounting separately. A context is an explicitly permitted system into which the component can be connected; its interface and environment assumptions are part of the model. A task specifies input conditions, a target behavior and a loss or error criterion.

Let $\mathcal R(K[S],\tau,\mathbf b,\epsilon)$ mean that **there exists** an admissible protocol for the composed system $K[S]$ which satisfies task $\tau$ with error at most $\epsilon$ and resource use at most the componentwise budget $\mathbf b$. The accounting must include initialization, encoding, interface conversion, control and readout within the declared boundary. State whether resource bounds are worst-case or expected, and whether they hold per execution or over a workload.

For fixed task set $\mathcal T$, context class $\mathcal K$, and allowed budgets and tolerances, define

$$
A\succeq B\quad\Longleftrightarrow\quad
\forall K\in\mathcal K,\ \forall\tau\in\mathcal T,\ \forall(\mathbf b,\epsilon):\
\mathcal R(K[B],\tau,\mathbf b,\epsilon)\Rightarrow
\mathcal R(K[A],\tau,\mathbf b,\epsilon).
$$

This is a **proposed definition**, not a theorem or an algorithm. It requires compatible interfaces, well-defined composition and a common accounting convention. The protocol for $A$ may differ from that for $B$; the context and task remain fixed. Restricting $\mathcal K$ or $\mathcal T$ can change the ordering. Approximate substitution may require extra error or resources, in which case use explicit allowances instead of claiming the same-budget relation above.

**Candidate result to investigate:** identify an interface-preserving simulation of $B$ by $A$ with specified error and resource overhead, and prove that it yields a corresponding replacement guarantee for a stated class of contexts. The assumptions must control feedback, error accumulation and costs; a result for isolated one-step channels must not be silently extended to arbitrary stateful contexts. Compare the statement and proof with existing simulation, refinement and co-design results before claiming novelty.

## 4. A small counterexample to motivate interfaces

Suppose two components both return the correct bit with zero error. A costs 1 unit of energy and outputs a voltage signal; B costs 2 units and outputs an optical signal. A particular downstream context accepts optical signals only. If converting A's voltage to the required optical interface costs 3 units, while B connects directly at zero additional cost, their total costs are 4 and 2 units respectively. Under a 2-unit budget B is feasible and A is not, despite A's lower component cost.

These numbers are hypothetical, and the example assumes no cheaper admissible converter or alternative protocol. It illustrates why the boundary and available interfaces matter; it does not show that heterogeneous systems are generally better. A next step is to express this example in the finite model and test whether a proposed local dominance criterion incorrectly discards B.

## 5. Workflow and decision gates

1. **Recover the source.** Obtain an accessible copy of the shared chat and compare all messages and interactive outputs with this export. Add only verified missing material with its provenance; mark unrecoverable visual state explicitly.
2. **Build an evidence ledger.** For each consequential claim record the exact statement, primary source, page or section, evidence type, assumptions and verification status. Separate established results, interpretations, conjectures and hypothetical examples. Correct or qualify unsupported hardware figures and citations before reuse.
3. **Scope the literature.** Read the four starting papers and the most relevant refinement and statistical-comparison precedents in full. Record definitions, hypotheses, what each result proves and how the candidate result differs. Search citations in both directions; document databases, dates and search terms. Outcome: a defensible comparison, or a decision to narrow or change the question.
4. **Freeze a toy model.** Specify alphabets, time horizon, interfaces, noise, allowable protocols, task loss, resource units and system boundary. Start with finite one-step systems; add state and feedback only after the simpler case is understood. Outcome: unambiguous definitions and at least one nontrivial example.
5. **Prove or refute a precise claim.** Write the candidate assumptions and conclusion before attempting a proof. Look first for counterexamples, including conversion cost, correlated noise and repeated interaction. If a claim fails, record the counterexample and revise its assumptions. Outcome: a proof with its limits or a useful negative result.
6. **Evaluate a worked comparison.** Compare at least two implementations on the same input distribution or worst-case set, error target, workload and complete boundary. Include a reproducible parameter sweep and report assumptions and uncertainty. Hypothetical results demonstrate the model only; physical claims require measured or defensibly sourced device parameters.
7. **Write the first paper only after the gate.** Proceed when there is a clearly stated result or counterexample, a complete argument, a reproducible example and a documented distinction from closest prior work. Otherwise revise the model or research question. Structure: problem and contribution; related work; definitions; result and proof; example; limitations and future work.

## 6. Writing rules and next actions

Use “we define” for a modeling choice, “we prove” only with a proof, “we conjecture” for an unproved claim, and “the example suggests” for an illustration. State assumptions before conclusions; distinguish feasibility from optimality and component costs from end-to-end costs. Avoid “universal,” “first,” “optimal” and “from first principles” unless the scope and evidence justify them.

**Next actions:** (1) recover the inaccessible conversation; (2) create the evidence ledger and read the closest primary sources; (3) formalize the interface counterexample; (4) formulate one substitution claim with explicit overhead and search for a counterexample; (5) reassess novelty and whether the claim is worth proving. No schedule or experimental performance claim is implied.

---

# Theoretical-only revision

This revision supersedes the experimental and simulation requirements in the preceding workflow. The research can be pursued through definitions, mathematical analysis, proofs, counterexamples and critical comparison with published results. It does not require building a device, running a numerical simulation or making new measurements. It can establish conditional mathematical claims; it cannot independently establish a real-world performance advantage without empirical evidence.

## Scope and central question

The broader ambition remains to understand how physical mechanisms, representations, tasks, resources and composition relate. The initial contribution should be a tractable theoretical piece of that ambition, with explicit paths to generalization.

**Central question:** How can we characterize and compare what physical systems can compute, for specified tasks and resource constraints, and determine when those comparisons remain valid after systems are composed?

**Initial question:** What assumptions about interfaces, behavior and resource accounting are sufficient to guarantee that replacing one modeled component by another preserves specified task guarantees in a defined class of contexts?

A successful answer would be a conditional theorem, a counterexample identifying a necessary qualification, or a precise relationship to an existing theorem. None of these outcomes requires a claim to have founded a complete unified theory.

## Concepts the framework must eventually connect

- **Physical system and dynamics:** states, inputs, outputs, evolution and environment, with stochastic behavior where appropriate.
- **Representation and task:** encoding, decoding, admissible inputs, target behavior and error criterion; explain the relationship between physical and abstract descriptions.
- **Resources and boundaries:** time, energy, space, precision and other relevant costs, including preparation, interfaces and readout. Initially use abstract resource labels; their physical interpretation must be justified separately.
- **Capability and feasibility:** what tasks can be realized under stated protocols, tolerances and budgets, rather than an unconditional ranking of substrates.
- **Composition and context:** admissible connections, compatibility, feedback and the way behavior, error and costs combine.
- **Comparison and optimization:** equivalence, dominance and Pareto optimality relative to explicit tasks, contexts, feasible designs and objectives.
- **Adaptation:** changes to state, parameters or structure through learning or control. Treat this as a later extension, not a prerequisite for the first result.

These are requirements for the research program, not independent axioms or claims that a single framework already handles every case. Biological, chemical and quantum systems are potential later applications, each requiring appropriate assumptions and mathematical models.

## Revised theoretical workflow

1. **Audit the source and literature.** Recover the inaccessible shared chat when possible. Compare the proposed definitions with primary work on physical computation, stochastic processes, simulation and refinement, resource theories and co-design. Record what is proved, under which assumptions, and which full texts remain unread. Do not assert novelty based on a preliminary search.
2. **Define a minimal model.** Start with finite stochastic input–output systems and a finite horizon. Define encoding, decoding, tasks, error, contexts, admissible protocols and resource budgets. Specify whether costs and errors are worst-case or expected, and include interface costs in the declared boundary.
3. **Develop exact comparison first.** Define contextual dominance for a fixed family of tasks and contexts. Check elementary properties such as reflexivity and transitivity under explicit compatibility assumptions. Establish whether the definition is informative or simply restates feasibility.
4. **Analyze composition.** Formulate a local substitution condition and test it mathematically using small finite examples, including the interface-cost example above. Seek counterexamples before attempting a general proof. Make any assumptions about feedback, initial states and protocol access explicit.
5. **Extend cautiously.** If the exact result works, study approximate behavior and explicit error and resource overheads. Investigate whether and how these accumulate under sequential composition; treat feedback and concurrent composition separately. Compare every result with existing simulation and refinement theorems.
6. **Connect to the broader program.** Explain precisely which concepts are covered by the result and which remain outside it. Explore relationships to physical representation, resource accounting and Pareto design through definitions and propositions, without claiming that abstract cost variables automatically model real energy or time.
7. **Produce a theoretical paper or a negative result.** A first paper needs a precise question, literature comparison, assumptions, a proved proposition or informative counterexample, and limitations. A discovery that a proposed theorem is already known is still useful: either identify a justified new extension or change the question.

## Standard of evidence

A proof establishes a conclusion within its assumptions. A hand-worked example checks understanding and may refute an overly broad claim; it does not establish typical performance. Published measurements can motivate or illustrate the model if their provenance and applicability are clear, but the project need not reproduce them. Predictions about real devices require a justified mapping from the mathematical model to physical behavior and, ultimately, independent empirical validation.

**Immediate next step:** write a one-page formal specification of a finite one-step component, task and interface, then formulate a precise substitution proposition and try to disprove it with a small counterexample. Read the closest existing results before presenting any proposition as original.
