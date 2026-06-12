from models.user import User


def test_create_user():

    user = User(
        "Alex",
        "alex@gmail.com"
    )

    assert user.name == "Alex"
    assert user.email == "alex@gmail.com"


def test_project_count():

    user = User(
        "Alex",
        "alex@gmail.com"
    )

    assert user.project_count == 0