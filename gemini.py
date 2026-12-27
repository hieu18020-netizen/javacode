import urllib.request
import urllib.error
import json

a = "AQ.Ab8RN6LNA3BvfOXavYVLQh"
b = "_tU6fzQ64QSA3ssl7dRbM7o9NmXQ"

API_KEY = a + b
MODEL = "gemini-3.5-flash-lite"

URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    + MODEL + ":generateContent"
)

history = []

print("Gemini - Tro ly on tap Python OOP")
print("Nhap END tren mot dong rieng de gui.")
print("Nhap exit de thoat.")
print("Nhap clear de xoa hoi thoai.")

while True:
    print("\nBan:")
    lines = []

    while True:
        line = input()

        if line == "END":
            break

        lines.append(line)

    question = "\n".join(lines)

    if question.strip().lower() == "exit":
        break

    if question.strip().lower() == "clear":
        history.clear()
        print("Da xoa hoi thoai.")
        continue

    if not question.strip():
        continue

    history.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    data = {
        "contents": history,
        "systemInstruction": {
            "parts": [{
                "text": (
                    "Ban la tro ly on tap Python va OOP. "
                    "Giai thich bang tieng Viet. "
                    "Trinh bay thuat toan ngan gon, de hieu. "
                    "Viet code Python va phan tich test case. "
                    "Chu y cac truong hop bien."
                )
            }]
        }
    }

    request = urllib.request.Request(
        URL,
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": API_KEY.strip()
        }
    )

    print("\nDang xu ly...")

    try:
        with urllib.request.urlopen(
            request, timeout=120
        ) as response:
            result = json.loads(response.read())

        parts = result["candidates"][0]["content"]["parts"]

        answer = "\n".join(
            p["text"] for p in parts
            if "text" in p and not p.get("thought", False)
        )

        print("\nGemini:\n" + answer)

        history.append({
            "role": "model",
            "parts": [{"text": answer}]
        })

    except urllib.error.HTTPError as e:
        history.pop()
        print("Loi API:", e.code)
        print(e.read().decode("utf-8"))

    except Exception as e:
        history.pop()
        print("Loi:", e)
