# Especificación Técnica: Proyecto "El Boletín" (MVP Demo)

## 1. Introducción
**El Boletín** es una plataforma descentralizada de información de mercado minorista. Esta especificación técnica define los requerimientos para construir una Prueba de Concepto (PoC) que utiliza **LangGraph** para la orquestación de diálogos y **Pyro** para el modelado probabilístico de precios.

---

## 2. Capa de Presentación

Esta capa gestiona la interfaz con el usuario final a través de un flujo conversacional estructurado.

### 2.1 Subcapa: Canales
* **Línea de Comandos (CLI):** Interfaz principal para la demo. Debe emular la recepción de mensajes de texto.
* **Componente Chatbot (LangGraph):**
    * **Estado (State):** El objeto de estado debe mantener el `user_id_hash`, la `fase` actual (Reporte/Consulta) y los datos recolectados temporalmente.
    * **Flujo de Trabajo:**
        1.  **Nodo de Bienvenida:** Saludo y bifurcación: `[1] Reportar Datos` o `[2] Ver Boletín`.
        2.  **Nodo Explorador (Reporte):** Preguntas secuenciales: *Lugar -> Producto -> Precio -> Calidad*.
        3.  **Nodo Consumidor (Consulta):** Despliegue de imágenes estáticas (cuadrantes) y solicitud de feedback.
        4.  **Persistencia:** Al finalizar el reporte, los datos se guardan en el repositorio `raw_reports` en memoria.

---

## 3. Capa de Digestión de Datos

Esta capa procesa la información bruta y actualiza el estado económico del sistema. Se ejecuta bajo demanda por el usuario `root`.

### 3.1 Componente: Boletín Builder (Modelado Bayesiano)
Utiliza **Pyro** para transformar reportes ruidosos en una estimación de precio confiable.

* **Modelo:**
    * **Prior:** $P(\mu)$ distribuida como $	ext{Normal}(	ext{media\_historica}, \sigma)$.
    * **Likelihood:** $P(	ext{reporte} | \mu)$ influenciada por la calidad reportada y la reputación del usuario.
    * **Inferencia:** Aplicar Inferencia Variacional Estocástica (SVI) para obtener la distribución *posterior* del precio por producto/zona.

### 3.2 Componente: Boletín Curator
* **Entrada:** Reportes de corrección (feedback) recolectados por el chatbot.
* **Acción:** Ajusta los parámetros de confianza de los cuadrantes y actualiza el vector de reputación de los exploradores originales.

### 3.3 Componente: Rewards Distributor
Calcula la compensación basada en el **Aporte Marginal**.
* **Mecánica:** Los usuarios reciben tokens si su reporte redujo significativamente la varianza de la creencia del sistema (Incentivo por información veraz).

---

## 4. Repositorio de Datos (In-Memory Fixtures)

Para la demo, se inicializarán las siguientes estructuras de datos:

| Campo | Ejemplo de Registro 1 | Ejemplo de Registro 2 |
| :--- | :--- | :--- |
| **User ID Hash** | `sha256(user123)` | `sha256(user456)` |
| **Producto** | Papa Sabanera | Huevos AA (30 und) |
| **Lugar** | Corabastos | Plaza Paloquemao |
| **Precio** | $3.500 | $16.800 |
| **Calidad** | 4 | 5 |
| **Fecha** | 2026-05-07 | 2026-05-07 |

**Estado de Tokens Inicial:** Cada usuario nuevo recibe **50 tokens** de cortesía.

---

## 5. Requerimientos de Ejecución
* **Lenguaje:** Python 3.10+
* **Librerías Críticas:** `langgraph`, `pyro-ppl`, `pandas` (para manejo de fixtures), `hashlib`.
* **Ejecución Root:** Comandos CLI específicos para disparar el "Builder" y el "Distributor" manualmente.

---

## 6. Referencias Bibliográficas
1.  **Gelman, A.** (2013). *Bayesian Data Analysis*. CRC Press.
2.  **Chase, M., & Zick, Y.** (2021). *Shapley Values in Information Markets*.
3.  **Bingham, E., et al.** (2019). *Pyro: Deep Universal Probabilistic Programming*. Journal of Machine Learning Research.
