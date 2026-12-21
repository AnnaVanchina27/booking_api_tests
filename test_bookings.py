import sender_stand_request
import pytest
import data

# Тест 1 (позитивный): проверяем, что созданная бронь возвращается по ID с правильными данными
def test_get_booking_by_id(created_booking_id):
    response = sender_stand_request.get_booking(created_booking_id)
    assert response.status_code == 200
    booking_data = response.json()
    assert booking_data["firstname"] == data.booking_body["firstname"] # имя в ответе совпадает с отправленным ("Anna")
    assert booking_data["lastname"] == data.booking_body["lastname"]
    assert booking_data["totalprice"] == data.booking_body["totalprice"]
    assert booking_data["depositpaid"] == data.booking_body["depositpaid"]
    assert booking_data["bookingdates"]["checkin"] == data.booking_body["bookingdates"]["checkin"]
    assert booking_data["bookingdates"]["checkout"] == data.booking_body["bookingdates"]["checkout"]
    assert booking_data["additionalneeds"] == data.booking_body["additionalneeds"]

# Тест 2 (негативный + parametrize): проверяем 404 для 3 несуществующих ID
@pytest.mark.parametrize("invalid_id", [-1, 0, 999999])
def test_get_booking_by_invalid_id(invalid_id):
    response = sender_stand_request.get_booking(invalid_id)
    assert response.status_code == 404

def test_delete_booking_without_token(created_booking_id):
    response = sender_stand_request.delete_booking(created_booking_id, token="")
    assert response.status_code == 403

def test_put_booking(created_booking_id, auth_token):
    updated_booking_body = {
        "firstname": "Ivan",
        "lastname": "Smolov",
        "totalprice": 222,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2027-02-01",
            "checkout": "2027-02-10"
        },
        "additionalneeds": "Lunch"
    }
    response = sender_stand_request.put_booking(created_booking_id, updated_booking_body, auth_token)
    assert response.status_code == 200
    updated_booking_data = response.json()
    assert updated_booking_data["firstname"] == updated_booking_body["firstname"]
    assert updated_booking_data["lastname"] == updated_booking_body["lastname"]
    assert updated_booking_data["totalprice"] == updated_booking_body["totalprice"]
    assert updated_booking_data["depositpaid"] == updated_booking_body["depositpaid"]
    assert updated_booking_data["bookingdates"]["checkin"] == updated_booking_body["bookingdates"]["checkin"]
    assert updated_booking_data["bookingdates"]["checkout"] == updated_booking_body["bookingdates"]["checkout"]
    assert updated_booking_data["additionalneeds"] == updated_booking_body["additionalneeds"]