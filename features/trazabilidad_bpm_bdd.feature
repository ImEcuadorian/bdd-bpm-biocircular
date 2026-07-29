# language: es
Característica: Ejecutar el proceso de recepción y trazabilidad del lote
  Como técnico ambiental
  Quiero verificar el peso recibido y consultar la cadena completa
  Para detectar desviaciones y reconstruir el recorrido de los residuos

  Regla: La diferencia de peso permitida es máximo 5 por ciento

  Escenario: Recepción aceptada dentro de la tolerancia
    Dado que existe una recolección de 20 kg
    Cuando la planta registra una recepción de 19.2 kg
    Entonces la diferencia es 4 por ciento
    Y el proceso continúa con estado "ACCEPTED"

  Escenario: Apertura de incidente por diferencia superior a la tolerancia
    Dado que existe una recolección de 20 kg
    Cuando la planta registra una recepción de 18 kg
    Entonces la diferencia es 10 por ciento
    Y el proceso exige abrir un incidente

  Escenario: Consulta de trazabilidad de extremo a extremo
    Dado que una recolección fue registrada y recibida
    Cuando el técnico consulta el lote "COMP-2026-07-C"
    Entonces obtiene usuario, ruta, operador, pesos y estado de recepción
