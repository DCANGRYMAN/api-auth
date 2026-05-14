from fastapi import HTTPException, status


class AppException(HTTPException):
    pass


def credentials_exception() -> AppException:
    return AppException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )


def not_found(entity: str = "Resource") -> AppException:
    return AppException(status_code=404, detail=f"{entity} not found")


def forbidden() -> AppException:
    return AppException(status_code=403, detail="Forbidden")