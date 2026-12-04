from app.models import User, Project


user = User(
    full_name="Rahul",
    email="rahul@example.com",
    password_hash="dummy_hash",
)

project1 = Project(name="AI Assistant")
project2 = Project(name="RAG Pipeline")
project3 = Project(name="TaskFlow")

user.owned_projects.append(project1)
user.owned_projects.append(project2)
user.owned_projects.append(project3)

print("User:", user.full_name)

for project in user.owned_projects:
    print("Project:", project.name)
    print("Owner:", project.owner.full_name)