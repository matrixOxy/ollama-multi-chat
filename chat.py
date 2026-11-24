import json, os, ollama

os.makedirs("chats", exist_ok=True)

files = [f for f in os.listdir("chats") if f.endswith(".json")]
print("Purani chats:")
for i, f in enumerate(files, 1):
    print(i, f[:-5])

choice = input("Number chuno ya nayi chat ka naam likho: ")

if choice.isdigit() and 1 <= int(choice) <= len(files):
    name = files[int(choice) - 1][:-5]
else:
    name = choice

path = os.path.join("chats", name + ".json")
messages = json.load(open(path)) if os.path.exists(path) else []
print("Chat:", name)

while True:
    q = input("what's in your mind: ")
    if q == "exit":
        break
    messages.append({"role": "user", "content": q})
    r = ollama.chat(model="matrix-coder", messages=messages)
    a = r["message"]["content"]
    messages.append({"role": "assistant", "content": a})
    print("out put:", a)
    json.dump(messages, open(path, "w"))