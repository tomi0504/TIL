# 1주차 프로젝트: 암호화폐 가격 상태 알림기
# 파이썬 7일차 (2026-08-09)
# 이름·현재 가격·등락률을 입력받아 등락률에 따라 가격 상태를 판별합니다.
# 실행 환경: Google Colab (셀 실행 후 입력 칸에 값 입력) / 터미널에서는 python week1_crypto_alert.py
# 수행 범위: 필수 + 표준(5단계 확장) + 확장(급등·급락 주의 문구)




def judge_price_status(change_rate):
    if change_rate >= 5:
        return "급등 (투자에 주의하세요!)"
    elif change_rate >= 1:
        return "상승"
    elif change_rate == 0:
        return "보합"
    elif change_rate <= -5:
        return "급락 (투자에 주의하세요!)"
    return "하락"




# 입력
coin_name = input("암호화폐 이름을 입력하세요: ")
current_price_text = input("현재 가격을 입력하세요: ")
change_rate_text = input("등락률을 정수로 입력하세요: ")


# 처리
current_price = int(current_price_text)   # input()은 항상 문자열 → 계산 전에 변환
change_rate = int(change_rate_text)
status = judge_price_status(change_rate)  # 함수 호출: 실제 변수를 전달, 반환값을 저장


# 출력
print(f"{coin_name} 현재 가격: {current_price}원")
print(f"등락률: {change_rate}%")
print(f"가격 상태: {status}")


print(f"{coin_name}의 현재 가격은 {current_price}원이며 등락률은 {change_rate}%입니다. 가격 상태는 {status}입니다.")


# 테스트 기록 (경계값):
#   5 → 급등 / 4, 1 → 상승 / 0 → 보합 / -1, -4 → 하락 / -5, -7 → 급락