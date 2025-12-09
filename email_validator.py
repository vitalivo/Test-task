import dns.resolver
import sys

# Список email для проверки (можно заменить на чтение из файла, но для теста хватит списка)
EMAILS = [
    "test@gmail.com",           # Валидный (обычно)
    "admin@nonexistent123.com", # Домен отсутствует
    "info@example.com",         # MX может отсутствовать
    "hello@yandex.ru"           # Валидный
]

def check_mx_record(email):
    try:
        # Отделяем домен от email
        if '@' not in email:
            print(f"{email}: Некорректный формат адреса")
            return

        domain = email.split('@')[1]

        # Пытаемся найти MX записи
        records = dns.resolver.resolve(domain, 'MX')
        
        # Если записи есть и список не пуст
        if records:
            print(f"{email}: домен валиден")
        else:
            print(f"{email}: MX-записи отсутствуют или некорректны")

    except dns.resolver.NXDOMAIN:
        # Ошибка: Домен не существует
        print(f"{email}: домен отсутствует")
    
    except (dns.resolver.NoAnswer, dns.resolver.NoNameservers):
        # Ошибка: Нет ответа или нет записей
        print(f"{email}: MX-записи отсутствуют или некорректны")
    
    except Exception as e:
        # Любые другие ошибки
        print(f"{email}: ошибка проверки ({e})")

def main():
    print("--- Запуск проверки ---")
    # Если передали аргументы командной строки, используем их, иначе тестовый список
    target_emails = sys.argv[1:] if len(sys.argv) > 1 else EMAILS
    
    for email in target_emails:
        check_mx_record(email)

if __name__ == "__main__":
    main()