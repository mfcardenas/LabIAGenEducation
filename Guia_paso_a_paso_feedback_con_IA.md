# Guía paso a paso · Feedback con IA en tu asignatura
## De cero a feedback entregado al estudiante · 10 pasos

##### Profesor: Marlon Cárdenas Bonett
##### Curso: IA Gen 2025-2026

> **Lee esto como un tutorial.** Cada paso tiene lo que haces tú, lo que copias,
> lo que obtienes y lo que revisas. Sigue el orden. Al final del paso 10
> habrás completado un ciclo completo de feedback asistido por IA.
>
> **Tiempo total estimado:** 90 minutos la primera vez. 20 minutos cada vez
> que lo repitas con nuevos entregables.

---

## Antes de empezar · Elige tu plataforma

Solo necesitas una. Marca la tuya y sigue las instrucciones de esa columna cuando aparezcan.

| | ChatGPT | Claude | Gemini |
|---|---|---|---|
| **Dónde** | chat.openai.com | claude.ai | gemini.google.com |
| **Función** | Custom GPT (plan de pago) o simplemente un chat (plan gratuito) | Project (gratuito) | Gem (gratuito) |
| **Cómo crear** | Menú lateral → Explorar GPTs → Crear | Menú lateral → Projects → Create Project | Menú → Gem Manager → New Gem |
| **Dónde pegar instrucciones** | En "Instructions" del GPT (o como primer mensaje del chat) | En "Project instructions" | En "Instructions" del Gem |
| **Dónde subir archivos** | En "Knowledge" del GPT | En "Project knowledge" → Add content | En "Upload" del Gem |

> **Si no tienes plan de pago en ChatGPT:** no necesitas crear un Custom GPT. Usa un chat normal y pega las instrucciones como primer mensaje. Funciona igual, solo que no se guarda entre sesiones.

---

---

# PASO 0 · Elige una asignatura y una tarea

No inventes nada nuevo. Toma algo que **ya uses**.

```
Mi asignatura: _______________________________________________
Mi tarea:      _______________________________________________
```

**Para este tutorial vamos a usar un ejemplo concreto** que puedes seguir en paralelo con tu propio caso. Si no tienes un caso a mano, usa el nuestro:

> **Ejemplo del tutorial:**
> Asignatura: Introducción a la Economía (1.º de Grado en ADE)
> Tarea: "Escribe un informe de 800 palabras analizando las causas de la inflación en la eurozona en 2024-2025. Usa al menos 3 fuentes."

---

---

# PASO 1 · Escribe tu rúbrica

**Qué haces tú:** escribes una rúbrica de 3 criterios. Solo 3. Con 3 niveles cada uno (A, B, C). Sin la IA. Esto es trabajo tuyo.

**Por qué importa:** sin rúbrica, la IA da feedback genérico e inútil. La rúbrica es lo que convierte a la IA en tu asistente en vez de en un charlatan.

**Cómo hacerlo:** para cada criterio, responde: ¿qué diferencia un trabajo excelente de uno insuficiente en este aspecto concreto?

### Ejemplo del tutorial

```
RÚBRICA · Informe sobre inflación

CRITERIO 1 · Identificación de causas
  A: Identifica al menos 3 causas diferentes (demanda, oferta,
     monetaria) y las distingue con claridad.
  B: Identifica 1-2 causas, o mezcla causas sin distinguirlas.
  C: No identifica causas concretas. Se queda en "la inflación
     sube porque todo sube".

CRITERIO 2 · Uso de datos y fuentes
  A: Usa al menos 3 fuentes reales (Eurostat, BCE, prensa
     económica), cita datos concretos (cifras, fechas), las
     integra en el argumento.
  B: Usa 1-2 fuentes, o las cita sin integrarlas, o incluye
     alguna fuente no verificable.
  C: No usa fuentes, o inventa datos.

CRITERIO 3 · Estructura y claridad
  A: Introducción con tesis, desarrollo ordenado, conclusión
     que no repite la introducción.
  B: Estructura reconocible pero tesis vaga o conclusión
     repetitiva.
  C: Sin estructura clara. Parece una lista de ideas sueltas.
```

### Ahora hazlo tú

Escribe tu rúbrica de 3 criterios aquí (a mano o en un documento):

