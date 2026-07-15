from firebase.firebase_setup import db

def get_user(email):

    doc = db.collection("users").document(email).get()

    if doc.exists:
        return doc.to_dict()

    return None