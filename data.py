headers = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}
auth_body = {
    "username" : "admin",
    "password" : "password123" }

booking_body = {
    "firstname" : "Anna",
    "lastname" : "Vanchina",
    "totalprice" : 111,
    "depositpaid" : True,
    "bookingdates" : {
        "checkin" : "2027-01-01",
        "checkout" : "2027-01-10"
    },
    "additionalneeds" : "Breakfast"
}
