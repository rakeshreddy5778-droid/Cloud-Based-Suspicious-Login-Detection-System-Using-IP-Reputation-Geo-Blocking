from firebase.firebase_setup import db

def signup_user(data):

    db.collection("users").document(data["email"]).set(data)
    