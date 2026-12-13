# Fallos de conexión a una dependencia

Úsala cuando una aplicación no arranque, varios componentes fallen a la vez o el log muestre rechazo, timeout o error de autenticación contra una base de datos u otro servicio.

1. Reconstruye el primer fallo significativo con hora y zona. Correlaciona los registros de aplicación, dependencia, sistema y cambios recientes. El último componente que cambió no es la causa sin una prueba que los conecte.
2. En solo lectura, distingue estado del proceso, interfaz y puerto de escucha, destino que usa realmente el consumidor y resultado de transporte. Correlaciona por destino y momento: una autenticación rechazada contra otro destino no explica un rechazo TCP anterior. Si la autenticación falla, comprueba la identidad efectiva y sus permisos; pertenecer a administradores del sistema no acredita acceso a la aplicación.
3. Distingue versión instalada o cargada de la etiqueta del paquete y contrasta documentación oficial para la versión aplicable. Si hay desajuste entre destino y escucha, descríbelo como explicación del fallo observado, no como prueba de qué cambió ni de quién lo provocó.
4. Si se autoriza corregirlo, valida después el mismo consumidor y el mismo flujo de servicio que falló, no solo el proceso o el puerto. Separa servicio recuperado, causa verificada y cierre operativo.

No apliques esta ficha como receta de configuración: confirma primero los hechos del entorno y las autorizaciones.
