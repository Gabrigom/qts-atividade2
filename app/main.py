from fastapi import FastAPI, HTTPException, status
from app.models import Post, PostCreate
from app.services import PostService
from typing import List

app = FastAPI(title="Posts API", version="1.0.0")
post_service = PostService()


@app.get("/")
def read_root():
    return {"message": "Posts API está funcionando!"}


@app.get("/posts", response_model=List[Post])
async def list_posts():
    """Lista todos os posts da API externa"""
    try:
        posts = await post_service.get_all_posts()
        return posts
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Erro ao buscar posts da API externa"
        )


@app.get("/posts/{post_id}", response_model=Post)
async def get_post(post_id: int):
    """Busca um post específico por ID"""
    try:
        post = await post_service.get_post_by_id(post_id)
        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Post com id {post_id} não encontrado"
            )
        return post
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Erro ao buscar post da API externa"
        )


@app.post("/posts", response_model=Post, status_code=status.HTTP_201_CREATED)
async def create_post(post: PostCreate):
    """Cria um novo post"""
    try:
        new_post = await post_service.create_post(post)
        return new_post
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Erro ao criar post na API externa"
        )