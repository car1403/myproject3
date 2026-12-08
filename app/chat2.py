from api import call_model


record = list()

def set_record(question, response):
    data = {
        "질문":question,
        "답변":response
    }
    record.append(data)



def charge():
    instruction = "너는 친절한 통신사 요금 관련 상담사야"
    print("요금 관련 상담사 입니다.")
    question = record[len(record) - 1]
    resp = call_model(question)
    print(f"고객님 다음 질문으로 들어 오셨군요: {resp}")
    while True:
        cmd = input("요금관련문의:")
        if cmd == "q":
            break
        prompt = f"질문은 : {cmd} 히스토리는 {record}"
        response = call_model(prompt, instruction = instruction)
        print(response)
        set_record(cmd, response)



def failure():
    print("장애 관련 상담사 입니다.")
    question = record[len(record) - 1]
    print(f"요금질문:{question}")

def etc():
    print("기타 관련 상담사 입니다.")
    question = record[len(record) - 1]
    print(f"요금질문:{question}")







def app():
    instruction = """
        너는 친절한 상담을 위한 질문의 분류 작업을 하는 담당자야
        고객의 질문을 다음과 같은 3가지로만 분류 할거야 
        - 요금: 과금문의, 요금 문의, 요금 변경 등과 같은 요금 관련 문의 
        - 장애: 통신장애, 통화연결 장애 등 장애 문의  
        - 기타: 요금과 장애 이외의 문의 
        답변은 반드시 요금 장애 기타 이렇게 3가지의 단어로 답변해줘
    """

    while True:
        cmd = input("안녕하세요 고객님 질문하세요:")

        if any(word in cmd for word in ["마약", "폭파"]):
            print("적절하지 않은 단어가 있습니다. 다시 입력 하세요")
            continue
        
        response = call_model(cmd, instructions=instruction)

        set_record(cmd, response)

        if response.strip() == "요금":
            charge()
        elif response.strip() == "장애":
            failure()
        else:
            etc()

if __name__ == "__main__":
    app()