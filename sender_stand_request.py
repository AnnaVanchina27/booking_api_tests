import requests
import configuration
import data

def post_auth_body(body):
    return requests.post(
        configuration.URL_SERVICE + configuration.AUTH_PATH,
        json=body,
        headers=data.headers
    )
def post_booking_body(body):
    return requests.post(
        configuration.URL_SERVICE + configuration.BOOKING_PATH,
        json=body,
        headers=data.headers
    )
def get_booking(booking_id):
    return requests.get(
        configuration.URL_SERVICE + configuration.BOOKING_PATH + f"/{booking_id}",
        headers=data.headers
    )
def delete_booking(booking_id, token):
    return requests.delete(
        configuration.URL_SERVICE + configuration.BOOKING_PATH + f"/{booking_id}",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Cookie": f"token={token}"
        }
    )
def put_booking(booking_id, body, token):
    return requests.put(
        configuration.URL_SERVICE + configuration.BOOKING_PATH + f"/{booking_id}",
        json=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Cookie": f"token={token}"
        }
    )