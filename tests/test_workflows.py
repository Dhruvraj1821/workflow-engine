def test_create_and_get_workflow(client):
    payload = {
        'name': 'onboard-user',
        'owner_id': 'law',
        'steps': [
            {'type': 'email', 'name': 'welcome', 'to': 'test@example.com', 'template': 'welcome'}
        ],
    }
    create_response = client.post('/workflows', json=payload)
    assert create_response.status_code == 201
    workflow_id = create_response.json()['id']

    get_response = client.get(f'/workflows/{workflow_id}')
    assert get_response.status_code == 200
    assert get_response.json()['name'] == 'onboard-user'


def test_get_nonexistent_workflow_returns_404(client):
    response = client.get('/workflows/00000000-0000-0000-0000-000000000000')
    assert response.status_code == 404

