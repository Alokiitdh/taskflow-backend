from app.models import User, Project, Task


owner = User(
    full_name="Rahul",
    email="rahul@example.com",
    password_hash="dummy_hash",
)

developer = User(
    full_name="Muskan",
    email="muskan@example.com",
    password_hash="dummy_hash",
)

project = Project(
    name="TaskFlow",
)

task = Task(
    title="Implement authentication API",
    priority=5,
)


# Establish relationships
project.owner = owner

task.project = project

task.assignee = developer


print("Project:", task.project.name)

print("Project owner:", task.project.owner.full_name)

print("Assigned developer:", task.assignee.full_name)

print("Task:", project.tasks[0].title)

print("Developer's task:", developer.assigned_tasks[0].title)


# Remove assignment
task.assignee = None

print("\nAfter removing assignment:")

print("Assignee:", task.assignee)

print("Developer's tasks:", developer.assigned_tasks)

print("Project tasks:", len(project.tasks))