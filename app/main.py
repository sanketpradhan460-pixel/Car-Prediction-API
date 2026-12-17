from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
from app.api import routes_auth,routes_predict
from app.middleware.logging_middleware import logging_middleware
from app.core.exceptions import register_exception_handler


app=FastAPI(title="Car Price Prediction API")

#link middleware
app.add(logging_middleware)

#link endpoints
app.include_router(routes_auth.router,tags=['auth'])
app.include_router(routes_predict.router,tags=['prediction'])

#monitoring promethus

Instrumentator().instrument(app).expose(app)

#add exception Handler
register_exception_handler(app)
