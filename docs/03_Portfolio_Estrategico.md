# Portfolio técnico-estratégico
proyecto académico de control de acceso vehicular — control de acceso vehicular. Problema: revisión manual de accesos residenciales. Propuesta: OCR sobre imágenes recortadas y cotejo con padrón ficticio; revisión humana ante incertidumbre. Valor esperado: menor tiempo de revisión y trazabilidad; ROI no medido. Stack: Python, FastAPI, Tesseract, Docker, GitHub Actions, Prometheus, Grafana. Arquitectura y operación en documento 02; pipeline en documento 01. Resultados históricos: 92.09% de clasificación de caracteres LinearSVC, no comparable con OCR completo. Actividad 8 validó alertas en simulador separado; Actividad 9 modeló costos y fairness. Resultados Fase III pendientes de ejecución verificable. Limitaciones: no detección de placa en escena, sin autenticación ni integración física, sin validación real independiente. Escalamiento futuro sujeto a pruebas de carga, privacidad y seguridad. No recomendar apertura automática.

## Resultados de Fase III
5/5 CI exitosos, 36 s promedio. OCR sintético 4/4; latencia API 112.63 ms y operacional 89.91 ms. Optimización exploratoria 3.03%. Incidente detectado y resuelto. Ver evidencias 01–03. ROI no medido. Rollback pendiente.

## Cierre técnico — actualización final
Rollback entre imágenes distintas verificado: ambas health OK y resultado Rollback verified. Ver [evidencia](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/blob/main/evidencias/04_rollback_verificado.md). Esta actualización sustituye estados anteriores de rollback pendiente. GitOps bajo demanda, no continuo; dashboard visual no verificado. Video publicado; entrega final pendiente.

## Video de presentación profesional
Publicado en [GitHub Releases v1.0.0](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/releases/tag/v1.0.0). [Descargar MP4](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/releases/download/v1.0.0/Video.explicativo.mp4). Carga confirmada mediante API de GitHub (13 623 003 bytes); contenido audiovisual no revisado. Esta actualización sustituye estados anteriores de grabación pendiente.
