import uuid


class SessionManager:

    @staticmethod
    def create_session():

        return str(uuid.uuid4())

    @staticmethod
    def build_key(
        user_id,
        session_id
    ):

        return f"{user_id}:{session_id}"