def publish_to_twitter(content: str):
    print("📢 发布到 Twitter:")
    print(content)
    return {"status": "success", "platform": "twitter"}


def publish_to_local(content: str):
    with open("output.txt", "a", encoding="utf-8") as f:
        f.write(content + "\n\n---\n\n")
    return {"status": "saved", "platform": "local"}


def publish(content: str, platforms: list):
    results = []
    for p in platforms:
        if p == "twitter":
            results.append(publish_to_twitter(content))
        elif p == "local":
            results.append(publish_to_local(content))
    return results
