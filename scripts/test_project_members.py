from app.models import User, Project, ProjectMember

from app.models.project_member import MemberRole


rahul = User(
    full_name="Rahul",
    email="rahul@example.com",
    password_hash="dummy_hash",
)

muskan = User(
    full_name="Muskan",
    email="muskan@example.com",
    password_hash="dummy_hash",
)


taskflow = Project(
    name="TaskFlow",
    owner=rahul,
)

ai_assistant = Project(
    name="AI Assistant",
    owner=muskan,
)


membership1 = ProjectMember(
    user=rahul,
    project=taskflow,
    role=MemberRole.OWNER,
)

membership2 = ProjectMember(
    user=muskan,
    project=taskflow,
    role=MemberRole.ADMIN,
)

membership3 = ProjectMember(
    user=muskan,
    project=ai_assistant,
    role=MemberRole.OWNER,
)

membership4 = ProjectMember(
    user=rahul,
    project=ai_assistant,
    role=MemberRole.MEMBER,
)


print("TaskFlow members:")

for membership in taskflow.memberships:

    print(
        membership.user.full_name,
        membership.role.value,
    )


print("\nRahul's projects:")

for membership in rahul.project_memberships:

    print(
        membership.project.name,
        membership.role.value,
    )


print("\nChanging Muskan's role:")

membership2.role = MemberRole.MEMBER

print(membership2.user.full_name)
print(membership2.role.value)