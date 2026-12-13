# Reglas Analíticas

* [Particionado Semanal (`%Y%W`), Fechas y Brechas](particionado_semanal_y_fechas.md) - Convención de archivos semanales, huso horario `America/La_Paz` (UTC-4), brecha de semana `202647` y evolución de esquema en `data/202625.csv`..`202631.csv`.
* [Deduplicación e Identificadores entre Fuentes](deduplicacion_y_identificadores.md) - Llaves de deduplicación por fuente, relación `id_eess` / `id_eess_saldo`, `id_entidad` nullable y cruce textual entre YPFB y ANH.
* [Fuentes Independientes y Disponibilidad Parcial](fuentes_independientes.md) - Ejecución aislada de los tres flujos de captura (`anh-discrete`, `anh-abastecimiento`, `ypfb`) y semántica de captura parcial ante caídas de una fuente.
