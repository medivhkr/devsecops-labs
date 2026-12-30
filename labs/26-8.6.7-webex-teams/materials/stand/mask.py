import os
import re
import sys

person = re.escape(os.environ["WEBEX_PERSON"])


def hide_person(match):
    text = re.sub(r"('personDisplayName': ')[^']*", r"\1personDisplayName", match.group())
    return re.sub(person, "new-user@example.com", text, flags=re.I)


text = sys.stdin.read()
text = re.sub(r"\{[^{}]*" + person + r"[^{}]*\}", hide_person, text, flags=re.I)
text = re.sub(person, "new-user@example.com", text, flags=re.I)
text = re.sub(r"('title': ')(?!DevNet Associate Training!)[^']*", r"\1User Name", text)
text = re.sub(r"\d{3,}(\d{3})@", r"...\1@", text)
text = re.sub(r"[\w.+-]+@(?!example\.com|[\w-]+\.webex\.com)[\w.-]+", "user@example.com", text)
text = re.sub(r"(Y2l)[\w=-]{12,}([\w=-]{4})", r"\1...\2", text)
text = re.sub(r"(https://avatar[\w-]{0,8})[^\"']*", r"\1...", text)
text = re.sub(r"(/m/\w{4})[\w-]+(\w{4})", r"\1...\2", text)
text = re.sub(r"([0-9a-f]{4})[0-9a-f]{24}([0-9a-f]{4})\b", r"\1...\2", text)
text = re.sub(r"(\+?\d{3})\d{4,}(\d{3})\b", r"\1...\2", text)
print(text, end="")
