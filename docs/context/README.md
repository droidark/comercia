# Registro de contexto

Cada archivo de esta carpeta es una actualización del proyecto, numerada en orden (`NNNN-titulo-corto.md`). Leídos en orden, reconstruyen todo el contexto: qué se pidió, qué se decidió y qué falta. La última entrada incluye un prompt para continuar en una sesión nueva.

## Reglas

- Una entrada por actualización. El número es el siguiente al último existente, con 4 dígitos.
- Las entradas no se editan después de escritas; las correcciones van en una entrada nueva.
- La petición del usuario se copia tal como la escribió.

## Plantilla

```markdown
# NNNN · Título corto

- **Fecha:** AAAA-MM-DD
- **Autor de la petición:** nombre
- **Entrada anterior:** NNNN-titulo.md

## Petición

> Texto del usuario, tal cual.

## Decisiones

- Qué quedó decidido (y qué quedó como hipótesis).

## Cambios

- Archivos o documentos modificados y qué cambió.

## Pendientes

- [ ] Lo que falta, con dueño si aplica.

## Prompt de continuación

Texto listo para pegar en una sesión nueva que retome desde este punto.
```
