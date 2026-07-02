from fastapi import FastAPI
from routers.upload import router
app=FastAPI(title='Document Validation API',version='4.0')
app.include_router(router,prefix='/api/v1/document',tags=['Document'])