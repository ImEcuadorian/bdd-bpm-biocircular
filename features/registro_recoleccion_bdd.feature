# language: es
Característica: Registrar una recolección de residuos orgánicos
  Como coordinador de operaciones
  Quiero registrar cada recolección con datos completos y un identificador único
  Para asegurar la integridad de la trazabilidad desde el usuario de origen

  Escenario: Registro exitoso de una recolección
    Dado que el operador dispone de usuario, ruta, peso, fecha y lote de compostaje
    Cuando registra una recolección con un peso de 18.5 kg
    Entonces el sistema guarda la recolección con estado "REGISTERED"
    Y conserva el identificador "REC-2026-0001"

  Escenario: Rechazo de una recolección sin peso válido
    Dado que el operador completa los datos generales
    Cuando intenta registrar una recolección con un peso de 0 kg
    Entonces el sistema rechaza el registro
    Y muestra que el peso debe ser mayor que cero

  Escenario: Rechazo de un identificador duplicado
    Dado que ya existe la recolección "REC-2026-0003"
    Cuando se intenta registrar nuevamente el mismo identificador
    Entonces el sistema rechaza el registro duplicado
