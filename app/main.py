from fastapi import FastAPI


app = FastAPI()


@app.get('/')
async def main():
    return {'message' : 'hello , this is the main api endpoint for the logistics app '}
