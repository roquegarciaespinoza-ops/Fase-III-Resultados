# Fase III — Resultados

## proyecto académico de control de acceso vehicular | Control inteligente de acceso vehicular

Proyecto académico de Gestión de proyectos de inteligencia artificial. Objetivo: integrar y validar un prototipo de OCR vehicular con MLOps, GitOps, monitoreo y auditoría en entorno simulado.

**Estado: integración publicada; ejecución pendiente de verificar.** No controla barreras físicas ni autoriza accesos reales. No publicar datos personales.

## Documentación
- [Diagnóstico y antecedentes](docs/00_Diagnostico.md)
- [Matriz de cumplimiento](docs/05_Matriz_Cumplimiento.md)
- [Entrevista profesional](docs/04_Entrevista_Profesional.md)
- [Registro de evidencias](evidencias/README.md)

## Ruta de trabajo
1. Recuperar código y versiones de Fase II y Actividad 8.
2. Integrar pruebas, versionado y despliegue declarativo.
3. Medir OCR y operación, simular incidentes y comparar optimizaciones.
4. Consolidar portfolio y documentos PDF.
5. Grabar entrevista y preparar ZIP.

No se han ejecutado pruebas de Fase III todavía. Los resultados históricos no se atribuyen al nuevo sistema.

## Ejecutar
```bash
docker compose up --build -d
```
Aplicación: http://localhost:8000; Prometheus: http://localhost:9090; Grafana: http://localhost:3000. Mantener acceso local privado. Usar botón de placa sintética. Detener con `docker compose down`.

## Validación
[GitHub Actions](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/actions): abrir el último flujo y descargar artifact evidence. No se ha confirmado ejecución exitosa. El despliegue es efímero, no producción ni reconciliación GitOps continua.

## Documentos adicionales
- [Pipeline](docs/01_Pipeline_IA.md)
- [Operación](docs/02_Operacion_Tecnica.md)
- [Portfolio](docs/03_Portfolio_Estrategico.md)
- [Model card](models/model-card.md)

## Cierre técnico — actualización final
Rollback entre imágenes distintas verificado: ambas health OK y resultado Rollback verified. Ver [evidencia](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/blob/main/evidencias/04_rollback_verificado.md). Esta actualización sustituye estados anteriores de rollback pendiente. GitOps bajo demanda, no continuo; dashboard visual no verificado. Video publicado; entrega final pendiente.

## Video de presentación profesional
Publicado en [GitHub Releases v1.0.0](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/releases/tag/v1.0.0). [Descargar MP4](https://github.com/roquegarciaespinoza-ops/Fase-III-Resultados/releases/download/v1.0.0/Video.explicativo.mp4). Carga confirmada mediante API de GitHub (13 623 003 bytes); contenido audiovisual no revisado. Esta actualización sustituye estados anteriores de grabación pendiente.
