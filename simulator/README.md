# Simulador de Negocios

Un simulador de negocios en terminal diseñado para presentaciones educativas sobre logistica, ciencia de datos e IA.

## Requisitos

- Python 3.12+
- Rich
- Typer
- Pydantic

## Instalacion

```bash
pip3 install rich typer pydantic --break-system-packages
```

## Como Jugar

```bash
cd /home/fasedaff/ies/simulator
python3 simulator.py
```

O con nombre de empresa personalizado:

```bash
python3 simulator.py --business "Tu Empresa Aqui"
```

## Estructura del Juego

El juego consiste en 8 eventos que ponen a prueba tu capacidad de gestion:

1. **Festival Regional** - Pronosticos de demanda
2. **Huelga de Proveedores** - Dependencia de proveedores
3. **Falla de Equipo Critico** - Resiliencia operativa
4. **Oportunidad: Analisis de Demanda** - Valor de la informacion
5. **Cierre de Ruta Principal** - Cisne Negro
6. **Boom Turistico** - Incertidumbre de demanda
7. **Competidor Cierra** - Efectos de segundo orden
8. **Momento de Reflexion** - Integracion de sistemas

## Variables

- **Efectivo**: Recursos financieros
- **Inventario**: Stock disponible
- **Clientes**: Base de clientes
- **Satisfaccion**: Calidad del servicio
- **Riesgo**: Vulnerabilidad del negocio

Todas las variables estan normalizadas (0-100).

## Objetivo

No hay forma de "ganar". El objetivo es aprender sobre:

- Logistica: inventario, cadena de suministro, demanda, resiliencia
- Ciencia de Datos: variables, informacion faltante, incertidumbre
- IA: el contexto importa, las preguntas importan

Al final recibiras un puntaje de **Salud del Negocio** (0-100).

## Flujo de Presentacion

1. Presentador muestra evento
2. Audiencia discute (20 segundos)
3. Votacion (10 segundos)
4. Presentador elige opcion
5. Se muestra resultado con cambios en variables
6. Momento IA (preguntas, no respuestas)
7. Leccion oculta revelada
8. Siguiente evento

Cada ronda toma ~45 segundos.

## Personalizacion

Puedes editar los eventos en `data/events.json`. Cada evento tiene:

- `title`: Titulo del evento
- `description`: Descripcion corta
- `category`: demand, supply, operations, black_swan, ai_opportunity
- `options`: 2-3 opciones con efectos sobre las variables
- `hidden_lesson`: Leccion educativa
- `ai_questions`: Preguntas que la IA haria

## Autor

Creado para presentaciones educativas sobre logistica, ciencia de datos e IA.
