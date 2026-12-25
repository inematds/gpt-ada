# GPT-Ada: la forma de trabajar que ya puedes usar

[![GPT-Ada: la forma de trabajar que ya puedes usar](guia/assets/banner-es.jpg)](https://inematds.github.io/gpt-ada/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guía: **https://inematds.github.io/gpt-ada/guia/es/**

🎬 Video (en portugués): [GPT-Ada, de OpenAI: ¿la mejor IA tendrá portero? 3 futuros posibles](https://www.youtube.com/watch?v=vVkjDy5VFv4)

🎬 Short (en portugués): [GPT-Ada, de OpenAI: ¿el futuro de la IA es solo por invitación?](https://www.youtube.com/watch?v=I2K7WWea-mk)

## Qué es

GPT-Ada, la IA más potente de OpenAI, solo está disponible para empresas e investigadores seleccionados. Puedes aplicar la forma de trabajar que mostró la empresa con GPT-Ada a los modelos que ya usas: una prueba decide si el trabajo está listo y varios agentes se reparten las tareas. Este kit gratuito incluye tres fichas: el proyecto con juez, con una instrucción para pegar en Codex o Claude Code; lo que bloqueará el próximo Claude Opus; y lo que hoy es público o de acceso restringido.

**El kit no da acceso a GPT-Ada ni promete el resultado de OpenAI.**

| Ficha | Para qué sirve |
|---|---|
| [Proyecto con juez](kit/projeto-com-juiz.md) (en portugués) | Completar el objetivo, la prueba y las partes del proyecto, y pegar la instrucción |
| [El límite de Opus 5.6](kit/proximo-opus-bloqueia.md) (en portugués) | Saber si el bloqueo de Anthropic afecta tu trabajo |
| [Público o restringido](kit/publico-ou-fechado.md) (en portugués) | Ver qué puedes usar al 23/12/2026 |

## Instrucción para pegar en la IA

> Lee la ficha kit/projeto-com-juiz.md del repositorio https://github.com/inematds/gpt-ada y trabaja conmigo de esa manera. Primero, hazme una pregunta a la vez para completar la ficha. Después, propón el juez con sus casos de prueba y espera mi aprobación antes de empezar a construir. Solo di "listo" si incluyes la última salida del juez.

## Dónde descargarlo

No hay instalador. El repositorio está en https://github.com/inematds/gpt-ada.

## Qué medimos

El 22/12/2026, la instrucción con juez pasó 49 de 49 casos visibles y 32 de 32 casos reservados, tanto en Codex como en Claude Code. Sin juez, Claude Code también acertó en todos los casos y tardó menos. En un proyecto pequeño y bien descrito, el juez aportó evidencia de que el resultado era correcto, pero no lo mejoró. Consulta los detalles en [teste/RESULTADO.md](teste/RESULTADO.md) (en portugués).

## Cuánto cuesta

La guía y el kit son gratuitos y no cobran por uso. Para usar la instrucción, necesitas una suscripción con Codex o Claude Code, y el trabajo consume el límite de tu plan. El kit no incluye el precio de la suscripción: revisa el precio en el sitio oficial.

- **🧠 IA:** Ayuda a llenar la hoja, propone la prueba, reparte las partes entre agentes, hace y corrige. Cada agente adicional consume más del límite de tu plan.
- **⚙️ Programa, sin IA:** El juez, una prueba en Python que se ejecuta en tu computadora. Compara cada respuesta con la clave de respuestas y muestra el marcador, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a organizar un proyecto con la IA usando los modelos de acceso público de hoy, para que una prueba te diga si cada caso pasó sin tener que confiar en la palabra de la IA. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Hoja del proyecto con juez (en portugués)](kit/projeto-com-juiz.md)**: te muestra cómo definir el objetivo, la prueba, los casos, las partes, los límites y cuándo parar antes de abrir la IA.
- **[Instrucción para pegar en tu IA (en portugués)](kit/projeto-com-juiz.md)**: le indica a la IA que divida el trabajo entre agentes, deje intacta la prueba y solo dé el trabajo por terminado cuando incluya el puntaje en su respuesta.
- **[El límite de Claude Opus 5.6 (en portugués)](kit/proximo-opus-bloqueia.md)**: te muestra, caso por caso, qué bloquea Anthropic al crear modelos de lenguaje y qué queda fuera de ese bloqueo.
- **[Acceso público o restringido (en portugués)](kit/publico-ou-fechado.md)**: compara qué ponen OpenAI y Anthropic a disposición del público y qué reservan para unos pocos, con datos al 23 de diciembre de 2026.

**Qué más incluye el kit**

- **[Playbook (en portugués)](PLAYBOOK.md)**: te enseña a armar un proyecto con juez, desde la carpeta vacía hasta la revisión final, y qué hacer si algo sale mal.
- **[Proyecto de ejemplo con juez](teste/projeto)**: incluye la descripción del recibo de un boleto bancario pagado con retraso, 49 casos y el programa que muestra el puntaje de cada parte.
- **[Revisión con los casos guardados](teste/confere.sh)**: ejecuta los 49 casos visibles y otros 32 guardados aparte en el código del ejemplo, y te avisa si se modificó el juez de la carpeta.
- **[Resultado de nuestra prueba (en portugués)](teste/RESULTADO.md)**: compara tres rondas, con y sin juez, y explica qué queda sin comprobar.
- **[Programas que entregaron las IA](teste/saidas)**: reúne el código de las tres rondas para que puedas leerlo o volver a revisarlo.
- **[Lista de fuentes (en portugués)](FONTES.md)**: reúne los enlaces que respaldan las afirmaciones del kit para que puedas verificarlas por tu cuenta.

---

## Instalación técnica

- **Requisitos:** una suscripción a Codex o Claude Code. Para repetir nuestra prueba, necesitas Python 3 y Bash. No hay dependencias que instalar.
- **Descargar:** `git clone https://github.com/inematds/gpt-ada.git`
- **Repetir la prueba:** copia `teste/projeto/` a una carpeta nueva, abre la IA en esa carpeta, pega el contenido de `teste/pedido-com-juiz.txt` y, al final, ejecuta `bash teste/confere.sh <carpeta>`.
- **Resultado inicial:** `python3 teste/projeto/juiz.py` muestra 0 de 49 porque el programa todavía no existe.
- **Archivos:** `kit/` contiene las fichas; `teste/` contiene la especificación, el juez, los casos, las instrucciones y el resultado; `guia/` contiene la página.

## El proceso, de principio a fin

| Paso | Qué sucede | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Verificar los hechos y actualizar las fichas y el archivo `FONTES.md` | — | 🧠 sesión con Nei |
| 2 | Probar la instrucción en carpetas nuevas | `claude -p "$(cat teste/pedido-com-juiz.txt)"` o `codex exec` con la misma instrucción | 🤖 `claude -p` / `codex exec` |
| 3 | Verificar el resultado con los casos reservados | `bash teste/confere.sh <carpeta>` | ⚙️ script |
| 4 | Preparar la guía en los tres idiomas | `novo-guia.py gpt-ada --monta` y `--idiomas` (skill projetos-landing-guia) | ⚙️ script + 🤖 traductor |
| 5 | Verificar que cumpla el estándar y hacer la revisión | `pronto-para-revisar.py gpt-ada` y un revisor independiente | ⚙️ script + 🤖 revisor |
| 6 | Publicar | `git push` (GitHub Pages publica automáticamente) | 🤖 sesión |
| 7 | Agregar los videos a la página | temporizador de `guia-videos` | ⚙️ temporizador |

## Fuentes y licencia

Todas las fuentes están en [FONTES.md](FONTES.md) (en portugués). Para armar el proyecto desde cero, consulta [PLAYBOOK.md](PLAYBOOK.md) (en portugués). Licencia [MIT](LICENSE). Proyecto independiente, sin vínculos con OpenAI ni Anthropic.

Consulta también [GPT-6.2 rinde más](https://github.com/inematds/gpt62-rende-mais) para ver consejos sobre los modelos públicos de OpenAI.
