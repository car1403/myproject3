from api import call_model

def app():
    while True:
        cmd = input("질문:")
        response = call_model(cmd)
        print(response)

if __name__ == "__main__":
    app()