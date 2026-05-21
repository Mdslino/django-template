import pytest


@pytest.mark.django_db
def test_home_renders_for_anonymous_user(client):
    response = client.get('/')

    assert response.status_code == 200
    assert b'accounts/signup' in response.content
    assert b'accounts/login' in response.content
