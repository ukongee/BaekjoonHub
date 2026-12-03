#닉네임 변경하면 이전메세지도 다 바뀜
#닉네임중복가능
#유저는 유저아이디로 구분
#(Enter,Leave,Change) [유저아이디] [닉네임] 공백으로구분 자르는거
def solution(record):
    answer = []
    dict = {}
    #record를 공백기준으로자름 .split()
    #명령어, 유저아이디, 닉네임으로구분
    #유저아이디:닉네임 딕셔너리로 정의
    for i in range(len(record)):
        if (record[i].split())[0] != 'Leave':
            dict[(record[i].split())[1]] = (record[i].split())[2]
    
    for i in range(len(record)):
        #leave면 유저네임의 값에서 닉네임찾아서 나갔습니다 출력
        if (record[i].split())[0] == 'Leave':
            answer.append(f"{dict[(record[i].split())[1]]}님이 나갔습니다.")
        elif (record[i].split())[0] == 'Enter':
            answer.append(f"{dict[(record[i].split())[1]]}님이 들어왔습니다.")
   
    return answer