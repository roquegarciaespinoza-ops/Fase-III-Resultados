# Resultados experimentales Fase III

Fuente: ZIP evidence-740f0c985363152827415ecdeb42e4ac0f160f98 aportado por el usuario e inspeccionado. Contiene siete archivos.

| Matrícula ficticia | Baseline ms | Single pass ms | Exactitud ambas |
|---|---:|---:|---|
|1234ABC|117.79|111.74|Correcta|
|5678DEF|111.13|110.77|Correcta|
|9999ZZZ|122.99|111.40|Correcta|
|4321XYZ|112.32|112.77|Correcta|

Medianas 115.055 y 111.57 ms; reducción 3.03%. Exactitud 4/4 por estrategia. Muestra limpia sintética no representativa; conservar baseline, candidato requiere validación adicional.

API demo: 1234ABC, SIMULACION_AUTORIZADO, 112.63 ms. Health ok. Métricas: 2 solicitudes health, 1 other, 1 OCR, todas HTTP 200. Auditoría OCR 113.82 ms. Tesseract 5.3.0; eng.traineddata SHA256 7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2. Imagen sha256:946f2786f6c1a748dfc36f056cf9138ac31a42f1aa2df4c6dfea8690bb13e50f, etiqueta vehicular:740f0c985363152827415ecdeb42e4ac0f160f98.

Pendiente: alertas integradas, Grafana, reconciliación GitOps y rollback, validación de datos más diversos, entregables finales. No demuestra producción real ni autorización física. ZIP original no publicado en este repositorio.
