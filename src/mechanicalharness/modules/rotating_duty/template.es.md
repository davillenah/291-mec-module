# Introducción

Este documento presenta la potencia de @@MACHINES@@ equipos rotantes, bombas y ventiladores, en su punto de trabajo, y el motor de la lista declarada que los acciona.

# Datos de diseño

Cada equipo se declara con su caudal, la densidad del fluido y su altura (bombas) o presión total (ventiladores), con el rendimiento del equipo y su fuente (@@EFFICIENCY_SOURCES@@). El motor se elige con un margen de @@MARGIN@@ sobre la potencia al eje (@@MARGIN_SOURCE@@) entre las potencias @@RATINGS@@ kW (@@RATINGS_SOURCE@@).

# Metodología general de cálculo

La potencia hidráulica de una bomba y la de un ventilador son:

$$P_h = \rho\,g\,Q\,H \qquad P_h = Q\,\Delta p$$

La potencia al eje y la potencia requerida del motor son:

$$P_e = \frac{P_h}{\eta} \qquad P_r = k\,P_e$$

Donde:

- $\rho$: densidad del fluido, en kg/m³.
- $g$: aceleración normal de la gravedad, 9,80665 m/s².
- $Q$: caudal, en m³/s.
- $H$: altura manométrica de la bomba, en m de columna del fluido bombeado.
- $\Delta p$: presión total del ventilador, en Pa.
- $\eta$: rendimiento del equipo en su punto de trabajo.
- $k$: margen del motor.

Se adopta el menor motor de la lista cuya potencia no es menor que $P_r$.

# Desarrollo del cálculo

@@TABLE@@

# Resultados

La potencia instalada de los motores elegidos suma @@TOTAL_MOTOR@@ kW.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Potencia hidráulica de bombas y ventiladores, por definición.
- Rendimientos, margen y lista de motores declarados por el proyecto, con su fuente.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son los equipos con su tipo, servicio, caudal, densidad del fluido, altura o presión y rendimiento, el margen del motor y la lista de potencias de motores.
