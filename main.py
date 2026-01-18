import hashlib
import os

class DigitalSignatureSystem:
    def __init__(self):
        self.private_key = None
        self.public_key = None
        self.file_path = None
        self.file_hash = None
        self.signature = None
        self._load_existing_data()
    
    def _load_existing_data(self):
        """Завантаження збережених ключів і підпису"""
        try:
            if os.path.exists("private_key.txt"):
                with open("private_key.txt", "r") as f:
                    self.private_key = int(f.read().strip())
                print("Приватний ключ завантажено")
            
            if os.path.exists("public_key.txt"):
                with open("public_key.txt", "r") as f:
                    self.public_key = int(f.read().strip())
                print("Публічний ключ завантажено")
            
            if os.path.exists("signature.txt"):
                with open("signature.txt", "r") as f:
                    self.signature = int(f.read().strip())
                print("Підпис завантажено")
        except Exception as e:
            print(f"Помилка при завантаженні даних: {e}")
    
    def generate_keys(self, last_name, birth_date, secret_word):
        """Генерація ключів на основі персональних даних"""
        combined_data = f"{last_name}{birth_date}{secret_word}"
        self.private_key = int(hashlib.sha256(combined_data.encode()).hexdigest()[:8], 16)
        self.public_key = (self.private_key * 7) % 1000007
        
        print("\nКлючі згенеровано")
        print(f"Приватний ключ: {self.private_key}")
        print(f"Публічний ключ: {self.public_key}")
        
        with open("private_key.txt", "w") as f:
            f.write(str(self.private_key))
        with open("public_key.txt", "w") as f:
            f.write(str(self.public_key))
        print("Ключі збережено у файли: private_key.txt, public_key.txt")
        return self.private_key, self.public_key
    
    def compute_file_hash(self, file_path):
        """Обчислення хешу файлу"""
        try:
            with open(file_path, "rb") as f:
                content = f.read()
            
            self.file_path = file_path
            self.file_hash = int(hashlib.sha256(content).hexdigest()[:8], 16)
            print(f"\nХеш файлу '{file_path}': {self.file_hash}")
            return self.file_hash
        except FileNotFoundError:
            print(f"Файл '{file_path}' не знайдено")
            return None
        except Exception as e:
            print(f"Помилка при читанні файлу: {e}")
            return None
    
    def sign_file(self):
        """Створення цифрового підпису"""
        if self.private_key is None or self.file_hash is None:
            print("Спочатку згенеруйте ключі та обчисліть хеш файлу")
            return None
        
        self.signature = self.file_hash ^ self.private_key
        with open("signature.txt", "w") as f:
            f.write(str(self.signature))
        
        print("\n Підпис створено ")
        print(f"Підпис: {self.signature}")
        print("Підпис збережено у файл signature.txt")
        return self.signature
    
    def verify_file_signature(self, file_path_to_check):
        """Перевірка цифрового підпису"""
        if self.private_key is None:
            print("Спочатку згенеруйте ключі")
            return False
        
        try:
            with open("signature.txt", "r") as f:
                stored_signature = int(f.read().strip())
            
            with open(file_path_to_check, "rb") as f:
                content = f.read()
            
            current_hash = int(hashlib.sha256(content).hexdigest()[:8], 16)
            decrypted_hash = stored_signature ^ self.private_key
            
            print("\n=== Перевірка підпису ===")
            print(f"Файл: {file_path_to_check}")
            print(f"Підпис з файлу: {stored_signature}")
            print(f"Хеш файлу: {current_hash}")
            print(f"Розшифрований хеш: {decrypted_hash}")
            
            if decrypted_hash == current_hash:
                print("Підпис дійсний - файл не змінено")
                return True
            else:
                print("Підпис недійсний - файл змінено або пошкоджено")
                return False
        except FileNotFoundError:
            print("Файл або підпис не знайдено")
            return False
        except Exception as e:
            print(f"Помилка при перевірці: {e}")
            return False

def main_menu():
    system = DigitalSignatureSystem()
    
    while True:

        print("           СИСТЕМА ЦИФРОВИХ ПІДПИСІВ")
        print("1. Генерація ключів")
        print("2. Створення підпису файлу")
        print("3. Перевірка підпису файлу")
        print("4. Вихід")

        
        choice = input("Виберіть опцію (1-4): ").strip()
        
        if choice == "1":
            print("\n--- Генерація ключів ---")
            last_name = input("Прізвище: ").strip()
            birth_date = input("Дата народження (ДДММРРРР): ").strip()
            secret_word = input("Секретне слово: ").strip()
            system.generate_keys(last_name, birth_date, secret_word)
        
        elif choice == "2":
            if system.private_key is None:
                print("Спочатку згенеруйте ключі (пункт 1)")
                continue
            file_path = input("Шлях до файлу для підпису: ").strip()
            if system.compute_file_hash(file_path):
                system.sign_file()
        
        elif choice == "3":
            if system.private_key is None:
                print("Спочатку згенеруйте ключі (пункт 1)")
                continue
            file_path = input("Шлях до файлу для перевірки: ").strip()
            system.verify_file_signature(file_path)
        
        elif choice == "4":
            print("Вихід із програми...")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")
        
        input("\nНатисніть Enter для продовження...")

if __name__ == "__main__":
    main_menu()
