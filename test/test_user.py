
import jwt
import pytest
from app import schemas
from app.config import settings




def test_client(client):

    response = client.get("/")
    print(response.json().get('Message'))
    assert response.json().get('Message') == 'HEE HEE'
    assert response.status_code == 200


def test_user_create(client):
    res = client.post("/Register", json={"Gmail": "abanto19@gmail.com",
                                         "Name": "michael steph",
                                         "Password": "zgh12@edu"})
    print(res.json())

    new_user = schemas.Account_info_Out(**res.json())
    assert new_user.Name == "michael steph"
    assert res.status_code == 201

def test_client2(client):

    response = client.get("/hello")

    print(response.json().get("Message"))

    assert response.json().get("Message") == "Chrysler"
    assert response.status_code == 200
    
def test_user_login(client):

    res = client.post("/Login", data= {"username": "abanto19@gmail.com", 
                                       "password" : "zgh12@edu"} )


    assert res.status_code == 200

    token_data = schemas.Token(**res.json())

    assert token_data.token_type == "bearer"
    assert token_data.access_token  is not None

    payload = jwt.decode(token_data.access_token, key=settings.SECRET_KEY, algorithms=[settings.ALGORITHM])

    id  = payload.get("user_id")

    assert id is not None




@pytest.mark.parametrize("gmail, password, status_code", [
    ("lebronjames@gmai.com", "1212121212", 404),
    ("UE@gmail.com", "saranghe", 404),
    (None, None, 422)
])


def test_user_failed_login(client,gmail,password, status_code):

    res = client.post("/Login", data={"username": gmail,
                                      "password": password})

    assert res.status_code == status_code


