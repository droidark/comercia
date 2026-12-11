# Registro de contexto

Cada archivo de esta carpeta es una actualización del proyecto, numerada en orden (`NNNN-titulo-corto.md`). Leídos en orden, reconstruyen todo el contexto: qué se pidió, qué se decidió y qué falta. La última entrada incluye un prompt para continuar en una sesión nueva.

## Reglas

- Una entrada por actualización. El número es el siguiente libre, con 4 dígitos.
- Para saber cuál es el siguiente libre, revisa los números de `main` **y** los de las entradas en PR abiertos (`gh pr list --state open` y los archivos `docs/context/` de cada PR). Un número pedido por un PR abierto ya no está libre.
- Si al fusionar un PR su número ya existe en `main`, se renumera su entrada antes de fusionarlo (mientras no esté fusionada, su autor puede cambiarla). Si ya quedó un número repetido en `main`, no se renombra: una entrada nueva lo explica, como la 0012.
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
