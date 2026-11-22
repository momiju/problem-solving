def solution(num_list):
    answer = []
    cntodd = 0 #홀
    cnteven = 0 #짝

    for i in num_list:
        if i%2==0:
            cnteven+=1
        else:
            cntodd+=1
    #extend는 안의 요소를 풀어서 넣어줌
    answer.extend([cnteven, cntodd])
    return answer