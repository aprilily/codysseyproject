"""
Mars Base Inventory Management System
화성 기지 인화성 물질 분류 및 관리 시스템
"""

import csv
import pickle

CSV_FILE = 'Mars_Base_Inventory_List.csv'
DANGER_CSV_FILE = 'Mars_Base_Inventory_danger.csv'
BIN_FILE = 'Mars_Base_Inventory_List.bin'
FLAMMABILITY_THRESHOLD = 0.7


def read_csv(file_path):
    """CSV 파일을 읽어서 헤더와 데이터 리스트로 반환한다."""
    inventory = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader)
            for row in reader:
                if row:
                    inventory.append(row)
    except FileNotFoundError:
        print(f'[오류] 파일을 찾을 수 없습니다: {file_path}')
        return None, None
    except PermissionError:
        print(f'[오류] 파일 접근 권한이 없습니다: {file_path}')
        return None, None
    except Exception as e:
        print(f'[오류] 파일 읽기 중 오류 발생: {e}')
        return None, None
    return header, inventory


def print_inventory(header, inventory, title='[ 화성 기지 전체 화물 목록 ]'):
    """인벤토리 목록을 표 형태로 출력한다."""
    print(f'\n{title}')
    print('=' * 75)
    print(f'  {header[0]:<25} {header[1]:<12} {header[2]:<18} {header[3]:<12} {header[4]}')
    print('-' * 75)
    for row in inventory:
        print(f'  {row[0]:<25} {row[1]:<12} {row[2]:<18} {row[3]:<12} {row[4]}')
    print('=' * 75)
    print(f'  총 {len(inventory)}개 항목\n')


def sort_by_flammability(inventory):
    """인화성(Flammability) 기준 내림차순 정렬한 새 리스트를 반환한다."""
    try:
        sorted_inventory = sorted(
            inventory,
            key=lambda x: float(x[4]),
            reverse=True
        )
    except (ValueError, IndexError) as e:
        print(f'[오류] 정렬 중 오류 발생: {e}')
        return inventory
    return sorted_inventory


def filter_dangerous(inventory, threshold=FLAMMABILITY_THRESHOLD):
    """인화성 지수가 threshold 이상인 항목만 걸러서 반환한다."""
    dangerous = []
    for row in inventory:
        try:
            if float(row[4]) >= threshold:
                dangerous.append(row)
        except (ValueError, IndexError):
            continue
    return dangerous


