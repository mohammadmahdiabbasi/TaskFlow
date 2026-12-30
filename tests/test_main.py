
def test_register_user(client):
    response = client.post(
        "/users/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data
    assert "password" not in data




def test_register_duplicate_email(client):
    user_data = {
        "username": "testuser",
        "email": "duplicate@example.com",
        "password": "testpassword123"
    }

    first_response = client.post(
        "/users/register",
        json=user_data
    )

    second_response = client.post(
        "/users/register",
        json={
            **user_data,
            "username": "anotheruser"
        }
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_login_user(client):
    client.post(
        "/users/register",
        json={
            "username": "loginuser",
            "email": "login@example.com",
            "password": "testpassword123"
        }
    )

    response = client.post(
        "/users/login",
        json={
            "email": "login@example.com",
            "password": "testpassword123"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/users/register",
        json={
            "username": "wrongpassuser",
            "email": "wrongpass@example.com",
            "password": "correctpassword123"
        }
    )

    response = client.post(
        "/users/login",
        json={
            "email": "wrongpass@example.com",
            "password": "wrongpassword123"
        }
    )

    assert response.status_code == 401



# Helper functions

def create_and_login_user(client, username, email):
    client.post(
        "/users/register",
        json={
            "username": username,
            "email": email,
            "password": "testpassword123"
        }
    )

    response = client.post(
        "/users/login",
        json={
            "email": email,
            "password": "testpassword123"
        }
    )

    return response.json()["access_token"]


def create_task(client, token, title, description):
    return client.post(
        "/tasks/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "title": title,
            "description": description,
            "status": "Pending"
        }
    )


# 5. Get current user

def test_get_current_user(client):
    token = create_and_login_user(
        client, "currentuser", "current@example.com"
    )

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["username"] == "currentuser"
    assert "password" not in response.json()


# 6. Create task

def test_create_task(client):
    token = create_and_login_user(
        client, "taskuser", "task@example.com"
    )

    response = create_task(
        client, token, "Learn Python", "Study Python programming"
    )

    print("ERROR DETAILS:", response.json())

    assert response.status_code == 201
    assert response.json()["title"] == "Learn Python"

# 7. Get all tasks

def test_get_all_tasks(client):
    token = create_and_login_user(
        client, "listuser", "list@example.com"
    )

    create_task(client, token, "Task One", "Description for task one")
    create_task(client, token, "Task Two", "Description for task two")

    response = client.get(
        "/tasks/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) == 2


# 8. Get task by ID

def test_get_task_by_id(client):
    token = create_and_login_user(
        client, "getuser", "get@example.com"
    )

    created = create_task(
        client, token, "My Task", "Description for my task"
    )

    task_id = created.json()["id"]

    response = client.get(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["id"] == task_id


# 9. Update task

def test_update_task(client):
    token = create_and_login_user(
        client, "updateuser", "update@example.com"
    )

    created = create_task(
        client, token, "Old Title", "Description for update task"
    )

    task_id = created.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": "New Title"}
    )

    assert response.status_code == 200
    assert response.json()["title"] == "New Title"


# 10. Delete task

def test_delete_task(client):
    token = create_and_login_user(
        client, "deleteuser", "delete@example.com"
    )

    created = create_task(
        client, token, "Delete Me", "Description for delete task"
    )

    task_id = created.json()["id"]

    response = client.delete(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 204

    check = client.get(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert check.status_code == 404


# 11. User cannot access another user's task

def test_user_cannot_access_other_users_task(client):
    token1 = create_and_login_user(
        client, "owner", "owner@example.com"
    )

    token2 = create_and_login_user(
        client, "visitor", "visitor@example.com"
    )

    created = create_task(
        client, token1, "Private Task", "Description for private task"
    )

    task_id = created.json()["id"]

    response = client.get(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token2}"}
    )

    assert response.status_code == 404


# 12. Unauthorized access

def test_tasks_without_token(client):
    response = client.get("/tasks/")

    assert response.status_code == 401


# 13. Pagination

def test_task_pagination(client):
    token = create_and_login_user(
        client, "pageuser", "page@example.com"
    )

    for i in range(5):
        create_task(
            client,
            token,
            f"Task {i}",
            f"Description for task {i}"
        )

    response = client.get(
        "/tasks/?skip=0&limit=2",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) == 2


# 14. Sorting

def test_task_sorting(client):
    token = create_and_login_user(
        client, "sortuser", "sort@example.com"
    )

    create_task(client, token, "Zebra", "Description for zebra task")
    create_task(client, token, "Apple", "Description for apple task")

    response = client.get(
        "/tasks/?sort_by=title&order=asc",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()[0]["title"] == "Apple"


# 15. Search

def test_task_search(client):
    token = create_and_login_user(
        client, "searchuser", "search@example.com"
    )

    create_task(client, token, "Learn Python", "Description for python")
    create_task(client, token, "Learn Java", "Description for java")

    response = client.get(
        "/tasks/?search=python",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Learn Python"


# 16. Invalid task status

def test_invalid_task_status(client):
    token = create_and_login_user(
        client, "statususer", "status@example.com"
    )

    response = client.post(
        "/tasks/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "title": "Invalid Status",
            "description": "Description for invalid status",
            "status": "Wrong_Status"
        }
    )

    assert response.status_code == 422


# 17. User cannot access another user's task list

def test_user_cannot_access_other_users_task_list(client):
    token1 = create_and_login_user(
        client, "firstuser", "first@example.com"
    )

    token2 = create_and_login_user(
        client, "seconduser", "second@example.com"
    )

    user_response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token1}"}
    )

    user_id = user_response.json()["id"]

    response = client.get(
        f"/tasks/user/{user_id}",
        headers={"Authorization": f"Bearer {token2}"}
    )

    assert response.status_code == 403
