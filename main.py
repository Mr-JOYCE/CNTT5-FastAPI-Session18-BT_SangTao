from fastapi import FastAPI
from app.database import init_db
from app.Routers import students, workshops, registrations

app = FastAPI(title='Workshop Registration')


@app.lifespan('startup')
def on_startup():
	init_db()

app.include_router(students.router)
app.include_router(workshops.router)
app.include_router(registrations.router)


@app.get('/')
def root():
	return {'msg': 'ok'}

