from agent.requirement_agent import understand_requirement

requirement = """
Gmail Compose Email Requirements:

1. A user should be able to enter a recipient email address.
2. A user should be able to enter a subject.
3. A user should be able to write an email body.
4. A user should be able to send an email.
5. The user should be able to add CC and BCC recipients.
6. The system should validate invalid recipient email addresses.
7. The system should not send an email if the recipient field is empty.
"""

print("AI REQUIREMENT UNDERSTANDING AGENT")
print("=" * 50)

result = understand_requirement(requirement)

print(result)