# Ejercicio

## Contexto

La biblioteca digital va a lanzar una colección especial de repaso. La salida
incluye secciones, subsecciones y recursos con tiempos estimados de lectura. El
proceso de lanzamiento debe seguir este flujo:

1. validar que la colección tenga contenido,
2. mostrar la estructura completa,
3. registrar la colección en el catálogo,
4. guardar el evento de lanzamiento,
5. avisar a los lectores suscritos.

El sistema ya cuenta con correo institucional, pero la mensajería por WhatsApp
depende de un servicio legacy con una interfaz distinta. La solución debe
mantener una arquitectura clara y consistente con los patrones trabajados.

## Objetivo

Completa `biblioteca_digital_base.py` para integrar:

- `Interfaz`
- `Factory`
- `Adapter`
- `Facade`
- `Composite`
- `Observer`

## Restricciones

- No cambies los nombres de las clases ni las firmas existentes.
- Resuelve el árbol de contenido de forma recursiva.
- Evita duplicar observadores.
- Si la colección no tiene recursos, el lanzamiento debe fallar con `ValueError`.

## Checkpoints sugeridos

### Checkpoint 1: Adapter

- Implementa `WhatsAppAdapter.enviar()`.

### Checkpoint 2: Factory

- Implementa `FabricaCanales.crear_canal()`.

### Checkpoint 3: Observer

- Implementa `SeccionColeccion.agregar_observador()`.
- Implementa `SeccionColeccion.remover_observador()`.
- Implementa `SeccionColeccion.notificar()`.

### Checkpoint 4: Composite

- Implementa `SeccionColeccion.contar_elementos()`.
- Implementa `SeccionColeccion.calcular_tiempo_lectura()`.

### Checkpoint 5: Facade

- Implementa `LanzamientoColeccionFacade.lanzar()`.

## Entrega esperada

Al ejecutar el programa, se debe observar un flujo completo de lanzamiento con:

1. impresión de la estructura jerárquica,
2. conteo total de recursos,
3. suma total de minutos de lectura,
4. registro en catálogo,
5. guardado del evento,
6. notificación final a los lectores activos.
