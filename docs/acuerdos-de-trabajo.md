# Acuerdos de trabajo — RutaSur Tracking (RTS)
## 1. Workflow del tablero

| Estado | Qué significa | Quién mueve la tarjeta y cuándo |
|---|---|---|
| To Do | Tareas que todavía no se han empezado a trabajar. | El líder del equipo la coloca aquí cuando la tarea ya está lista para trabajar por el equipo.|
| In Progress | Tareas en las que alguien del equipo está trabajando activamente en este momento. | Un miembro del equipo la mueve desde 'To Do' apenas empieza a trabajar en ella. |
| Done | Tareas completamente terminadas, revisadas y funcionando. | Un miembro del equipo la mueve desde 'In Progress' cuando el código ya fue probado y aprobado. |



Automatizaciones activas:
- `RTS – Bug entra priorizado`: Cuando un tarjeta de tipo bug es creada, la prioridad se establece como 'High' y el label se le agrega el label 'reportado-cliente'
- `RTS – Tomar historia`: Cuando una tarjeta de tipo historia cambia de estado a 'In progress', se asigna la tarjeta al usuario que la movio.
- `RTS – PR fusionado → Done`: Cuando un pull request de una tarjeta es fusionado, el estado de la historia no es 'Done' y si la tarjeta no tiene otro pull request abierto, cambia de estado a 'Done'. Después agrega un log con el mensaje 'Fusionado: {{key-de-la-tarjeta}}'

## 2. Definition of Done
Una historia está en Done solo cuando:
- Cuando cumple los criterios de aceptación
- Paso las pruebas sin errores

Qué parte la comprueba GitHub o Jira por mí: GitHub comprueba automáticamente que el código no rompa el proyecto mediante CI, exige que haya al menos una aprobación antes de fusionar cambios y verifica que no haya conflictos.

Si una historia no cumple la DoD: No se mueve a estado 'Done', se queda en 'In Progress' hasta que cumpla con la definición de DoD.

## 3. Convenciones de nombres
- Rama: {{key-de-la-tarjeta}}-{{nombre-de-la-tarjeta}} · Commit: {{key-de-la-tarjeta}} {{resumen del cambio}} · Título del PR: {{key-de-la-tarjeta}}-{{nombre-de-la-tarjeta}}
- Smart commits: <cuándo y cómo, o por qué no se usan>

## 4. Backlog
- Quién lo mantiene y lo prioriza: Scrum Master (líder del equipo)
- Cómo se escribe una historia: Se utiliza formato Gherkin.
- Qué se estima y con qué escala: Se estima el esfuerzo con la escala de Fibonacci.

## 5. Lectura de las métricas del Sprint 1
- Velocity: En el RTS Sprint 1 se comprometieron 9 puntos de historia y se completaron 4 puntos. Qué significa: El equipo entregó alrededor del 44% de lo planeado, por lo que hubo una sobreestimación inicial o bloqueos; esta cifra real (4 puntos) es la referencia más confiable para no sobrecargar el próximo sprint.
- Burndown: La línea roja se mantuvo completamente plana en 9 puntos desde el inicio (14/15 de diciembre) y cayó de golpe el 23 de diciembre a 5 puntos, justo minutos antes de cerrar el sprint antes de tiempo. Qué muestra la forma: La línea plana seguida de una caída brusca en el mismo día refleja que el trabajo no se fue moviendo gradualmente en el tablero y que el sprint terminó por encima de la línea ideal, dejando más de la mitad de los puntos sin completar.
- Lead time y cycle time: El Cycle time promedio es de 3,6 días (con una desviación estándar de 2,7 días) para las tres tarjetas completadas: RTS-12 (1 min), RTS-6 (4d 11h 33m) y RTS-2 (6d 10h 46m). El Lead time no se muestra en estas capturas porque el Control Chart de Jira solo mide el tiempo desde que la tarjeta entra en In Progress hasta Done, sin incluir el tiempo previo en To Do o el Backlog. Qué dicen: La alta desviación estándar (2,7 días) refleja poca predictibilidad en los tiempos de entrega: RTS-12 (1 min) distorsiona el promedio hacia abajo por haberse cerrado casi de inmediato sin reflejar trabajo real, mientras que RTS-6 y RTS-2 tardaron entre 4,5 y 6,5 días en flujo.
- Conclusión accionable para el Sprint 2: Limitar el compromiso inicial a 4 puntos de historia, dividir cualquier historia grande como RTS-4 (5 puntos) en tareas más pequeñas y actualizar el estado de las tarjetas en Jira en el momento real en que se trabajan para evitar caídas bruscas en el último día y datos distorsionados como el Cycle time de 1 min en RTS-12.
- Límite de esta lectura: Al ser apenas el Sprint 1, los datos no representan todavía un promedio estable del equipo. Estas cifras sirven como punto de partida inicial.