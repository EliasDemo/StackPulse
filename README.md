# 📊 StackPulse
## Developer Trends Analytics Platform  
### Focus On Analytics With StackOverflow Data

<p align="center">
  <b>Plataforma de ingeniería de datos y analítica para estudiar tendencias tecnológicas usando datos públicos de Stack Overflow.</b>
</p>

<p align="center">
  <img src="docs/screenshots/banner_stackpulse.png" alt="StackPulse Banner" width="900">
</p>

> **Estado del proyecto:** versión local funcional.  
> **Fuente principal:** Stack Overflow Public Dataset en BigQuery.  
> **Arquitectura:** BigQuery → Python Pipelines → Raw Layer → Processed Layer → PostgreSQL → FastAPI → Streamlit Dashboard.  
> **Propósito:** construir una plataforma analítica no estática, capaz de ejecutar pipelines, validar datos, exponer API, visualizar métricas e interpretar resultados.

---

# Índice

1. [Resumen ejecutivo](#1-resumen-ejecutivo)  
2. [Presentación del proyecto](#2-presentación-del-proyecto)  
3. [¿Para qué sirve StackPulse?](#3-para-qué-sirve-stackpulse)  
4. [¿Por qué se desarrolló este proyecto?](#4-por-qué-se-desarrolló-este-proyecto)  
5. [¿Qué problema resuelve?](#5-qué-problema-resuelve)  
6. [¿Qué hace el sistema?](#6-qué-hace-el-sistema)  
7. [Alcance actual de la versión](#7-alcance-actual-de-la-versión)  
8. [Tecnologías utilizadas](#8-tecnologías-utilizadas)  
9. [Arquitectura general](#9-arquitectura-general)  
10. [Flujo de datos](#10-flujo-de-datos)  
11. [Pipelines implementados](#11-pipelines-implementados)  
12. [Dashboard del sistema](#12-dashboard-del-sistema)  
13. [Manual de usuario](#13-manual-de-usuario)  
14. [Manual técnico](#14-manual-técnico)  
15. [API FastAPI](#15-api-fastapi)  
16. [Base de datos](#16-base-de-datos)  
17. [Calidad de datos](#17-calidad-de-datos)  
18. [Analytics Insights](#18-analytics-insights)  
19. [Estructura del proyecto](#19-estructura-del-proyecto)  
20. [Variables de entorno](#20-variables-de-entorno)  
21. [Instalación y ejecución paso a paso](#21-instalación-y-ejecución-paso-a-paso)  
22. [Comandos útiles](#22-comandos-útiles)  
23. [Capturas y diagramas](#23-capturas-y-diagramas)  
24. [Valor para portafolio](#24-valor-para-portafolio)  
25. [Roadmap futuro](#25-roadmap-futuro)  
26. [Estado actual](#26-estado-actual)  
27. [Conclusión](#27-conclusión)

---

# 1. Resumen ejecutivo

**StackPulse** es una plataforma local de ingeniería de datos y analítica que permite estudiar tendencias de tecnologías, lenguajes de programación, frameworks y herramientas a partir de datos públicos de Stack Overflow.

El proyecto parte de la idea **“Focus On Analytics With StackOverflow Data”**, pero la desarrolla de una manera más completa. En lugar de limitarse a un dashboard estático, StackPulse implementa una arquitectura completa con extracción de datos, transformación, carga a base de datos, validación de calidad, API backend y visualización interactiva.

El sistema permite ejecutar pipelines, revisar su estado, validar la calidad de los datos, comparar tecnologías, analizar métricas de preguntas por año y generar conclusiones automáticas.

En términos prácticos, StackPulse funciona como un **centro de control analítico** para observar el ciclo completo de vida de los datos, desde BigQuery hasta el dashboard final.

---

# 2. Presentación del proyecto

StackPulse es un proyecto de tipo **Data Engineering + Data Analytics + Backend + Dashboard**. Está diseñado para demostrar cómo una idea de análisis con datos públicos puede convertirse en una plataforma funcional y escalable.

El sistema trabaja con datos de Stack Overflow disponibles en BigQuery. A partir de esos datos, construye dos líneas principales de análisis:

1. **Análisis de tags tecnológicos.**  
   Permite conocer qué tecnologías concentran mayor cantidad de preguntas en Stack Overflow.

2. **Análisis de métricas de preguntas.**  
   Permite estudiar volumen de preguntas, tasa de respuesta, tasa de respuesta aceptada, vistas promedio, score promedio y preguntas sin responder, agrupadas por año y tecnología.

El proyecto está construido para crecer. En el futuro puede incorporar nuevas fuentes como GitHub, PyPI, npm o datos del mercado laboral.

---

# 3. ¿Para qué sirve StackPulse?

StackPulse sirve para analizar señales técnicas del ecosistema de desarrollo de software.

Permite responder preguntas como:

- ¿Qué tecnologías tienen mayor volumen de preguntas?
- ¿Qué tecnologías tienen menor tasa de respuesta?
- ¿Qué tecnologías tienen más preguntas sin responder?
- ¿Qué tecnologías reciben más vistas promedio?
- ¿Qué tecnologías parecen más difíciles o menos resueltas?
- ¿Cómo evoluciona el volumen de preguntas por año?
- ¿Qué tan saludable está el pipeline de datos?
- ¿Los datos cargados cumplen reglas de calidad?
- ¿Qué fuentes de datos están activas?
- ¿Qué fuentes pueden integrarse en futuras versiones?

El valor principal del sistema está en que no solo muestra datos, sino que también permite operar, validar e interpretar el proceso completo.

---

# 4. ¿Por qué se desarrolló este proyecto?

El proyecto se desarrolló para convertir una idea de análisis en una solución más cercana a un producto real de datos.

Muchos proyectos de portafolio se quedan en una sola notebook o en un dashboard final. StackPulse busca ir más allá, mostrando una arquitectura completa:

- Fuente de datos pública.
- Pipelines de extracción.
- Separación entre capa raw y capa processed.
- Almacenamiento en PostgreSQL.
- Backend API.
- Dashboard multipágina.
- Validación de calidad.
- Configuración persistente.
- Interpretación automática de insights.

Por eso, el proyecto sirve como evidencia práctica de habilidades aplicadas en ingeniería de datos, backend, bases de datos, visualización y análisis.

---

# 5. ¿Qué problema resuelve?

El ecosistema tecnológico cambia constantemente. Nuevos lenguajes, frameworks y herramientas aparecen, crecen o pierden relevancia. Stack Overflow refleja parte de ese comportamiento porque contiene millones de preguntas técnicas realizadas por desarrolladores.

Sin embargo, consultar esos datos directamente en BigQuery no es cómodo para un usuario final. StackPulse resuelve ese problema creando una plataforma que:

- Extrae los datos relevantes.
- Los transforma en datasets limpios.
- Los almacena en una base de datos local.
- Los expone mediante una API.
- Los muestra en un dashboard entendible.
- Genera conclusiones automáticas.

Así, el usuario no necesita trabajar directamente con consultas complejas para obtener información útil.

---

# 6. ¿Qué hace el sistema?

StackPulse realiza las siguientes acciones:

1. Se conecta a Google Cloud y BigQuery.
2. Consulta datasets públicos de Stack Overflow.
3. Extrae datos de tags y preguntas.
4. Guarda archivos raw en formato CSV.
5. Limpia y transforma los datos.
6. Guarda archivos processed en formato CSV.
7. Carga los datos limpios en PostgreSQL.
8. Registra cada ejecución de pipeline.
9. Ejecuta reglas de calidad de datos.
10. Expone datos mediante FastAPI.
11. Consume la API desde Streamlit.
12. Presenta gráficos, tablas, métricas e insights.
13. Permite cambiar configuraciones operativas.
14. Muestra estado del sistema y roadmap de fuentes futuras.

---

# 7. Alcance actual de la versión

## 7.1 Componentes implementados

| Componente | Estado |
|---|---|
| Proyecto local en `D:\StackPulse` | Implementado |
| Entorno virtual Python 3.11 | Implementado |
| Google Cloud CLI | Implementado |
| BigQuery API | Implementado |
| PostgreSQL con Docker | Implementado |
| Adminer | Implementado |
| Pipeline de tags | Implementado |
| Pipeline de question metrics | Implementado |
| Raw layer | Implementado |
| Processed layer | Implementado |
| Carga a PostgreSQL | Implementado |
| FastAPI backend | Implementado |
| Streamlit dashboard | Implementado |
| Data Quality de tags | Implementado |
| Data Quality de question metrics | Implementado |
| Multi-pipeline monitor | Implementado |
| Technology Trends | Implementado |
| Technology Comparator | Implementado |
| Configuration | Implementado |
| Analytics Insights | Implementado |
| Question Metrics | Implementado |

## 7.2 Componentes pendientes

| Componente | Estado |
|---|---|
| Airflow | Pendiente |
| dbt | Pendiente |
| Dockerizar FastAPI | Pendiente |
| Dockerizar Streamlit | Pendiente |
| GitHub como segunda fuente | Pendiente |
| PyPI y npm | Pendiente |
| Datos de mercado laboral | Pendiente |
| Diagramas en imagen final | Pendiente |
| Diagrama de base de datos | Pendiente |
| Deploy en nube | Pendiente |

---

# 8. Tecnologías utilizadas

| Capa | Tecnología | Uso |
|---|---|---|
| Fuente de datos | BigQuery Public Dataset | Datos de Stack Overflow |
| Lenguaje | Python 3.11 | Desarrollo principal |
| Procesamiento | pandas | Limpieza y transformación |
| Base de datos | PostgreSQL | Almacenamiento analítico |
| Backend | FastAPI | API de control y consulta |
| Dashboard | Streamlit | Interfaz visual |
| Visualización | Plotly | Gráficos interactivos |
| Contenedores | Docker Compose | PostgreSQL y Adminer |
| Autenticación Cloud | Google Cloud ADC | Acceso local a BigQuery |
| Control de versiones | Git | Versionado del proyecto |
| Configuración | `.env` | Variables del entorno |

---

# 9. Arquitectura general

La arquitectura de StackPulse está pensada por capas.

```text
BigQuery Public Dataset
        ↓
Python Extractors
        ↓
Raw CSV Layer
        ↓
Transform Layer
        ↓
Processed CSV Layer
        ↓
PostgreSQL Database
        ↓
FastAPI Control Layer
        ↓
Streamlit Dashboard
```

## 9.1 Diagrama de arquitectura

```mermaid
flowchart TD
    A[BigQuery Public Dataset] --> B[Python Extractors]
    B --> C[Raw CSV Layer]
    C --> D[Transform Layer]
    D --> E[Processed CSV Layer]
    E --> F[PostgreSQL Database]
    F --> G[FastAPI Backend]
    G --> H[Streamlit Dashboard]
```

## 9.2 Imagen futura del diagrama

Cuando se diseñen los diagramas en imagen, se colocarán aquí:

```markdown
![StackPulse Architecture](docs/screenshots/architecture.png)
```

---

# 10. Flujo de datos

El flujo de datos está dividido en etapas.

## 10.1 Extracción

Los extractores consultan BigQuery usando Python.

Fuentes actuales:

```text
bigquery-public-data.stackoverflow.tags
bigquery-public-data.stackoverflow.posts_questions
```

## 10.2 Capa raw

La capa raw guarda los datos extraídos sin aplicar una limpieza fuerte.

Archivos:

```text
data/raw/stackoverflow_tags.csv
data/raw/stackoverflow_question_metrics.csv
```

## 10.3 Capa processed

La capa processed guarda los datos limpios y listos para análisis.

Archivos:

```text
data/processed/stackoverflow_tags_clean.csv
data/processed/stackoverflow_question_metrics_clean.csv
```

## 10.4 Carga a PostgreSQL

Tablas analíticas:

```text
stackoverflow_tags
stackoverflow_question_metrics
```

## 10.5 API

FastAPI consulta PostgreSQL y expone endpoints.

## 10.6 Dashboard

Streamlit consume FastAPI y muestra módulos visuales.

---

# 11. Pipelines implementados

## 11.1 Stack Overflow Tags Pipeline

Este pipeline extrae y procesa la información de tags.

### Archivos principales

```text
pipelines/extract/extract_stackoverflow_tags.py
pipelines/transform/transform_stackoverflow_tags.py
pipelines/load/load_tags_to_postgres.py
pipelines/run_stackoverflow_tags_pipeline.py
```

### Flujo

```text
BigQuery: stackoverflow.tags
        ↓
data/raw/stackoverflow_tags.csv
        ↓
data/processed/stackoverflow_tags_clean.csv
        ↓
PostgreSQL: stackoverflow_tags
```

### Ejecución manual

```powershell
python pipelines\run_stackoverflow_tags_pipeline.py
```

## 11.2 Question Metrics Pipeline

Este pipeline extrae métricas de preguntas por año y tecnología.

### Archivos principales

```text
pipelines/extract/extract_question_metrics.py
pipelines/transform/transform_question_metrics.py
pipelines/load/load_question_metrics_to_postgres.py
pipelines/run_question_metrics_pipeline.py
```

### Flujo

```text
BigQuery: stackoverflow.posts_questions
        ↓
data/raw/stackoverflow_question_metrics.csv
        ↓
data/processed/stackoverflow_question_metrics_clean.csv
        ↓
PostgreSQL: stackoverflow_question_metrics
```

### Ejecución manual

```powershell
python pipelines\run_question_metrics_pipeline.py
```

## 11.3 Diagrama de pipelines

```mermaid
flowchart TD
    A1[Stack Overflow Tags] --> B1[Extract Tags]
    B1 --> C1[Raw Tags CSV]
    C1 --> D1[Transform Tags]
    D1 --> E1[Processed Tags CSV]
    E1 --> F1[PostgreSQL: stackoverflow_tags]

    A2[Stack Overflow Questions] --> B2[Extract Question Metrics]
    B2 --> C2[Raw Question Metrics CSV]
    C2 --> D2[Transform Question Metrics]
    D2 --> E2[Processed Question Metrics CSV]
    E2 --> F2[PostgreSQL: stackoverflow_question_metrics]
```

Imagen futura:

```markdown
![Pipeline Architecture](docs/screenshots/pipeline_architecture.png)
```

---

# 12. Dashboard del sistema

El dashboard está construido con Streamlit y funciona como una interfaz multipágina.

## 12.1 Home

Muestra el resumen general del sistema.

Incluye:

- Pipeline status.
- Quality status.
- Tags loaded.
- Pipeline runs.
- Last records processed.
- Top tag.
- Top tag questions.
- Arquitectura actual.

Captura futura:

```markdown
![Home](docs/screenshots/home.png)
```

## 12.2 Pipeline Monitor

Funciona como centro de control de pipelines.

Permite:

- Ejecutar tags pipeline.
- Ejecutar question metrics pipeline.
- Revisar archivos raw.
- Revisar archivos processed.
- Revisar registros cargados.
- Revisar historial de ejecuciones.

Captura futura:

```markdown
![Pipeline Monitor](docs/screenshots/pipeline_monitor.png)
```

## 12.3 Data Sources

Muestra fuentes actuales y futuras.

Fuente activa:

```text
Stack Overflow Public BigQuery Dataset
```

Fuentes futuras:

- GitHub.
- PyPI.
- npm.
- Job Market.

Captura futura:

```markdown
![Data Sources](docs/screenshots/data_sources.png)
```

## 12.4 Data Quality

Valida la confiabilidad de los datos.

Tiene dos pestañas:

- Stack Overflow Tags.
- Question Metrics.

Captura futura:

```markdown
![Data Quality](docs/screenshots/data_quality.png)
```

## 12.5 Technology Trends

Muestra ranking de tecnologías por volumen de preguntas.

Captura futura:

```markdown
![Technology Trends](docs/screenshots/technology_trends.png)
```

## 12.6 Technology Comparator

Compara tecnologías seleccionadas por el usuario.

Captura futura:

```markdown
![Technology Comparator](docs/screenshots/technology_comparator.png)
```

## 12.7 Configuration

Permite modificar configuraciones operativas.

Captura futura:

```markdown
![Configuration](docs/screenshots/configuration.png)
```

## 12.8 Analytics Insights

Genera conclusiones automáticas.

Captura futura:

```markdown
![Analytics Insights](docs/screenshots/analytics_insights.png)
```

## 12.9 Question Metrics

Analiza métricas de preguntas por año y tecnología.

Captura futura:

```markdown
![Question Metrics](docs/screenshots/question_metrics.png)
```

---

# 13. Manual de usuario

## 13.1 Requisitos previos

El usuario debe tener instalado:

| Herramienta | Uso |
|---|---|
| Python 3.11 | Ejecutar la aplicación |
| Git | Control de versiones |
| Docker Desktop | PostgreSQL y Adminer |
| Google Cloud CLI | Autenticación BigQuery |
| Visual Studio Code | Edición del código |
| Navegador web | Uso de API y dashboard |

## 13.2 Abrir el proyecto

```powershell
D:
cd StackPulse
```

## 13.3 Activar entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

Debe aparecer:

```text
(.venv) PS D:\StackPulse>
```

## 13.4 Levantar PostgreSQL

```powershell
docker compose up -d
```

Verificar:

```powershell
docker ps
```

Contenedores esperados:

```text
stackpulse_postgres
stackpulse_adminer
```

## 13.5 Entrar a Adminer

URL:

```text
http://localhost:8081
```

Credenciales:

| Campo | Valor |
|---|---|
| System | PostgreSQL |
| Server | postgres |
| Username | stackpulse_user |
| Password | stackpulse_password |
| Database | stackpulse |

## 13.6 Levantar FastAPI

```powershell
uvicorn app.backend.main:app --reload
```

URL:

```text
http://127.0.0.1:8000
```

Docs:

```text
http://127.0.0.1:8000/docs
```

## 13.7 Levantar Streamlit

En otra terminal:

```powershell
D:
cd StackPulse
.\.venv\Scripts\Activate.ps1
streamlit run app\dashboard\Home.py
```

URL:

```text
http://localhost:8501
```

## 13.8 Orden correcto de ejecución

```text
1. Docker
2. FastAPI
3. Streamlit
```

Si Streamlit muestra error de conexión con la API, normalmente significa que FastAPI no está levantado.

---

# 14. Manual técnico

## 14.1 Backend

Archivo principal:

```text
app/backend/main.py
```

Routers:

```text
app/backend/routers/analytics.py
app/backend/routers/pipeline.py
app/backend/routers/quality.py
app/backend/routers/sources.py
app/backend/routers/settings.py
app/backend/routers/insights.py
app/backend/routers/question_metrics.py
```

## 14.2 Dashboard

Archivo principal:

```text
app/dashboard/Home.py
```

Páginas:

```text
app/dashboard/pages/1_Pipeline_Monitor.py
app/dashboard/pages/2_Data_Sources.py
app/dashboard/pages/3_Data_Quality.py
app/dashboard/pages/4_Technology_Trends.py
app/dashboard/pages/5_Technology_Comparator.py
app/dashboard/pages/6_Configuration.py
app/dashboard/pages/7_Analytics_Insights.py
app/dashboard/pages/8_Question_Metrics.py
```

## 14.3 Módulos comunes

```text
app/common/config.py
app/common/database.py
app/common/api_client.py
app/common/analytics_queries.py
app/common/question_metrics_queries.py
app/common/data_quality.py
app/common/question_metrics_quality.py
app/common/data_sources.py
app/common/system_settings.py
app/common/insights.py
app/common/ui.py
```

---

# 15. API FastAPI

Base URL:

```text
http://127.0.0.1:8000
```

Docs:

```text
http://127.0.0.1:8000/docs
```

## 15.1 Endpoints generales

| Método | Endpoint | Descripción |
|---|---|---|
| GET | / | API root |
| GET | /health | Health check |

## 15.2 Analytics

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /analytics/summary | Resumen de tags |
| GET | /analytics/top-tags | Top tags |
| GET | /analytics/available-tags | Tags disponibles |
| GET | /analytics/compare | Comparar tags |

## 15.3 Pipeline

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /pipeline/status | Estado de pipeline |
| GET | /pipeline/history | Historial de pipelines |
| POST | /pipeline/run-tags | Ejecutar tags pipeline |
| POST | /pipeline/run-question-metrics | Ejecutar question metrics pipeline |

## 15.4 Quality

| Método | Endpoint | Descripción |
|---|---|---|
| POST | /quality/run | Calidad de tags |
| GET | /quality/history | Historial calidad tags |
| POST | /quality/question-metrics/run | Calidad question metrics |
| GET | /quality/question-metrics/history | Historial calidad question metrics |

## 15.5 Sources

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /sources/ | Fuentes |
| GET | /sources/stackoverflow/metrics | Métricas de fuente |

## 15.6 Settings

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /settings/ | Configuraciones |
| GET | /settings/{setting_key} | Obtener configuración |
| PUT | /settings/{setting_key} | Actualizar configuración |

## 15.7 Insights

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /insights/ | Insights |
| GET | /insights/summary | Resumen de insights |

## 15.8 Question Metrics

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /question-metrics/summary | Resumen |
| GET | /question-metrics/latest | Último año |
| GET | /question-metrics/by-year | Métricas por año |
| POST | /question-metrics/run | Ejecutar pipeline |

---

# 16. Base de datos

## 16.1 Tablas actuales

| Tabla | Descripción |
|---|---|
| stackoverflow_tags | Datos procesados de tags |
| stackoverflow_question_metrics | Métricas por año y tecnología |
| pipeline_runs | Historial de ejecuciones |
| data_quality_runs | Validaciones de tags |
| question_metrics_quality_runs | Validaciones de métricas |
| data_sources | Registro de fuentes |
| system_settings | Configuración operacional |

## 16.2 Diagrama de base de datos

El diagrama se incorporará más adelante como imagen.

```markdown
![Database Diagram](docs/screenshots/database_diagram.png)
```

Tablas consideradas para el futuro diagrama:

```text
stackoverflow_tags
stackoverflow_question_metrics
pipeline_runs
data_quality_runs
question_metrics_quality_runs
data_sources
system_settings
```

---

# 17. Calidad de datos

## 17.1 Reglas para tags

| Regla | Descripción |
|---|---|
| raw_file_exists | Existe archivo raw |
| processed_file_exists | Existe archivo processed |
| processed_file_not_empty | Archivo processed no vacío |
| required_columns_exist | Existen columnas requeridas |
| tag_name_not_null | Tag no nulo |
| count_not_null | Conteo no nulo |
| count_non_negative | Conteo no negativo |
| tag_name_unique | Tag único |
| processed_postgres_row_count_match | Filas processed coinciden con PostgreSQL |

## 17.2 Reglas para question metrics

| Regla | Descripción |
|---|---|
| raw_question_metrics_file_exists | Existe archivo raw |
| processed_question_metrics_file_exists | Existe archivo processed |
| processed_question_metrics_not_empty | Archivo processed no vacío |
| required_columns_exist | Existen columnas requeridas |
| year_not_null | Año no nulo |
| tag_name_not_null | Tag no nulo |
| year_tag_unique | Combinación año/tag única |
| questions_non_negative | Preguntas no negativas |
| answer_rate_between_0_and_100 | Answer rate entre 0 y 100 |
| accepted_answer_rate_between_0_and_100 | Accepted answer rate entre 0 y 100 |
| answered_plus_unanswered_equals_questions | Respondidas + no respondidas = total |
| processed_postgres_row_count_match | Filas processed coinciden con PostgreSQL |

---

# 18. Analytics Insights

El módulo de insights genera conclusiones automáticas a partir de los datos.

Actualmente identifica:

- Tecnología líder por volumen.
- Tecnología con menor tasa de respuesta.
- Tecnología con mayor tasa de respuesta.
- Tecnología con mayor cantidad de preguntas sin responder.
- Tecnología con más vistas promedio.
- Concentración del top 10.
- Salud del tags pipeline.
- Salud del question metrics pipeline.

Ejemplo de hallazgos:

```text
python leads the latest-year dataset with 202,689 questions.
android has the lowest answer rate at 50.71%.
pandas has the highest answer rate at 79.85%.
docker has the highest average views at 281.27.
```

---

# 19. Estructura del proyecto

```text
StackPulse/
│
├── app/
│   ├── backend/
│   ├── common/
│   └── dashboard/
│
├── pipelines/
│   ├── extract/
│   ├── transform/
│   ├── load/
│   ├── run_stackoverflow_tags_pipeline.py
│   └── run_question_metrics_pipeline.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── exports/
│
├── docs/
│   ├── architecture/
│   └── screenshots/
│
├── tests/
├── docker-compose.yml
├── requirements.txt
├── pyproject.toml
├── .env.example
└── README.md
```

---

# 20. Variables de entorno

Archivo `.env.example`:

```text
APP_NAME=StackPulse
APP_ENV=local

GCP_PROJECT_ID=stackpulse-franc-2026
BIGQUERY_PUBLIC_PROJECT=bigquery-public-data
BIGQUERY_STACKOVERFLOW_DATASET=stackoverflow

POSTGRES_HOST=localhost
POSTGRES_PORT=5433
POSTGRES_DB=stackpulse
POSTGRES_USER=stackpulse_user
POSTGRES_PASSWORD=stackpulse_password

AIRFLOW_BASE_URL=http://localhost:8080
AIRFLOW_USERNAME=admin
AIRFLOW_PASSWORD=admin

API_BASE_URL=http://127.0.0.1:8000
```

---

# 21. Instalación y ejecución paso a paso

## 21.1 Activar entorno

```powershell
D:
cd StackPulse
.\.venv\Scripts\Activate.ps1
```

## 21.2 Instalar dependencias

```powershell
pip install -r requirements.txt
```

## 21.3 Levantar base de datos

```powershell
docker compose up -d
```

## 21.4 Levantar API

```powershell
uvicorn app.backend.main:app --reload
```

## 21.5 Levantar dashboard

```powershell
streamlit run app\dashboard\Home.py
```

---

# 22. Comandos útiles

## Ver contenedores

```powershell
docker ps
```

## Detener contenedores

```powershell
docker compose down
```

## Ejecutar tags pipeline

```powershell
python pipelines\run_stackoverflow_tags_pipeline.py
```

## Ejecutar question metrics pipeline

```powershell
python pipelines\run_question_metrics_pipeline.py
```

## Probar PostgreSQL

```powershell
python tests\test_postgres_connection.py
```

## Probar BigQuery

```powershell
python tests\test_bigquery_connection.py
```

## Probar tags cargados

```powershell
python tests\test_postgres_tags.py
```

---

# 23. Capturas y diagramas

Las capturas deben guardarse en:

```text
docs/screenshots/
```

Lista recomendada:

| Archivo | Contenido |
|---|---|
| banner_stackpulse.png | Banner del proyecto |
| architecture.png | Diagrama de arquitectura |
| pipeline_architecture.png | Diagrama de pipelines |
| database_diagram.png | Diagrama de base de datos |
| home.png | Home |
| pipeline_monitor.png | Pipeline Monitor |
| data_sources.png | Data Sources |
| data_quality.png | Data Quality |
| technology_trends.png | Technology Trends |
| technology_comparator.png | Technology Comparator |
| configuration.png | Configuration |
| analytics_insights.png | Analytics Insights |
| question_metrics.png | Question Metrics |
| api_docs.png | FastAPI docs |

---

# 24. Valor para portafolio

StackPulse demuestra:

| Competencia | Evidencia |
|---|---|
| Python | Pipelines y procesamiento |
| SQL | Consultas analíticas |
| BigQuery | Extracción de datos públicos |
| PostgreSQL | Almacenamiento analítico |
| FastAPI | Backend modular |
| Streamlit | Dashboard multipágina |
| Plotly | Visualización interactiva |
| Docker | Base de datos reproducible |
| Data Quality | Validaciones reales |
| Data Engineering | Raw layer, processed layer y serving layer |
| Analytics | Métricas, comparaciones e insights |
| System Design | Arquitectura modular |

---

# 25. Roadmap futuro

## 25.1 V1 Final

- Agregar screenshots.
- Agregar diagramas en imagen.
- Agregar diagrama de base de datos.
- Preparar README final para GitHub.
- Mejorar presentación visual.

## 25.2 V2

- Agregar GitHub.
- Comparar Stack Overflow con repositorios.
- Analizar lenguajes por actividad open-source.

## 25.3 V3

- Agregar PyPI.
- Agregar npm.
- Analizar ecosistemas de paquetes.

## 25.4 V4

- Agregar datos laborales.
- Comparar comunidad técnica con demanda laboral.

## 25.5 V5

- Agregar Airflow.
- Agregar dbt.
- Dockerizar FastAPI.
- Dockerizar Streamlit.
- Agregar ejecución programada.

---

# 26. Estado actual

## Completado

- BigQuery conectado.
- PostgreSQL en Docker.
- FastAPI funcional.
- Streamlit funcional.
- Tags pipeline.
- Question metrics pipeline.
- Data Quality para tags.
- Data Quality para question metrics.
- Multi-pipeline monitor.
- Technology Trends.
- Technology Comparator.
- Configuration.
- Analytics Insights.
- Question Metrics.
- README estructurado.

## Pendiente

- Diagramas en imagen.
- Diagrama de base de datos.
- Capturas reales.
- Mejoras de despliegue.
- Airflow.
- dbt.
- GitHub como nueva fuente.

---

# 27. Conclusión

StackPulse transforma una idea de análisis con datos de Stack Overflow en una plataforma funcional de ingeniería de datos y analítica.

El sistema permite extraer, transformar, cargar, validar, consultar, visualizar e interpretar datos reales. Además, está diseñado para crecer hacia nuevas fuentes y nuevos módulos sin quedar limitado a un dashboard estático.

El resultado es una plataforma local completa, útil como proyecto de portafolio y como base para futuras versiones con orquestación, modelado avanzado y nuevas fuentes de datos.

