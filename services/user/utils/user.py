from user.models import EcommerceUser, EcommerceUserOutput


def extract_user(user: EcommerceUser) -> dict[str, object]:
    return EcommerceUserOutput.from_user(user).model_dump()