```
RÚBRICA · [Tu tarea]

CRITERIO 1 · _______________________________________________
  A: __________________________________________________________
  B: __________________________________________________________
  C: __________________________________________________________

CRITERIO 2 · _______________________________________________
  A: __________________________________________________________
  B: __________________________________________________________
  C: __________________________________________________________

CRITERIO 3 · _______________________________________________
  A: __________________________________________________________
  B: __________________________________________________________
  C: __________________________________________________________
```

**Comprobación antes de seguir:** ¿cada criterio tiene 3 niveles distintos y concretos? ¿Podrías poner un trabajo real en cada nivel sin dudar mucho? Si no, ajústalo ahora.

---

---

# PASO 2 · Configura tu asistente de feedback

**Qué haces tú:** creas un asistente en tu plataforma (o un chat con instrucciones) que ya tiene tu rúbrica integrada. Así no la copias cada vez.

**Abre tu plataforma y haz lo siguiente:**

1. Crea un nuevo Project / GPT / Gem.
2. Ponle un nombre claro: **"Corrector – [tu asignatura]"**.
3. Pega estas instrucciones (adapta las partes entre corchetes):

---

### Instrucciones para pegar

Copia esto entero. Sustituye solo lo que está entre `[corchetes]`:

```
Eres un asistente de corrección para la asignatura
[NOMBRE DE TU ASIGNATURA] de [NIVEL: 1.º Grado / Máster / etc.]
en [UNIVERSIDAD].

Tu función es aplicar la rúbrica que te proporciono a los
entregables de los estudiantes y producir un borrador de
feedback que el docente revisará antes de enviarlo.

IMPORTANTE: Tú produces borradores. El docente decide qué se
envía. Nunca actúes como si tu feedback fuera definitivo.

─── RÚBRICA ───

[PEGA AQUÍ TU RÚBRICA DEL PASO 1, TAL CUAL]

─── CÓMO PRODUCES EL FEEDBACK ───

Para cada entregable que te pase:

1. TABLA DE EVALUACIÓN
   Para cada criterio de la rúbrica:
   - Indica el nivel (A, B o C).
   - Cita la evidencia textual del entregable entre comillas.
     Si no encuentras evidencia, escribe "no hay evidencia
     en el texto".
   - Señala el problema principal (máximo 1 por criterio).
   - Sugiere una mejora concreta. Prohibido decir "podrías
     profundizar" o "podrías mejorar". Di exactamente qué
     hacer y cómo.

2. VERIFICACIÓN
   Marca con [VERIFICAR] cualquier dato, referencia o
   afirmación del estudiante que no puedas comprobar.
   Si una referencia bibliográfica te parece inventada,
   dilo explícitamente.

3. RETROALIMENTACIÓN PROACTIVA
   Un párrafo final (máx. 100 palabras) con un consejo
   para el PRÓXIMO trabajo, no para este. Algo que el
   estudiante pueda aplicar inmediatamente.

─── TONO ───

- Directo y formativo.
- Segunda persona del singular (tú).
- Nunca condescendiente.
- Nunca genérico.

─── LO QUE NO HACES ───

- No pones nota numérica. Eso lo decide el docente.
- No inventas datos ni fuentes.
- No asumes cosas que no están en el texto del estudiante.
- Si el estudiante ha incluido una declaración de uso de IA,
  la evalúas como parte del feedback.
```

### Ejemplo del tutorial ya rellenado

Para nuestra asignatura de Economía, la sección `─── RÚBRICA ───` queda así:

```
─── RÚBRICA ───

CRITERIO 1 · Identificación de causas
  A: Identifica al menos 3 causas diferentes (demanda, oferta,
     monetaria) y las distingue con claridad.
  B: Identifica 1-2 causas, o mezcla causas sin distinguirlas.
  C: No identifica causas concretas. Se queda en "la inflación
     sube porque todo sube".

CRITERIO 2 · Uso de datos y fuentes
  A: Usa al menos 3 fuentes reales (Eurostat, BCE, prensa
     económica), cita datos concretos (cifras, fechas), las
     integra en el argumento.
  B: Usa 1-2 fuentes, o las cita sin integrarlas, o incluye
     alguna fuente no verificable.
  C: No usa fuentes, o inventa datos.

CRITERIO 3 · Estructura y claridad
  A: Introducción con tesis, desarrollo ordenado, conclusión
     que no repite la introducción.
  B: Estructura reconocible pero tesis vaga o conclusión
     repetitiva.
  C: Sin estructura clara. Parece una lista de ideas sueltas.
```

