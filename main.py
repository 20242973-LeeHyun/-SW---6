class CustomStack:
  
    def __init__(self, limit=10):
        self.stack = []
        self.limit = limit

    def push(self, data):
        """스택에 데이터를 추가합니다. 10개가 가득 차면 경고 메시지를 출력합니다."""
        if len(self.stack) >= self.limit:
            print('경고: 스택이 가득 찼습니다. 더 이상 추가할 수 없습니다.')
        else:
            self.stack.append(data)

    def pop(self):
        """가장 마지막에 추가된 데이터를 제거하고 반환합니다. 비어있으면 경고를 출력합니다."""
        if self.empty():
            print('경고: 스택이 비어 있어 데이터를 가져올 수 없습니다.')
            return None
        return self.stack.pop()

    def empty(self):
        """스택이 비어 있는지 확인하여 True/False를 반환합니다."""
        return len(self.stack) == 0

    def peek(self):
        """마지막 데이터를 삭제하지 않고 내용만 확인합니다."""
        if self.empty():
            print('경고: 스택이 비어 있어 내용을 확인할 수 없습니다.')
            return None
        return self.stack[-1]

    def display_status(self):
        """보너스 과제: 현재 스택의 상태를 직관적으로 시각화하여 출력합니다."""
        print('\n--- 현재 스택 상태 ---')
        if self.empty():
            print('[ Empty ]')
        else:
            # 스택의 시각적 표현 (위에서 아래로)
            for index in range(len(self.stack) - 1, -1, -1):
                indicator = ' <- TOP' if index == len(self.stack) - 1 else ''
                print(f'| {self.stack[index]} |{indicator}')
        print('----------------------\n')


def run_stack_test():
    """스택 동작을 확인하기 위한 테스트 함수입니다."""
    my_stack = CustomStack()

    # 1. 데이터 입력 (고유 번호 포함)
    print('1. 데이터 입력을 시작합니다.')
    for i in range(1, 12):  # 11개를 넣어 경고 메시지 확인
        test_item = f'Data-{i:03d}'
        print(f'Push 시도: {test_item}')
        my_stack.push(test_item)

    # 2. 상태 시각화 확인
    my_stack.display_status()

    # 3. peek 확인
    print(f'현재 상단 데이터 확인(peek): {my_stack.peek()}')

    # 4. 데이터 가져오기 (pop)
    print('\n2. 데이터 인출을 시작합니다.')
    for _ in range(3):
        popped_item = my_stack.pop()
        if popped_item:
            print(f'Pop 완료: {popped_item}')

    # 5. 최종 상태 시각화
    my_stack.display_status()

    # 6. 모두 비우기 시도 (경고 메시지 테스트)
    print('3. 모든 데이터를 비우고 경고 메시지를 확인합니다.')
    while not my_stack.empty():
        my_stack.pop()
    
    my_stack.pop()  # 빈 상태에서 pop 시도


if __name__ == '__main__':
    run_stack_test()