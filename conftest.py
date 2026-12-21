import sender_stand_request
import pytest
import data

@pytest.fixture(scope="session")
def auth_token():
    response = sender_stand_request.post_auth_body(data.auth_body)
    assert response.status_code == 200
    token = response.json().get("token")
    return token

@pytest.fixture
def created_booking_id(auth_token):
    response = sender_stand_request.post_booking_body(data.booking_body)
    assert response.status_code == 200
    booking_id = response.json().get("bookingid")
    yield booking_id
    sender_stand_request.delete_booking(booking_id, auth_token)