4. **Sube tus materiales de apoyo** (opcional pero útil): guía docente, apuntes, bibliografía recomendada. Así el asistente puede verificar si las fuentes del estudiante son apropiadas.

**Comprobación antes de seguir:** envía un mensaje de prueba al asistente: "¿Cuáles son los criterios de la rúbrica?" Debe responder con tus 3 criterios. Si no los tiene, revisa que pegaste bien las instrucciones.

---

---

# PASO 3 · La entrega del estudiante

**Qué haces tú:** recibes un entregable real (o usas el ejemplo del tutorial para practicar).

### Ejemplo del tutorial: entrega de un estudiante

> **Estudiante:** Alumno/a 14
> **Tarea:** Informe sobre las causas de la inflación

---

*La inflación en Europa: un problema de todos*

La inflación ha sido uno de los grandes problemas de la economía europea en los últimos años. En este informe voy a explicar por qué ha subido tanto y cuáles son las consecuencias para los ciudadanos.

La primera causa de la inflación fue la pandemia de COVID-19, que provocó una interrupción de las cadenas de suministro globales. Muchos productos dejaron de llegar a Europa y los precios subieron por la escasez. Según el Banco Central Europeo (2023), la inflación alcanzó un máximo del 10,6% en octubre de 2022.

La segunda causa fue la guerra en Ucrania, que disparó los precios de la energía y los alimentos. El gas natural, del que Europa dependía de Rusia, se encareció enormemente. Esto afectó a toda la cadena productiva.

Además, los gobiernos europeos inyectaron mucho dinero durante la pandemia (programas de ayuda, ERTEs) y esto generó más dinero en circulación, lo que también contribuyó a la inflación según la teoría monetarista.

Sin embargo, a finales de 2024 la inflación empezó a bajar gracias a las subidas de tipos de interés del BCE. Según García-Fernández y López (2024), la política monetaria restrictiva fue el factor determinante en la reducción de la inflación, que se situó por debajo del 3% a mediados de 2025.

En conclusión, la inflación fue causada por varios factores y ahora está bajando. Es un tema complejo que afecta a todos los ciudadanos.

**Fuentes:**
- Banco Central Europeo (2023). Informe anual 2022.
- García-Fernández, M. y López, A. (2024). Monetary policy effectiveness in the eurozone post-pandemic. European Economic Review, 45(2), 112-130.
- El País (2024). "La inflación en España baja al 2,8% en noviembre".

---

### Qué tiene bien y qué tiene mal esta entrega (para que sepas qué esperar de la IA)

- **Bien:** identifica 3 causas distintas (oferta, energía, monetaria), usa una fuente real (BCE) y una de prensa (El País), tiene estructura reconocible.
- **Mal:** la referencia García-Fernández y López (2024) es probablemente inventada, la tesis es genérica ("voy a explicar"), la conclusión no aporta nada, y no hay declaración de uso de IA.

---

---

# PASO 4 · CAPA 1 · Genera el borrador de feedback

**Qué haces tú:** le pasas el entregable al asistente que configuraste en el Paso 2.

**Cómo hacerlo:** en tu chat con el asistente, escribe exactamente esto:

```
Evalúa este entregable con la rúbrica:

"""
[PEGA AQUÍ EL TEXTO DEL ESTUDIANTE]
"""
```

Eso es todo. La rúbrica, el formato y el tono ya están en las instrucciones del asistente. No necesitas repetirlos.

**Envíalo y espera el resultado.**

### Qué deberías obtener (ejemplo del tutorial)

El asistente debería devolver algo parecido a esto:

---

**TABLA DE EVALUACIÓN**

