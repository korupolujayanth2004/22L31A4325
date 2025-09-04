import httpx

LOG_URL = "http://20.244.56.144/evaluation-service/logs"

async def Log(stack, level, package, message, token):
    data = {
        "stack": stack.lower(),
        "level": level.lower(),
        "package": package.lower(),
        "message": message
    }
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    async with httpx.AsyncClient() as client:
        await client.post(LOG_URL, json=data, headers=headers)
