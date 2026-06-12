import argparse

from models.user import User
from models.project import Project

from utils.storage import load_data, save_data
from utils.display import display_users


def add_user(args):

    users = load_data()

    user = User(args.name, args.email)

    users.append(user.to_dict())

    save_data(users)

    print("User added successfully.")


def list_users(args):

    users = load_data()

    display_users(users)


def add_project(args):

    users = load_data()

    for user in users:

        if user["name"] == args.user:

            project = Project(
                args.title,
                args.description,
                args.due_date
            )

            user["projects"].append(project.to_dict())

            save_data(users)

            print("Project added.")
            return

    print("User not found.")


def main():

    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers()

    # ADD USER
    user_parser = subparsers.add_parser("add-user")

    user_parser.add_argument("--name", required=True)
    user_parser.add_argument("--email", required=True)

    user_parser.set_defaults(func=add_user)

    # LIST USERS
    list_parser = subparsers.add_parser("list-users")

    list_parser.set_defaults(func=list_users)

    # ADD PROJECT
    project_parser = subparsers.add_parser("add-project")

    project_parser.add_argument("--user", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.add_argument("--description", required=True)
    project_parser.add_argument("--due_date", required=True)

    project_parser.set_defaults(func=add_project)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()