| Criterio | Nivel | Evidencia | Problema | Mejora |
|---|---|---|---|---|
| **1. Causas** | **B+** | Identifica 3 causas: cadenas de suministro ("interrupción de las cadenas de suministro globales"), energía ("la guerra en Ucrania disparó los precios de la energía") y política monetaria ("los gobiernos inyectaron mucho dinero"). | Las tres causas están presentes pero la tercera (monetaria) está poco desarrollada. Solo una frase, sin datos. | Desarrolla la causa monetaria: ¿cuánto dinero se inyectó? ¿Qué programas concretos? Cita el volumen de los programas PEPP o Next Generation EU con cifra. |
| **2. Datos y fuentes** | **B** | Cita el BCE (dato del 10,6% en octubre 2022 — correcto), El País (dato del 2,8%). García-Fernández y López (2024) [VERIFICAR] — no localizable en bases de datos. | Una de las tres fuentes es probablemente inventada. Solo un dato cuantitativo concreto (10,6%). | Sustituye García-Fernández por una fuente verificable. Opciones: Eurostat (HICP data), BCE (Survey of Professional Forecasters), o FMI (World Economic Outlook). Añade al menos un dato más con cifra. |
| **3. Estructura** | **B** | Tiene introducción ("voy a explicar por qué ha subido"), desarrollo en párrafos temáticos, y conclusión. | La introducción anuncia un tema, no una tesis. La conclusión ("fue causada por varios factores y ahora está bajando") repite lo dicho sin añadir análisis. | Reformula la introducción como tesis: "La inflación en la eurozona 2022-2024 fue resultado de la convergencia de tres factores — oferta, energía y política monetaria — y su reducción se explica principalmente por la respuesta del BCE." En la conclusión, evalúa: ¿cuál de los tres factores pesó más? |

**[VERIFICAR]** La referencia García-Fernández, M. y López, A. (2024), *European Economic Review*, 45(2), 112-130, no aparece en las bases de datos académicas habituales. Verificar antes de dar feedback al estudiante.

**RETROALIMENTACIÓN PROACTIVA**
Para tu próximo informe: empieza escribiendo una sola frase que resuma tu argumento principal. Esa frase es tu tesis. Todo lo demás debe apoyarla. Si un párrafo no apoya tu tesis, elimínalo o reformúlalo. Y verifica cada referencia en Google Scholar antes de incluirla: si no la encuentras, no la uses.

---

**Comprobación antes de seguir:** ¿el output tiene la tabla con los 3 criterios? ¿Cita evidencia del texto del estudiante? ¿Hay al menos un [VERIFICAR]? Si falta algo, pídele que complete: "Falta la evidencia textual del criterio 2. Complétala."

---

---

# PASO 5 · Verifica lo que marcó [VERIFICAR]

**Qué haces tú:** antes de tocar nada del feedback, compruebas las marcas [VERIFICAR].

**Cómo:** abre Google Scholar (scholar.google.com) y busca la referencia que la IA marcó como dudosa.

### Ejemplo del tutorial

Buscamos: `García-Fernández López 2024 monetary policy eurozone European Economic Review`

**Resultado:** no aparece. La referencia es inventada.

**Lo que anotas:**

```
[VERIFICAR] García-Fernández y López (2024) → NO EXISTE.
Decisión: señalar al estudiante que verifique sus fuentes.
Sugerir alternativa: Eurostat HICP dataset o BCE Annual Report.
```

> **Regla general:** si la IA marca algo con [VERIFICAR] y tú no lo compruebas, estás enviando feedback potencialmente falso. Nunca saltes este paso.

---

---

# PASO 6 · CAPA 2 · Edita el borrador de feedback

**Qué haces tú:** lees el borrador de la IA y haces tres tipos de edición.

### Edición tipo 1 · Corregir errores de la IA

Lee cada fila de la tabla. ¿Hay algo incorrecto?

En nuestro ejemplo: la IA dijo "B+" en el criterio 1. Tu rúbrica no tiene "B+". **Cámbialo a B.** Las rúbricas son A/B/C, no escalas continuas.

### Edición tipo 2 · Eliminar lo genérico

Busca frases tipo:
- "podrías profundizar más en este aspecto"
- "tu argumento mejoraría significativamente"
- "es importante que consideres"

Si encuentras alguna, **táchala y sustitúyela por algo concreto** o elimínala directamente.

En nuestro ejemplo, el feedback de la IA es bastante concreto. Pero la frase "Desarrolla la causa monetaria" podría ser más específica. Edítala:

