import httpx
from typing import List, Optional
from app.models import Post, PostCreate

class PostService:
    BASE_URL = "https://jsonplaceholder.typicode.com"

    async def get_all_posts(self) -> List[Post]:
        """Busca todos os posts da API externa"""
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{self.BASE_URL}/posts")
            response.raise_for_status()
            data = response.json()
            return [Post(**post) for post in data]

    async def get_post_by_id(self, post_id: int) -> Optional[Post]:
        """Busca um post específico por ID"""
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{self.BASE_URL}/posts/{post_id}")
            if response.status_code == 404:
                return None
            response.raise_for_status()
            return Post(**response.json())

    async def create_post(self, post_data: PostCreate) -> Post:
        """Cria um novo post na API externa"""
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.BASE_URL}/posts",
                json=post_data.model_dump()
            )
            response.raise_for_status()
            return Post(**response.json())