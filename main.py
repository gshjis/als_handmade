import sys
import os

# Добавляем src в путь поиска модулей для импорта
sys.path.insert(0, os.path.join(os.getcwd(), 'src'))

print("Запуск всех .py файлов из src/ последовательно:")

print("\n1. Запуск [`preprocess.py`](src/preprocess.py)")
import preprocess
print("✅ preprocess.py завершен")

print("\n2. Запуск [`preprocess_shrink.py`](src/preprocess_shrink.py)")
import preprocess_shrink
print("✅ preprocess_shrink.py завершен")

print("\n3. Запуск [`preprocess2dict.py`](src/preprocess2dict.py)")
import preprocess2dict
print("✅ preprocess2dict.py завершен")

print("\n4. Запуск [`mf.py`](src/mf.py)")
import mf
print("✅ mf.py завершен")

print("\n🎉 Все скрипты из src/ успешно выполнены!")