> ~~"Desarrolla la causa monetaria: ¿cuánto dinero se inyectó?"~~
> → "La causa monetaria se queda en una frase. Añade un dato: el programa PEPP del BCE movilizó 1,85 billones de euros. Ese dato convierte tu afirmación en un argumento."

### Edición tipo 3 · Añadir lo que solo tú sabes

Tú conoces al estudiante. La IA no. Añade contexto personal:

> "Noto que este informe es mejor que el anterior en estructura: los párrafos siguen un orden lógico. El paso siguiente es la precisión de los datos. Vienes de un bachillerato de ciencias sociales, así que acceder a Eurostat no debería costarte. Si no encuentras los datos, ven a tutoría el martes."

### Tu feedback editado final

Así queda el feedback que **tú firmas y envías al estudiante**. La IA no aparece por ningún lado:

---

**Feedback · Informe sobre inflación · Alumno/a 14**

| Criterio | Nivel | Comentario |
|---|---|---|
| **Causas** | **B** | Identificas tres causas (oferta, energía, monetaria), que es lo que se pedía. Pero la tercera se queda en una sola frase sin datos. El programa PEPP del BCE movilizó 1,85 billones de euros — ese dato convierte tu afirmación en un argumento. Busca esa cifra y úsala. |
| **Datos y fuentes** | **B** | El dato del BCE (10,6% en octubre 2022) es correcto y está bien integrado. El artículo de El País aporta contexto. Pero la referencia de García-Fernández y López (2024) no existe en ninguna base de datos académica. Verifica siempre tus fuentes en Google Scholar antes de incluirlas. Sustituye esa referencia por Eurostat o el informe anual del BCE de 2024. |
| **Estructura** | **B** | La estructura está bien: hay introducción, desarrollo y conclusión. Pero "voy a explicar por qué ha subido" no es una tesis, es un anuncio de tema. Una tesis sería: "La inflación fue resultado de tres factores, pero el más determinante fue X". Y la conclusión repite lo dicho — debería evaluar cuál de los tres factores pesó más. |

Noto que este informe mejora respecto al anterior en estructura y uso de fuentes reales. El paso siguiente es la precisión: cada afirmación necesita un dato detrás. Para el próximo trabajo, escribe primero tu tesis en una sola frase. Si nadie puede estar en desacuerdo con ella, no es una tesis.

---

**Comprobación antes de seguir:** lee tu feedback en voz alta. ¿Suena como tú? ¿Hay algo que un estudiante leería y pensaría "esto lo ha escrito una máquina"? Si sí, reescríbelo.

---

---

# PASO 7 · CAPA 3 · Prepara las preguntas de conversación

**Qué haces tú:** escribes 2 o 3 preguntas que le harías al estudiante en una tutoría o defensa oral. Estas preguntas NO se las haces a la IA ni se las envías por escrito. Son para conversación.

**Regla:** si la IA podría responder la pregunta, no es de Capa 3. Las preguntas de Capa 3 son sobre el **proceso del estudiante**, no sobre el contenido.

### Ejemplo del tutorial

```
PREGUNTAS DE CAPA 3 · Alumno/a 14

1. "La referencia de García-Fernández no existe. ¿Cómo
   la encontraste? ¿La buscaste en Google Scholar?"
   → Objetivo: descubrir si usó IA para generar referencias.

2. "De las tres causas que mencionas, ¿cuál crees que fue
   la más importante? ¿Por qué no lo dices en el informe?"
   → Objetivo: ver si tiene criterio propio o solo listó.

3. "Si tuvieras que explicar esto en 2 minutos a alguien
   que no sabe economía, ¿qué le dirías?"
   → Objetivo: verificar comprensión real vs. texto copiado.
```

### Ahora hazlo tú

```
PREGUNTAS DE CAPA 3 · Mi estudiante

1. "___________________________________________________"
   → Objetivo: _________________________________________

2. "___________________________________________________"
   → Objetivo: _________________________________________

3. "___________________________________________________"
   → Objetivo: _________________________________________
```

**Cuándo usarlas:** en tutoría, en defensa oral, o en un comentario de voz grabado de 2 minutos que envías por el campus virtual.

---

---

# PASO 8 · Envía el feedback al estudiante

