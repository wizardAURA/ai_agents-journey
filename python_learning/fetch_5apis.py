from pydantic import BaseModel
import asyncio
import httpx 

class PostModel(BaseModel):
    id: int
    title: str
    body: str

        

class TodoModel(BaseModel):
    id: int
    title: str
    completed: bool



async def fetch_validated(url:str,client:httpx.AsyncClient,modelcls):
    response = await client.get(url)
    if response.status_code != 200:
        response.raise_for_status()
    else:
        return modelcls(**response.json())

async def main():
    async with httpx.AsyncClient(timeout=10.0) as client:
        results = await asyncio.gather(
            fetch_validated("https://jsonplaceholder.typicode.com/posts/1",client,PostModel),
            fetch_validated("https://jsonplaceholder.typicode.com/todos/1",client,TodoModel),
            fetch_validated("https://jsonplaceholder.typicode.com/todos/2",client,TodoModel),
            fetch_validated("https://jsonplaceholder.typicode.com/todos/3",client,TodoModel),
            fetch_validated("https://jsonplaceholder.typicode.com/posts/2",client,PostModel),
        )
        for result in results:
            if isinstance(result, PostModel):
                print(f'Post: {result.title}')
            elif isinstance(result, TodoModel):
                print(f'Todo: {result.title}, Completed: {result.completed}')

if __name__ == "__main__":
    asyncio.run(main())

    
