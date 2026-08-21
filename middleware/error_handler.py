from fastapi import HTTPException


def handle_error(error):

    raise HTTPException(

        status_code=500,

        detail=str(error)
    )