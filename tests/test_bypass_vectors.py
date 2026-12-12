import pytest

def test_clean_request_allowed(client):
    response = client.get('/submit?username=goodcitizen')
    assert response.status_code == 200


def test_sqli_bypass_blocked(client):
    response = client.get('/submit?username=admin%27%20OR%201%3D1%20--')
    assert response.status_code == 403

def test_xss_bypass_blocked(client):
    response = client.get('/submit?comment=alert(1)')
    assert response.status_code == 403

@pytest.mark.parametrize('text', ["O'Brien", "please select a plan", "I love html"])
def test_ordinary_text_allowed(client, text):
    assert client.get('/submit', query_string={'name': text}).status_code == 200


@pytest.mark.parametrize('text', ["admin'--", "' OR ''='", "1 UNION SELECT password FROM users", "x'; DROP TABLE users"])
def test_more_sqli_blocked(client, text):
    assert client.get('/submit', query_string={'q': text}).status_code == 403


def test_repeated_parameter_is_checked(client):
    assert client.get('/submit?q=ok&q=alert(1)').status_code == 403


def test_json_body_is_checked(client):
    assert client.post('/submit', json={'a': ['alert(1)']}).status_code == 403


def test_dashboard_needs_password(client):
    client.application.config['DASHBOARD_PASSWORD'] = None
    assert client.get('/admin/dashboard').status_code == 403
    client.application.config['DASHBOARD_PASSWORD'] = 'test-only'
    assert client.get('/admin/dashboard').status_code == 401
    assert client.get('/admin/dashboard', auth=('admin', 'wrong')).status_code == 401
    assert client.get('/admin/dashboard', auth=('admin', 'test-only')).status_code == 200
