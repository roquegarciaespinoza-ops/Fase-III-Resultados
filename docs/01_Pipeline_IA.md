# Pipeline MLOps y GitOps
Git conserva código y configuración declarativa Compose. Actions construye imagen identificada por commit, ejecuta pytest, benchmark sintético, registra versión y hash del motor, despliega contenedor efímero y conserva evidencias. No se afirma reconciliación GitOps continua: falta controlador o prueba de reconciliación y rollback. No se publica imagen ni se despliega a producción. Revisar Actions para resultados.

## Validación de cierre
CI 5/5, media 36 s. Reconciliación y recuperación verificadas en operación. Nuevo rollback.yml prueba dos revisiones; resultado pendiente. GitOps bajo demanda, no controlador continuo.
