# ALS Handmade (Alternating Least Squares для рекомендательных систем)

## Описание
Проект реализует рекомендательную систему на основе факторизации матриц (Matrix Factorization) с использованием алгоритма **Alternating Least Squares (ALS)**. Используется датасет [MovieLens 20M](https://www.kaggle.com/grouplens/movielens-20m-dataset).

**Цель**: Построить модель, предсказывающую рейтинги фильмов для пользователей.

## Установка
```bash
poetry install
```

**Зависимости** ([pyproject.toml](pyproject.toml)):
- pandas ^3.0.1
- numpy ^2.4.2
- matplotlib ^3.10.8
- scikit-learn ^1.8.0
- python ^3.12

## Использование

### 1. Предобработка данных
```bash
poetry run python src/preprocess.py
```
**Результат**: `src/tables/edited_rating.csv` (нормализованные ID пользователей/фильмов)

### 2. Уменьшение датасета
```bash
poetry run python src/preprocess_shrink.py
```
**Результат**: `src/tables/small_rating.csv` (10k users, 2k movies)

### 3. Создание словарей
```bash
poetry run python src/preprocess2dict.py
```
**Результат**: pickle файлы в `src/dicts/`:
- `user2movie.json`
- `movie2user.json` 
- `usermovie2rating.json` (train)
- `usermovie2rating_test.json` (test)

### 4. Обучение модели
```bash
poetry run python src/mf.py
```
**Результат**: Консольный вывод loss + графики train/test MSE.

## Структура файлов

| Файл | Описание |
|------|----------|
| [`src/preprocess.py`](src/preprocess.py) | Загрузка `rating.csv` → нормализация userId/movieId (0-based), создание `movie2idx`, сохранение `edited_rating.csv` |
| [`src/preprocess_shrink.py`](src/preprocess_shrink.py) | Топ-10k users + топ-2k movies → ремаппинг ID → `small_rating.csv` |
| [`src/preprocess2dict.py`](src/preprocess2dict.py) | Разделение 80/20 → словари `user2movie`, `movie2user`, `usermovie2rating` (train/test) → pickle |
| [`src/mf.py`](src/mf.py)  | ALS: `W[NxK]`, `U[MxK]`, `b[N]`, `c[M]`, `mu`. Обучение (reg=20), plotting loss |

## Модель ALS
```
ŷ_ui = W_u · U_i + b_u + c_i + μ
```
- **N**: кол-во пользователей (~10k)
- **M**: кол-во фильмов (~2k)  
- **K**: латентные факторы (10)
- **Регуляризация**: `reg=20`
- **Эпохи**: 25

## Данные (исключены из Git)
```
src/tables/*.csv
src/dicts/*.json (pickle)
```

## Результаты
Модель выводит MSE loss для train/test наборов и строит графики сходимости.