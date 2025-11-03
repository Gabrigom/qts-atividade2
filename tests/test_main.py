import pytest
from unittest.mock import AsyncMock, patch
from app.models import Post

# TESTES DE SUCESSO

def test_read_root(client):
    """Testa a rota raiz - Sucesso"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Posts API está funcionando!"}

@patch("app.main.post_service.get_all_posts")
def test_list_posts_success(mock_get_all, client, sample_posts_list):
    """Testa listagem de posts com mock - Sucesso"""
    # Configurar o mock para retornar a lista de posts
    mock_get_all.return_value = sample_posts_list
    
    response = client.get("/posts")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 3
    assert data[0]["title"] == "Post 1"
    mock_get_all.assert_called_once()

@patch("app.main.post_service.get_post_by_id")
def test_get_post_by_id_success(mock_get_by_id, client, sample_post):
    """Testa busca de post por ID com mock - Sucesso"""
    # Configurar o mock para retornar o post
    mock_get_by_id.return_value = sample_post

    response = client.get("/posts/1")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Post de Teste"
    assert "body" in data
    mock_get_by_id.assert_called_once_with(1)

@patch("app.main.post_service.create_post")
def test_create_post_success(mock_create, client, sample_post, new_post_data):
    """Testa criação de post com mock - Sucesso"""
    # Configurar o mock para retornar o post criado
    created_post = Post(id=101, **new_post_data)
    mock_create.return_value = created_post

    response = client.post("/posts", json=new_post_data)

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == new_post_data["title"]
    assert data["body"] == new_post_data["body"]
    assert "id" in data
    mock_create.assert_called_once()

# TESTES DE FALHA (ESPERADA)

@patch("app.main.post_service.get_post_by_id")
def test_get_post_not_found(mock_get_by_id, client):
    """Testa busca de post inexistente - Falha Esperada"""
    # Configurar o mock para retornar None (post não encontrado)
    mock_get_by_id.return_value = None

    response = client.get("/posts/9999")

    assert response.status_code == 404
    assert "não encontrado" in response.json()["detail"].lower()
    mock_get_by_id.assert_called_once_with(9999)

@patch("app.main.post_service.get_all_posts")
def test_list_posts_api_error(mock_get_all, client):
    """Testa erro na API externa ao listar - Falha Esperada"""
    # Configurar o mock para lançar exceção
    mock_get_all.side_effect = Exception("Erro de conexão")

    response = client.get("/posts")

    assert response.status_code == 503
    assert "erro" in response.json()["detail"].lower()
    mock_get_all.assert_called_once()

@patch("app.main.post_service.create_post")
def test_create_post_api_error(mock_create, client, new_post_data):
    """Testa erro ao criar post na API externa - Falha Esperada"""
    # Configurar o mock para lançar exceção
    mock_create.side_effect = Exception("Erro ao criar")

    response = client.post("/posts", json=new_post_data)

    assert response.status_code == 503
    assert "erro" in response.json()["detail"].lower()
    mock_create.assert_called_once()