**Qué haces tú:** envías el feedback del Paso 6 por el canal habitual (campus virtual, correo, etc.). La Capa 3 se reserva para la conversación.

**Lo que el estudiante recibe:**
- Tu tabla con los 3 criterios, niveles y comentarios.
- Tu párrafo de retroalimentación proactiva.
- Si procede, una invitación a tutoría.

**Lo que el estudiante NO recibe:**
- El output original de la IA.
- La mención de que usaste IA.
- La nota numérica (eso va al acta, no al feedback formativo).

---

---

# PASO 9 · Repite con los demás entregables

**Qué haces tú:** repites los pasos 4–8 para cada estudiante. Con el asistente ya configurado, esto va mucho más rápido.

**Flujo rápido por estudiante:**

```
1. Pega el entregable en el chat del asistente.      → 30 seg
2. Lee el output de la IA.                            → 2 min
3. Verifica los [VERIFICAR].                          → 2 min
4. Edita: corrige, elimina genéricos, añade contexto. → 5 min
5. Copia el feedback editado al campus virtual.       → 1 min
                                              Total ≈ 10 min
```

Compara con el tiempo que tardas sin IA: si corriges un informe de 800 palabras en 20 minutos, estás ahorrando la mitad. Pero el ahorro real está en la **consistencia**: el asistente aplica la misma rúbrica a todos, y tú solo añades el contexto personal.

---

---

# PASO 10 · Retroalimentación proactiva grupal

**Qué haces tú:** después de corregir todos los entregables (o al menos 10-15), generas un mensaje para toda la clase sobre los patrones que has detectado.

**Cómo:** en el mismo asistente, escribe esto:

```
He corregido [N] informes con la rúbrica. Estos son los
patrones que he encontrado:

ERRORES FRECUENTES:
1. [Describe el error + cuántos lo cometen]
2. [...]
3. [...]

LO QUE SÍ FUNCIONA:
1. [...]

Redáctame un mensaje para la clase (300 palabras máximo):
- Empieza por lo que sí funciona.
- Aborda los 3 errores principales con un ejemplo concreto
  y una acción para corregirlo.
- Termina con lo que espero en el próximo entregable.
```

### Ejemplo del tutorial

```
He corregido 28 informes sobre inflación. Patrones:

ERRORES FRECUENTES:
1. 20 de 28 no tienen tesis (solo "voy a analizar X").
2. 11 de 28 incluyen al menos una referencia que no existe.
3. 22 de 28 tienen conclusiones que repiten la introducción.
4. Solo 4 de 28 incluyeron declaración de uso de IA.

LO QUE SÍ FUNCIONA:
1. La mayoría identifica al menos 2 causas correctas.
2. El dato del BCE (10,6%) aparece bien citado en casi todos.
```

**El asistente genera un borrador.** Tú lo editas (como en el Paso 6) y lo publicas en el foro del campus virtual o lo lees en clase.

### Ejemplo de mensaje proactivo editado

> **Antes del próximo informe: lo que estoy viendo**
>
> Lo que funciona: la mayoría habéis identificado correctamente las causas principales de la inflación y el dato del BCE del 10,6% aparece bien citado en casi todos los informes. Eso indica que estáis leyendo las fuentes.
>
> Tres cosas que quiero ver diferentes en el próximo trabajo:
>
> **1. Tesis, no tema.** 20 de 28 informes empiezan con "voy a explicar X". Eso anuncia un tema, no defiende una posición. Una tesis es una frase con la que alguien puede estar en desacuerdo. Ejemplo: "El factor más determinante de la inflación fue la crisis energética, no la política monetaria." Escribidla antes de redactar y ponedla en la primera página.
>
> **2. Verificad las referencias.** He encontrado 11 informes con al menos una referencia que no existe en Google Scholar. Si la habéis obtenido de un modelo de IA, sabed que inventan referencias constantemente. La regla: si no la encontráis en Google Scholar, no la citéis.
>
> **3. Conclusión que evalúe, no que repita.** Casi todos repetís en la conclusión lo que dijisteis en la introducción. La conclusión debe responder una pregunta que no respondisteis al principio: ¿cuál de los factores fue el más importante? ¿Se podría haber evitado? ¿Qué viene ahora?
>
> A partir del próximo entregable, la declaración de uso de IA es obligatoria. No penaliza usar IA. Penaliza no declararlo.

