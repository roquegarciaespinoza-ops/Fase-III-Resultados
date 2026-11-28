# Entrevista profesional — guion de 5–7 minutos
1. Soy responsable de presentar el proyecto de proyecto académico de control de acceso vehicular: control vehicular mediante OCR, con revisión humana y padrón ficticio.
2. El problema es la revisión manual; buscamos reducir tiempos y mejorar trazabilidad. No hemos medido ROI real.
3. FastAPI recibe imágenes recortadas, Tesseract reconoce caracteres, el padrón simula la decisión. Docker y GitHub Actions automatizan construcción, pruebas y despliegue temporal.
4. Mostrar Actions y la aplicación. Cinco ejecuciones exitosas, 36 segundos promedio; cuatro imágenes sintéticas correctas, latencia API 112.63 ms.
5. ¿Por qué Tesseract? Reutilización de motor preentrenado y bajo costo de prototipado. ¿Cómo versionamos? Commit, imagen y hash de traineddata. ¿Cómo operamos? Prometheus, Grafana y registros sin matrículas. ¿Cómo optimizamos? Comparación de medianas 115.055 y 111.57 ms; no promover candidato sin ampliar pruebas. ¿Cómo escalamos? Réplicas y pruebas de carga, privacidad y revisión humana. ¿Qué falta? Validación real, autenticación, seguridad física y reconciliación continua.
6. Cierre: prototipo académico reproducible, no sistema autorizado para operar barreras reales.
Grabar pantalla y voz en una toma; mostrar repositorio, Actions y resultados. Actualizar guion si se obtienen nuevas evidencias.

## Cierre técnico — actualización final
Rollback entre imágenes distintas verificado: ambas health OK y resultado Rollback verified. Ver [evidencia](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/blob/main/evidencias/04_rollback_verificado.md). Esta actualización sustituye estados anteriores de rollback pendiente. GitOps bajo demanda, no continuo; dashboard visual no verificado. Video publicado; entrega final pendiente.

## Video de presentación profesional
Publicado en [GitHub Releases v1.0.0](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/releases/tag/v1.0.0). [Descargar MP4](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/releases/download/v1.0.0/Video.explicativo.mp4). Carga confirmada mediante API de GitHub (13 623 003 bytes); contenido audiovisual no revisado. Esta actualización sustituye estados anteriores de grabación pendiente.
