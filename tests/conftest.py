import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models import Post


@pytest.fixture
def client():
    """Fixture que retorna o cliente de testes"""
    return TestClient(app)


@pytest.fixture
def sample_post():
    """Fixture com um post de exemplo"""
    return Post(
        id=1,
        title="Post de Teste",
        body="Este é um post de exemplo para testes",
        userId=1,
    )


@pytest.fixture
def sample_posts_list():
    """Fixture com lista de posts de exemplo"""
    return [
        Post(id=1, title="Post 1", body="Conteúdo 1", userId=1),
        Post(id=2, title="Post 2", body="Conteúdo 2", userId=1),
        Post(id=3, title="Post 3", body="Conteúdo 3", userId=2),
    ]


@pytest.fixture
def new_post_data():
    """Fixture com dados para criar novo post"""
    return {
        "title": "Post Vinibiel",
        "body": "Vinicius Gabriel Miranda Gomes",
        "userId": 1,
    }