---

---

# RESUMEN VISUAL · Las tres capas en acción

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│  PASO 1-2 · PREPARACIÓN (una sola vez por asignatura)   │
│  Tú escribes la rúbrica y configuras el asistente.      │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  CAPA 1 · MÁQUINA (pasos 4-5)                           │
│  La IA aplica tu rúbrica al entregable.                 │
│  Produce un borrador de feedback.                       │
│  Marca lo que no puede verificar.                       │
│  Tú verificas los [VERIFICAR].                          │
│                                                         │
│  Tiempo: 3-5 minutos por estudiante.                    │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  CAPA 2 · HÍBRIDA (paso 6)                              │
│  Tú corriges errores de la IA.                          │
│  Tú eliminas lo genérico.                               │
│  Tú añades lo que solo tú sabes del estudiante.         │
│  Tú firmas. El estudiante recibe TU feedback.           │
│                                                         │
│  Tiempo: 5-8 minutos por estudiante.                    │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  CAPA 3 · HUMANA (paso 7)                               │
│  Preguntas sobre el proceso, no sobre el contenido.     │
│  Conversación en tutoría o defensa oral.                │
│  Lo que la IA no puede hacer: entender al estudiante.   │
│                                                         │
│  Tiempo: 5-10 minutos por estudiante, solo cuando       │
│  sea necesario.                                         │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  RETROALIMENTACIÓN PROACTIVA (paso 10)                  │
│  Después de N entregas: mensaje grupal.                 │
│  Anticipa errores del próximo entregable.               │
│  Una sola vez por tanda de corrección.                  │
│                                                         │
│  Tiempo: 15 minutos una vez.                            │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

---

# PREGUNTAS FRECUENTES

**¿Tengo que crear un asistente nuevo para cada tarea?**
No. Un asistente por asignatura basta. Cuando cambies de tarea, actualiza la rúbrica en las instrucciones.

**¿Puedo usar el plan gratuito de ChatGPT/Claude/Gemini?**
Sí. La diferencia es que en el plan gratuito no guardas el asistente: tienes que pegar las instrucciones como primer mensaje del chat cada vez. Funciona igual, solo es menos cómodo.

**¿Y si la IA da un nivel que yo considero incorrecto?**
Cámbialo. Tú decides, no la IA. Para eso existe la Capa 2.

**¿Debo decirle al estudiante que usé IA?**
Es una decisión institucional. En muchas universidades, el feedback se considera trabajo del docente independientemente de las herramientas usadas. Lo importante: el estudiante recibe **tu** feedback, editado por ti, firmado por ti.

**¿Puedo pedirle a la IA que evalúe todo a la vez (un batch de 30 trabajos)?**
No es recomendable. La calidad baja mucho cuando procesas varios entregables en un solo prompt. Uno por uno. El cuello de botella real no es la IA: es tu edición, y esa no se puede hacer en batch.

**¿Qué hago si un estudiante me pregunta si usé IA para corregir?**
"El feedback que recibes es mío. Uso herramientas que me ayudan a ser más consistente en la aplicación de la rúbrica, pero cada comentario que lees lo he revisado y editado personalmente."

**¿Cuándo deja de ser útil?**
Cuando los entregables son tan creativos o diversos que la rúbrica no los captura. Proyectos finales muy abiertos, TFGs, trabajos de investigación con metodologías distintas. Ahí la Capa 1 aporta poco y la Capa 3 lo es todo.

---

---

# LISTA DE COMPROBACIÓN FINAL

Antes de enviar el feedback de un estudiante, verifica:

- [ ] ¿He revisado todos los [VERIFICAR] de la IA?
- [ ] ¿He eliminado todo lenguaje genérico ("podrías mejorar")?
- [ ] ¿He añadido algo que solo yo sé del estudiante?
- [ ] ¿El tono suena como yo, no como una máquina?
- [ ] ¿Le digo al estudiante exactamente QUÉ hacer, no solo QUÉ falta?
- [ ] ¿La retroalimentación proactiva le sirve para el PRÓXIMO trabajo?
- [ ] ¿He preparado preguntas de Capa 3 por si necesito tutoría?