def save_csv(file_path, header, inventory):
    """인벤토리 데이터를 CSV 파일로 저장한다."""
    try:
        with open(file_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(inventory)
        print(f'[저장 완료] CSV 파일 저장됨: {file_path}')
    except PermissionError:
        print(f'[오류] 파일 저장 권한이 없습니다: {file_path}')
    except Exception as e:
        print(f'[오류] CSV 저장 중 오류 발생: {e}')


def save_binary(file_path, header, inventory):
    """정렬된 인벤토리 데이터를 이진 파일로 저장한다. (보너스 과제)"""
    try:
        data = {'header': header, 'inventory': inventory}
        with open(file_path, 'wb') as f:
            pickle.dump(data, f)
        print(f'[저장 완료] 이진 파일 저장됨: {file_path}')
    except PermissionError:
        print(f'[오류] 파일 저장 권한이 없습니다: {file_path}')
    except Exception as e:
        print(f'[오류] 이진 파일 저장 중 오류 발생: {e}')


def load_binary(file_path):
    """이진 파일을 읽어서 헤더와 인벤토리 데이터를 반환한다. (보너스 과제)"""
    try:
        with open(file_path, 'rb') as f:
            data = pickle.load(f)
        return data.get('header'), data.get('inventory')
    except FileNotFoundError:
        print(f'[오류] 파일을 찾을 수 없습니다: {file_path}')
        return None, None
    except PermissionError:
        print(f'[오류] 파일 접근 권한이 없습니다: {file_path}')
        return None, None
    except Exception as e:
        print(f'[오류] 이진 파일 읽기 중 오류 발생: {e}')
        return None, None


def main():
    
    # 1단계: CSV 파일 읽기 및 출력
    print('\n' + '#' * 75)
    print('  [ STEP 1 ] CSV 파일 읽기')
    print('#' * 75)

    header, inventory = read_csv(CSV_FILE)
    if inventory is None:
        return

    print_inventory(header, inventory, '[ 화성 기지 전체 화물 목록 (원본) ]')

    # 2단계: 인화성 순으로 정렬
    print('#' * 75)
    print('  [ STEP 2 ] 인화성 높은 순으로 정렬')
    print('#' * 75)

    sorted_inventory = sort_by_flammability(inventory)
    print_inventory(header, sorted_inventory, '[ 인화성 높은 순으로 정렬된 화물 목록 ]')

    # 3단계: 인화성 0.7 이상 위험 물질 출력
    print('#' * 75)
    print(f'  [ STEP 3 ] 인화성 지수 {FLAMMABILITY_THRESHOLD} 이상 위험 물질 필터링')
    print('#' * 75)

    dangerous_inventory = filter_dangerous(sorted_inventory)
    print_inventory(header, dangerous_inventory, f'[ 인화성 지수 {FLAMMABILITY_THRESHOLD} 이상 위험 물질 목록 ]')

    # 4단계: 위험 물질 목록 CSV 저장
    print('#' * 75)
    print('  [ STEP 4 ] 위험 물질 목록 CSV 저장')
    print('#' * 75)

    save_csv(DANGER_CSV_FILE, header, dangerous_inventory)

    # 보너스 과제: 이진 파일 저장 및 읽기
    print('\n' + '#' * 75)
    print('  [ BONUS ] 이진 파일 저장 및 읽기')
    print('#' * 75)

    # 정렬된 전체 목록을 이진 파일로 저장
    save_binary(BIN_FILE, header, sorted_inventory)

    # 저장된 이진 파일 다시 읽어서 출력
    print(f'\n  이진 파일({BIN_FILE}) 불러오는 중...')
    bin_header, bin_inventory = load_binary(BIN_FILE)

    if bin_inventory is not None:
        print_inventory(bin_header, bin_inventory, '[ 이진 파일에서 읽어온 화물 목록 ]')

    # 텍스트 파일 vs 이진 파일 비교 설명
    print('#' * 75)
    print('  [ 참고 ] 텍스트 파일 vs 이진 파일 비교')
    print('#' * 75)
    explanation = """
  ┌─────────────────┬──────────────────────────────┬──────────────────────────────┐
  │      구분       │         텍스트 파일 (.csv)    │       이진 파일 (.bin)       │
  ├─────────────────┼──────────────────────────────┼──────────────────────────────┤
  │  저장 방식      │ 사람이 읽을 수 있는 문자열   │ 컴퓨터가 읽는 바이트 형태    │
  │  가독성         │ 메모장 등으로 바로 열람 가능 │ 전용 프로그램 없이 열람 불가 │
  │  파일 크기      │ 상대적으로 큼                │ 상대적으로 작음              │
  │  처리 속도      │ 파싱 과정 필요, 비교적 느림  │ 직접 로드, 빠름              │
  │  호환성         │ 다양한 프로그램과 호환 우수  │ 특정 언어/버전에 종속될 수   │
  │  보안           │ 내용 노출 쉬움               │ 내용 파악 어려움             │
  │  사용 예시      │ CSV, JSON, XML, HTML, .py    │ 이미지, 동영상, pickle, exe  │
  └─────────────────┴──────────────────────────────┴──────────────────────────────┘

  ▶ 텍스트 파일 장점: 사람이 직접 읽고 편집 가능, 다양한 도구와 호환성 우수
  ▶ 텍스트 파일 단점: 파일 크기가 크고, 파싱 처리 비용 발생

  ▶ 이진 파일 장점: 파일 크기 작음, 읽기/쓰기 속도 빠름, Python 객체 그대로 저장
  ▶ 이진 파일 단점: 사람이 직접 읽기 어려움, 언어/버전 간 호환성 문제 발생 가능
    """
    print(explanation)


if __name__ == '__main__':
    main()
