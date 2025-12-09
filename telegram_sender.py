import requests
import os

# --- ВАШИ НАСТРОЙКИ ---
BOT_TOKEN = "8338631431:AAFTtYkA7rTotr-rNST6qHQS66uSaNN4vzQ" 
CHAT_ID = 769259836 # ВАШ ЧИСЛОВОЙ ID БЕЗ КАВЫЧЕК
FILENAME = "message.txt"
# ----------------------

def send_telegram_message(text):
    """Отправляет текст в Telegram через API"""
    
    # 1. Проверка настроек
    if BOT_TOKEN == "8338631431:AAFTtYkA7rTotr-rNST6qHQS66uSaNN4vzQ" and CHAT_ID == 769259836:
        print("🔴 ОШИБКА НАСТРОЙКИ: Пожалуйста, проверьте, что вы вставили ЧАТ ID и ТОКЕН. Если они верны, проигнорируйте это сообщение.")

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text
    }
    
    print(f"🔗 Попытка отправки сообщения на CHAT ID: {CHAT_ID}")
    
    try:
        response = requests.post(url, json=payload, timeout=10) # Добавляем таймаут
        
        # 2. Логирование ответа API Telegram
        if response.status_code == 200:
            print("✅ УСПЕХ! Сообщение отправлено.")
        else:
            print(f"❌ HTTP ОШИБКА {response.status_code}. Ответ Telegram:")
            # Выводим тело ответа, чтобы понять, что не так (например, ошибка ID или токена)
            print(response.json()) 
            
    except requests.exceptions.RequestException as e:
        print(f"❌ ОШИБКА ПОДКЛЮЧЕНИЯ: Не удалось соединиться с Telegram API. Проверьте интернет или VPN. Детали: {e}")
    except Exception as e:
        print(f"❌ НЕИЗВЕСТНАЯ ОШИБКА: {e}")


def main():
    # Проверка, что файл message.txt существует
    if not os.path.exists(FILENAME):
        print(f"🔴 ОШИБКА: Файл {FILENAME} не найден. Создайте его в текущей директории.")
        return

    # Читаем текст
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            content = file.read()
            
        if not content.strip():
            print("🔴 ОШИБКА: Файл message.txt пуст.")
            return

        print(f"✅ Файл прочитан. Отправляю: '{content.strip()[:30]}...'")
        
        send_telegram_message(content)

    except Exception as e:
        print(f"❌ Ошибка при чтении файла или кодировке: {e}")

if __name__ == "__main__":
    main()