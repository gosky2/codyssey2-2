#!/usr/bin/env python3
"""문제2 카이사르의 암호 — 자리수(시프트)마다 다른 고정 카이사르 해독 시도."""

# 보너스: 이 키워드가 해독문에 나타나면 해당 자리수에서 반복 중단
KEYWORDS = frozenset(
    {
        'mars',
        'love',
        'password',
        'emergency',
        'storage',
        'hello',
        'the',
        'and',
        'open',
        'key',
        'door',
        'base',
        'earth',
    }
)


def load_password_text(path='password.txt'):
    """password.txt 내용을 읽어 문자열로 반환한다. 실패 시 None."""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read().strip()
    except OSError:
        return None


def save_result_text(text, path='result.txt'):
    """해독 결과를 result.txt에 저장한다. 성공 여부를 bool로 반환."""
    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        return True
    except OSError:
        return False


def _shift_alpha_char(char, shift, forward):
    """알파벳 한 글자를 shift만큼 순환 이동한다. forward True면 앞으로(인덱스 증가)."""
    if char.isupper():
        base = ord('A')
    else:
        base = ord('a')
    x = ord(char) - base
    if forward:
        x = (x + shift) % 26
    else:
        x = (x - shift) % 26
    return chr(base + x)


def decode_constant_caesar(target_text, key):
    """
    고정 카이사르 해독. key는 1~26.

    과제 예시처럼 암호화가 '알파벳 순서에서 key만큼 빼기'였다면,
    해독은 같은 key만큼 더하면 된다.
    """
    out_chars = []
    for ch in target_text:
        if ch.isalpha():
            out_chars.append(_shift_alpha_char(ch, key, forward=True))
        else:
            out_chars.append(ch)
    return ''.join(out_chars)


def _contains_keyword(decoded):
    """공백·구두점으로 나눈 토큰 중 사전 키워드가 있는지 검사한다."""
    buf = []
    for ch in decoded.lower():
        if ch.isalpha():
            buf.append(ch)
        else:
            buf.append(' ')
    for token in ''.join(buf).split():
        if token in KEYWORDS:
            return True
    return False


def caesar_cipher_decode(target_text):
    """
    target_text에 대해 시프트 1~26(번째 자리수)별 고정 카이사르 해독 결과를 출력한다.

    보너스: 사전 키워드가 보이면 해당 줄에서 안내 후 조기 종료할 수 있다.
    """
    if target_text is None:
        target_text = ''
    stopped_key = None
    for key in range(1, 27):
        decoded = decode_constant_caesar(target_text, key)
        print(f'[{key:2d}번째 자리수] {decoded}')
        if _contains_keyword(decoded):
            print(
                f'  -> 보너스: 사전 키워드가 포함된 것으로 보여 '
                f'{key}번에서 중단할 수 있습니다.'
            )
            stopped_key = key
            break
    return stopped_key


def main():
    path = 'password.txt'
    raw = load_password_text(path)
    if raw is None:
        print(f'오류: "{path}" 파일을 읽을 수 없습니다.')
        return

    print('password.txt 내용:', repr(raw))
    print('--- 시프트 1~26 고정 카이사르 해독 시도 ---')
    stopped = caesar_cipher_decode(raw)

    if stopped is not None:
        chosen = stopped
        print(f'보너스 자동 선택: {chosen}번')
    else:
        try:
            line = input(
                '눈으로 확인한 해독이 맞는 "번째 자리수"(1~26)를 입력하세요 '
                '(건너뛰려면 Enter): '
            ).strip()
        except EOFError:
            line = ''
        if not line:
            print('저장하지 않고 종료합니다.')
            return
        try:
            chosen = int(line)
        except ValueError:
            print('잘못된 입력입니다. 정수 1~26만 사용할 수 있습니다.')
            return
        if not 1 <= chosen <= 26:
            print('범위는 1 이상 26 이하여야 합니다.')
            return

    final_text = decode_constant_caesar(raw, chosen)
    if save_result_text(final_text):
        print(f'result.txt에 저장했습니다: {repr(final_text)}')
    else:
        print('오류: result.txt에 쓸 수 없습니다.')


if __name__ == '__main__':
    main()
