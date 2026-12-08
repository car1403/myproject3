from api import call_model

record = list()

def set_record(question, response):
    data = {
        "질문":question,
        "답변":response
    }
    record.append(data)


def app():
    instruction = "너는 친절한 한국의 상담사야"
    while True:
        cmd = input("질문:")
        prompt = f"""
            사용자 질문은 : {cmd} \n
            히스토리 : {record} \n
        """
        response = call_model(prompt, instructions=instruction)
        print(response)
        set_record(cmd, response)

if __name__ == "__main__":
    app()